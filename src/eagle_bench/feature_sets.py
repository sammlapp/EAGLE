"""Where the derived features of every model live, so a probe needs only a model name and one directory.

All derived features sit under one features directory (copy that directory to run the probes on another machine):

    <features>/
      alphaearth/part_<task>_<n>.parquet       AlphaEarth points (01_extract_aef_ee.py): key, c00..c63 (+ d00..d63)
      elevation/part_<n>.parquet               ground elevation per location (17_extract_elevation_ee.py), for the k-NN baseline
      naip_clay/<task>.parquet                 Clay v1.5 NAIP, disc-pooled per point (09_fetch_naip_clay.py)
      forpt/<r|s><size>_z/part_*.parquet           ForPT cookie embeddings per footprint: r<radius>, s<side> (04_embed_forpt.py)
      lidr_stdmetrics/<r|s><size>/part_*.parquet   lidR stdmetrics + terrain per footprint (05_lidr_metrics.py)
      satclip/satclip-vit16-l{10,40}.ckpt      SatCLIP location-encoder weights (08_satclip_probe.py embeds on the fly)

The features directory is, in order: the --features-dir argument, $EAGLE_FEATURES, or datasets/raw/features in the
repo (gitignored; on Delta a symlink to $WORK/benchmarking/features). Location (06_location_baseline.py) needs nothing,
or elevation/ with --knn.
Working files of the producers (NAIP partial sums and file index, AEF COG index, model weights, cookies) stay outside.
"""

import os
import re
from pathlib import Path

import numpy as np
import pandas as pd

from eagle_als import footprint

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DIR = REPO_ROOT / "datasets/raw/features"

LIDR_EXCLUDE = r"^i|^n$|^area$"  # intensity metrics and point count: sensor/flight, not vegetation (2026-11-29)

# model name -> how 02_linear_probe.py reads it. kind: "aef" (point table, `pooling` = centre pixel or disc),
# "naip_clay" (one pooled table per task), "cookie" (shards keyed by als_site_id; "{footprint}" = the row's footprint folder)
FEATURE_SETS = {
    "alphaearth_center": dict(kind="aef", path="alphaearth", pooling="center"),
    "naip_clay": dict(kind="naip_clay", path="naip_clay"),
    "forpt": dict(kind="cookie", path="forpt/{footprint}_z"),
    "lidr_std_terrain": dict(kind="cookie", path="lidr_stdmetrics/{footprint}", exclude=LIDR_EXCLUDE),
    "lidr_std": dict(kind="cookie", path="lidr_stdmetrics/{footprint}", exclude=LIDR_EXCLUDE + r"|^terrain_|^n_ground$"),
}

SATCLIP_CKPT = {"satclip_l10": "satclip/satclip-vit16-l10.ckpt", "satclip_l40": "satclip/satclip-vit16-l40.ckpt"}


def features_dir(arg=None):
    """The features directory: `arg` if given, else $EAGLE_FEATURES, else datasets/raw/features."""
    return Path(arg or os.environ.get("EAGLE_FEATURES") or DEFAULT_DIR).expanduser()


def resolve(name, root=None):
    """Spec dict of feature set `name` with `path` made absolute under the features directory."""
    if name not in FEATURE_SETS:
        raise SystemExit(f"unknown feature set {name!r}; known: {', '.join(FEATURE_SETS)}")
    spec = dict(FEATURE_SETS[name])
    spec["path"] = str(features_dir(root) / spec["path"])
    return spec


def impute_train_median(X, is_train):
    """Rows with a cookie but undefined metrics (e.g. lidR zentropy on flat water, terrain without ground points):
    fill each NaN with the median of that column over the task's train rows. Rows with no cookie (all NaN) stay NaN
    and are excluded and counted as n_no_embedding."""
    has = np.isfinite(X).any(1)
    med = np.nanmedian(np.where((has & is_train)[:, None], X, np.nan), axis=0)
    med = np.where(np.isfinite(med), med, 0.0)
    X = X.copy()
    fill = has[:, None] & ~np.isfinite(X)
    X[fill] = np.broadcast_to(med, X.shape)[fill]
    return X


def folder_of(path):
    """Footprint folder a shard directory belongs to ("forpt/r11.3_z" -> "r11.3"), or None if its name is not one."""
    m = re.match(r"[rs]\d+(\.\d+)?(?=_|$)", Path(path).name)
    return m[0] if m else None


def shard_footprints(table, path):
    """Footprint of each row of a shard read from directory `path`: its `footprint` column, or the directory's for shards
    written before 2026-12-21 (discs only, no column)."""
    if "footprint" in table:
        return table["footprint"].fillna(folder_of(path))
    return pd.Series(folder_of(path), index=table.index, dtype=object)


def load_cookie_table(d, exclude=None):
    """(features, footprints) of one directory of shards: numeric columns indexed by als_site_id, without `n_input`, the
    columns matching the regex `exclude` and all-NaN columns; and the footprint each row was computed on. None if the
    directory has no shards."""
    files = sorted(Path(d).glob("*.parquet"))
    if not files:
        return None
    parts = [pd.read_parquet(f) for f in files]
    emb = pd.concat([p.assign(footprint=shard_footprints(p, d)) for p in parts], ignore_index=True)
    # the newest row of a cookie wins: it replaces one computed at another angle
    emb = emb.drop_duplicates("als_site_id", keep="last").set_index("als_site_id")
    fp = emb.pop("footprint")
    emb = emb[[c for c in emb.columns if c != "n_input" and pd.api.types.is_numeric_dtype(emb[c])
               and not (exclude and re.search(exclude, c))]]
    emb = emb.loc[:, emb.notna().any()]  # all-NaN columns carry nothing
    print(f"[features] {d}: {len(emb)} cookies, {emb.shape[1]} features", flush=True)
    return emb, fp


def cookie_matrix(site_ids, footprints, path, exclude=None, cache=None):
    """(n_rows, d) float32 matrix of cookie-keyed features, each row read at its own footprint.

    `path` is a shard directory; "{footprint}" in it is replaced by the row's footprint folder (r11.3, s20), so rows with
    different plots come from different directories. Columns are the union over those directories. Rows without features
    on their exact footprint, angle included, are NaN (another footprint is never substituted) and reported.
    `cache` (dict) keeps loaded directories between calls.
    """
    cache = {} if cache is None else cache
    site_ids = pd.Series(np.asarray(site_ids, dtype=object))
    footprints = pd.Series(np.asarray(footprints, dtype=object))
    dirs = footprints.map(lambda k: path.replace("{footprint}", footprint.folder(k)))
    for d in dirs.unique():
        if (d, exclude) not in cache:
            cache[d, exclude] = load_cookie_table(d, exclude)
    tables = {d: cache[d, exclude] for d in dirs.unique()}
    absent = [d for d, t in tables.items() if t is None]
    if len(absent) == len(tables):
        raise FileNotFoundError(f"no feature shards in {', '.join(absent)}")
    for d in absent:
        print(f"[features] WARNING: no shards in {d}: {int((dirs == d).sum())} rows without features", flush=True)
    columns = list(dict.fromkeys(c for t in tables.values() if t is not None for c in t[0].columns))
    X = np.full((len(site_ids), len(columns)), np.nan, np.float32)
    for d, t in tables.items():
        if t is None:
            continue
        rows = np.flatnonzero(dirs == d)
        X[rows] = t[0].reindex(index=site_ids.iloc[rows], columns=columns).to_numpy(np.float32)
        if "{footprint}" in path:  # a fixed directory (experiments) is used as it is
            have = t[1].reindex(site_ids.iloc[rows]).to_numpy(object)
            wrong = pd.notna(have) & (have != footprints.iloc[rows].to_numpy(object))
            if wrong.any():
                print(f"[features] WARNING: {int(wrong.sum())} rows in {d} were computed at another angle: left out", flush=True)
                X[rows[wrong]] = np.nan
    return X


def naip_footprints(table):
    """Footprint column of a NAIP table: `footprint`, or discs from the `radius` column of tables before 2026-12-21."""
    return table["footprint"] if "footprint" in table else table["radius"].map(lambda r: footprint.make("circle", r))


def naip_matrix(table, keys, footprints):
    """Clay NAIP matrix of a task: (X (n_rows, 1024) float32, footprint used per row).

    `table` is the task's pooled table (09_fetch_naip_clay.py), one row per (`key`, `footprint`). Each row takes the
    embedding pooled over its own footprint. If its point was only pooled over another one (the registry changed and the
    task was not pooled again), that one is used and reported: chips are >= 154 m wide, so small plots differ little.
    """
    cols = [c for c in table.columns if re.fullmatch(r"e\d{4}", c)]
    table = table.assign(footprint=naip_footprints(table)).drop_duplicates(["key", "footprint"]).reset_index(drop=True)
    footprints = np.asarray(footprints, dtype=object)
    want = pd.MultiIndex.from_arrays([np.asarray(keys), footprints])
    pos = pd.MultiIndex.from_frame(table[["key", "footprint"]]).get_indexer(want)
    first = table["key"].drop_duplicates()
    other = pd.Series(first.index, index=first.to_numpy()).reindex(np.asarray(keys)).fillna(-1).to_numpy(int)
    stale = (pos < 0) & (other >= 0)
    have = table["footprint"].to_numpy(object)
    if stale.any():
        print(f"[features] WARNING: {int(stale.sum())} rows use NAIP embeddings pooled at {footprint.label(have[other[stale]])} "
              f"instead of {footprint.label(footprints[stale])}; rerun 09_fetch_naip_clay.py for this task", flush=True)
    pos = np.where(stale, other, pos)
    X = np.where((pos >= 0)[:, None], table[cols].to_numpy(np.float32)[pos], np.nan).astype(np.float32)
    return X, np.where(pos >= 0, have[pos], footprints)
