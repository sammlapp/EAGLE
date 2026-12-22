"""Clay v1.5 NAIP embeddings averaged over the plot footprint of every benchmark point.

    python scripts/baseline_eval/09_fetch_naip_clay.py --out $BENCH/naip_clay --workers 16
    python scripts/baseline_eval/02_linear_probe.py --features naip_clay --n-jobs 4

The footprint of a row (disc or square, eagle_als.footprint) comes from datasets/registry.yaml (`Task.df["footprint"]`).
Chips are >= 154 m wide, so plot-sized radii mostly return the chip under the point whatever the radius. A file of
~3.6 MB is downloaded for every NAIP quarter-quad a disc touches, used for the points that need it and dropped: the
chips are not stored. What is kept in <out>:
  naip_index.parquet           list of the ~1.2 M files (built once, 3 min)
  partial/part_<n>.npz         resume checkpoint: per (point, footprint, file) matched samples and weighted sum
and the result goes to --pooled-out (default <features dir>/naip_clay, eagle_bench.feature_sets; <out>/pooled with
--max-points):
  <task>.parquet               one row per (key, footprint): key, lat, lon, emb_year, footprint, naip_year, coverage, e0000..e1023
Changing a radius or adding points only fetches the files whose (point, footprint) pairs are not in partial/ yet.
`coverage` = share of the disc's samples that fell on a chip (NaN-free rows need > 0). `naip_year` is the image year
at the point. Rerunning with everything done just rewrites the pooled tables.
"""

import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from eagle_als import footprint, registry  # noqa: E402
from eagle_bench import aef, feature_sets, naip_clay as N  # noqa: E402
from eagle_bench.tasks import TASKS, load_task  # noqa: E402


def row_footprints(name, df, override=None):
    """Footprint of each row of `df` (the Task.df of task `name`): a disc of the override yaml's radius (task or table ->
    metres) if it has one, else the row's own (registry)."""
    over, table = override or {}, registry.table_of_task(name)
    r = over.get(name, over.get(table))
    if r is None and not registry.has_footprint(registry.get(table)):
        print(f"[naip] no plot size for {name} (table {table}) in the registry: using the default disc", flush=True)
    return df["footprint"] if r is None else pd.Series(footprint.make("circle", r), index=df.index)


def load_partials(pdir):
    """Concatenate the checkpoint shards in `pdir`: {field: array} (all None if there are none yet).

    One entry per (point key, radius, file): NAIP `year`, `centre` (the year if the point itself lies in that file's
    cell, else -1), `n` samples matched to a chip and `sum` of their chip embeddings (1024-d).
    """
    keep = {k: [] for k in ("key", "footprint", "file_id", "year", "centre", "n", "sum")}
    for f in sorted(pdir.glob("part_*.npz")):
        z = np.load(f, allow_pickle=False)
        for k in keep:
            if k == "footprint" and k not in z:  # checkpoints before 2026-12-21: discs, stored as a radius
                keep[k].append(np.array([footprint.make("circle", r) for r in z["footprint"]], dtype=object))
            else:
                keep[k].append(z[k].astype(object) if k == "footprint" else z[k])
    return {k: (np.concatenate(v) if v else None) for k, v in keep.items()}


def main():
    """Plan the (point, file) pairs, fetch the files not yet checkpointed, then pool the sums into one table per task."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--radii", default=None, help="optional yaml overriding registry radii: {task or table: metres}")
    ap.add_argument("--tasks", nargs="*", default=list(TASKS))
    ap.add_argument("--out", default=str(N.CACHE_DIR))
    ap.add_argument("--workers", type=int, default=16, help="concurrent downloads")
    ap.add_argument("--chunk", type=int, default=400, help="files per checkpoint")
    ap.add_argument("--max-points", type=int, default=None, help="random subset of points (testing)")
    ap.add_argument("--rebuild-index", action="store_true")
    ap.add_argument("--pooled-out", default=None, help="where the per-task tables go (default: <features dir>/naip_clay, "
                    "or <out>/pooled with --max-points so a test run never overwrites the real tables)")
    ap.add_argument("--features-dir", default=None, help="see eagle_bench.feature_sets (default $EAGLE_FEATURES, "
                    "else datasets/raw/features)")
    a = ap.parse_args()
    out = Path(a.out)
    (out / "partial").mkdir(parents=True, exist_ok=True)
    pooled = Path(a.pooled_out) if a.pooled_out else (
        out / "pooled" if a.max_points else feature_sets.features_dir(a.features_dir) / "naip_clay")
    pooled.mkdir(parents=True, exist_ok=True)
    override = yaml.safe_load(open(a.radii)) if a.radii else None

    # ---- points: one row per (lat, lon, target year), with every radius some task wants for it
    frames = {}
    for name in a.tasks:
        t = load_task(name, clip_years=N.YEARS)
        df = t.df[["lat", "lon", "emb_year"]].copy()
        df["key"] = aef.point_key(df)
        df["footprint"] = row_footprints(name, t.df, override)
        frames[name] = df
    allp = pd.concat(frames.values(), ignore_index=True)
    pts = allp.drop_duplicates("key").drop(columns="footprint").reset_index(drop=True)
    if a.max_points:
        pts = pts.sample(min(a.max_points, len(pts)), random_state=0).reset_index(drop=True)
    want = allp[allp["key"].isin(set(pts["key"]))].drop_duplicates(["key", "footprint"])  # (key, footprint) to compute
    pts["rmax"] = pts["key"].map(want["footprint"].map(footprint.reach).groupby(want["key"]).max())
    labels = {name: footprint.label(df["footprint"]) for name, df in frames.items()}  # "r30" or "r11.3-17.9"
    print(f"[naip] {len(pts)} points, {len(want)} (point, footprint) pairs; footprints: {labels}", flush=True)

    index = N.build_index(out) if a.rebuild_index else N.load_index(out)  # one row per file: key, size, year, cell
    cells = N.CellFiles(index)  # cell -> {year: file}; picks the year nearest to a target
    pairs = N.plan(pts, index, cells)  # one row per (point, file) the point's largest disc touches
    no_cover = len(pts) - pairs["pt"].nunique()
    print(f"[naip] {len(pairs)} (point, file) pairs over {pairs['file_id'].nunique()} files; "
          f"{no_cover} points touch no cell with NAIP embeddings", flush=True)

    # ---- what is already done
    part = load_partials(out / "partial")
    done = set()
    if part["key"] is not None:
        done = set(zip(part["key"].tolist(), part["footprint"].tolist(), part["file_id"].tolist()))
    rad_of = want.groupby("key")["footprint"].apply(list).to_dict()
    jobs = {}  # file_id -> [(pt row, [radii still to do])]
    for pt, fid in zip(pairs["pt"], pairs["file_id"]):
        k = pts["key"].iat[pt]
        todo = [r for r in rad_of[k] if (k, r, fid) not in done]
        if todo:
            jobs.setdefault(int(fid), []).append((int(pt), todo))
    gb = index.set_index("file_id").loc[list(jobs), "size"].sum() / 1e9 if jobs else 0
    print(f"[naip] {len(jobs)} files to read ({gb:.0f} GB), {len(pairs['file_id'].unique()) - len(jobs)} already done",
          flush=True)

    meta = index.set_index("file_id")

    def work(fid):
        """Download one file and return (fid, checkpoint records for every (point, footprint) that needs it, error)."""
        row = meta.loc[fid]
        try:
            bounds, emb = N.read_chips(row["key"])  # chip boxes (n, 4) in lon/lat, embeddings (n, 1024)
        except Exception as e:  # not recorded as done: retried on the next run
            return fid, None, repr(e)
        cell, recs = (int(row["iy"]), int(row["ix"])), []
        for pt, radii in jobs[fid]:
            lat, lon = float(pts["lat"].iat[pt]), float(pts["lon"].iat[pt])
            centre = int(row["year"]) if (int(np.floor(lat / N.CELL)), int(np.floor(lon / N.CELL))) == cell else -1
            # chip_sums -> per radius: (samples of the disc matched to a chip in this cell, sum of their embeddings)
            for r, (n, s) in zip(radii, N.chip_sums(bounds, emb, cell, lat, lon, radii)):
                recs.append((pts["key"].iat[pt], r, fid, int(row["year"]), centre, n, s))
        return fid, recs, None

    def write_shard(recs):
        """Save a batch of records as the next partial/part_<n>.npz checkpoint."""
        n = len(list(out.glob("partial/part_*.npz")))
        np.savez(out / f"partial/part_{n:05d}.npz", key=np.array([r[0] for r in recs]),
                 footprint=np.array([r[1] for r in recs]), file_id=np.array([r[2] for r in recs], np.int64),
                 year=np.array([r[3] for r in recs], np.int16), centre=np.array([r[4] for r in recs], np.int16),
                 n=np.array([r[5] for r in recs], np.int32), sum=np.stack([r[6] for r in recs]).astype(np.float32))

    fids, t0, n_done, n_fail = list(jobs), time.time(), 0, 0
    with ThreadPoolExecutor(a.workers) as ex:
        for i in range(0, len(fids), a.chunk):
            recs = []
            for fid, r, err in ex.map(work, fids[i:i + a.chunk]):
                if err:
                    n_fail += 1
                    print(f"[naip] file {fid} failed: {err}", flush=True)
                else:
                    recs += r
                    n_done += 1
            if recs:
                write_shard(recs)
            el = time.time() - t0
            print(f"[naip] {n_done}/{len(fids)} files, {n_fail} failed, {el / 60:.1f} min, "
                  f"{n_done / max(el, 1e-9):.1f} files/s", flush=True)

    # ---- pool: sum partials per (key, footprint), write one table per task
    part = load_partials(out / "partial")
    if part["key"] is None:
        print("[naip] nothing fetched", flush=True)
        return
    kr = pd.DataFrame({"key": part["key"], "footprint": part["footprint"]})
    codes, uniq = pd.factorize(pd.MultiIndex.from_frame(kr))
    tot_sum = np.zeros((len(uniq), N.N_DIM), np.float32)
    np.add.at(tot_sum, codes, part["sum"])
    tot_n = np.bincount(codes, weights=part["n"], minlength=len(uniq))
    year = np.full(len(uniq), -1)
    np.maximum.at(year, codes, np.where(part["centre"] > 0, part["year"], -1))
    res = pd.DataFrame({"key": [u[0] for u in uniq], "footprint": [u[1] for u in uniq], "naip_year": year, "n": tot_n})
    res["coverage"] = res["n"] / res["footprint"].map(N.n_samples)
    cols = N.embed_columns()
    emb = pd.DataFrame(tot_sum / np.maximum(tot_n, 1)[:, None].astype(np.float32), columns=cols)
    emb[tot_n == 0] = np.nan  # a disc with no chip under any sample has no embedding
    res = pd.concat([res, emb], axis=1).set_index(["key", "footprint"])
    for name, df in frames.items():
        sub = df.drop_duplicates(["key", "footprint"])
        tab = sub.join(res, on=["key", "footprint"], how="left").drop(columns="n")
        tab.to_parquet(pooled / f"{name}.parquet")
        have = tab[cols[0]].notna()
        print(f"[naip] pooled {name} ({labels[name]} m): {have.sum()}/{len(tab)} points with an embedding; "
              f"median coverage {tab.loc[have, 'coverage'].median():.2f}; "
              f"|NAIP year - target| median {(tab.loc[have, 'naip_year'] - tab.loc[have, 'emb_year']).abs().median():.0f}",
              flush=True)


if __name__ == "__main__":
    main()
