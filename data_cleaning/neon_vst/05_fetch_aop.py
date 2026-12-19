"""NEON AOP discrete-return lidar (DP1.30003.001) cookies for the selected NEON VST units (100 m discs; resumable).

Units: derived/units_selected.parquet (03), both lidar sets: "3dep" rows get the AOP flight nearest the same survey,
"aop_only" rows a same-year flight (03 docstring). One cookie per (unit centre, flight month).
Per site x flight month: list the classified point-cloud tiles (1 km, UTM) from the NEON data API, download only the
tiles a 100 m disc touches into a temporary directory, read each tile once with PDAL (noise classes 7 / 18 and withheld
points dropped, one circular crop per disc), join the parts of discs that span tiles, add height above ground, save,
delete the tiles. Cookies use the 3DEP cookie format and layout (eagle_als.fetch / eagle_als.cache): xyz relative to the
disc centre in the tile's UTM zone, hag, intensity, return_number, number_of_returns, classification; meta adds
site, flight month, first-return density (pts/m2) and has_rgb (RGB is recorded, not stored: user decision 10).

    sbatch data_cleaning/neon_vst/fetch_aop_delta.sbatch          # Delta CPU node
    pixi run --manifest-path envs/eagle-bench/pixi.toml env PYTHONPATH=src \\
        python data_cleaning/neon_vst/05_fetch_aop.py --dry-run   # tile count and GB per flight, no download

Output: $WORK/benchmarking/aop_cache/{cookies/<shard>/<site_id>.npz, manifest/part-*.parquet} with site_id =
NEONAOP_<site>_<YYYY-MM>__<lat>_<lon> (5 decimals); derived/aop_sites.parquet maps unit_id -> site_id. A flight month
whose units all have a manifest record is skipped on rerun; --retry-failed refetches the units without an 'ok' cookie. Token: $NEON_API_KEY.
"""
import argparse
import os
import re
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from pyproj import Transformer

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from eagle_als.cache import cookie_path, read_manifest  # noqa: E402
from eagle_als.fetch import DROP_CLASSES, height_above_ground, save_cookie, validate_cookie  # noqa: E402

API = "https://data.neonscience.org/api/v0"
PRODUCT = "DP1.30003.001"
RAW = ROOT / "datasets/raw/neon_vst"
WORK = Path(os.environ.get("WORK", "/work/hdd/bjud/sammlapp"))
RADIUS = 100.0
# fields kept from a tile, in one fixed dtype: tiles of one flight can differ in LAS point format (GPS time, RGB, scan
# channel), and parts of a disc that spans such tiles could not be joined otherwise
POINT = np.dtype([("X", "f8"), ("Y", "f8"), ("Z", "f8"), ("Intensity", "u2"), ("ReturnNumber", "u1"),
                  ("NumberOfReturns", "u1"), ("Classification", "u1"), ("Red", "u2")])
TILE = re.compile(r"_(\d{6,7})_(\d{7})_classified_point_cloud", re.I)


def api_get(path, token, tries=6):
    """JSON of a NEON API path, with backoff on 429 / 5xx / connection errors."""
    for k in range(tries):
        try:
            r = requests.get(f"{API}/{path}", headers={"X-API-Token": token} if token else {}, timeout=120)
            if r.status_code == 200:
                return r.json()["data"]
            if r.status_code not in (429, 500, 502, 503, 504):
                r.raise_for_status()
        except requests.ConnectionError:
            pass
        time.sleep(30 * 2 ** k)
    raise RuntimeError(f"NEON API {path}: still failing after {tries} tries")


def flight_months(token):
    """{site: [YYYY-MM, ...]} with DP1.30003.001 data."""
    d = api_get(f"products/{PRODUCT}", token)
    return {s["siteCode"]: sorted(s["availableMonths"]) for s in d["siteCodes"]}


def utm_epsg(zone):
    """EPSG code of a NEON utmZone string such as '17N'."""
    z = str(zone).strip()
    return (32600 if z.upper().endswith("N") else 32700) + int(z[:-1])


def load_units():
    """Selected units with their AOP flight month, UTM position and cookie site_id."""
    u = pd.read_parquet(RAW / "derived/units_selected.parquet")
    u = u.dropna(subset=["neon_aop_year", "neon_aop_month"]).copy()
    u["month"] = [f"{int(y)}-{int(m):02d}" for y, m in zip(u.neon_aop_year, u.neon_aop_month)]
    u["epsg"] = u.utmZone.map(utm_epsg)
    u["ux"], u["uy"] = np.nan, np.nan
    for epsg, g in u.groupby("epsg"):
        x, y = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg}", always_xy=True).transform(g.lon.to_numpy(), g.lat.to_numpy())
        u.loc[g.index, "ux"], u.loc[g.index, "uy"] = x, y
    u["site_id"] = [f"NEONAOP_{s}_{m}__{la:.5f}_{lo:.5f}" for s, m, la, lo in zip(u.siteID, u.month, u.lat, u.lon)]
    return u


def resolve_month(site, month, months):
    """The DP1.30003 month for (site, month): itself if listed, else the listed month of the same year, else None."""
    avail = months.get(site, [])
    if month in avail:
        return month
    same = [m for m in avail if m[:4] == month[:4]]
    return same[0] if same else None


def to_tile_zone(files, units):
    """Units with ux, uy, epsg in the UTM zone of the flight's tiles, chosen per unit: the plot's recorded zone if its disc
    meets a listed tile there, else a neighbouring zone that does (else unchanged). Plots and tiles can be in different
    zones, and the plots of one site in two (BLAN: 17N and 18N, tiles in 17N)."""
    best = units.copy()
    found = pd.Series(False, index=units.index)
    for dz in (0, -1, 1):
        g = units[~found].copy()
        g["epsg"] = g.epsg + dz
        for epsg, h in g.groupby("epsg"):
            x, y = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg}", always_xy=True).transform(h.lon.to_numpy(), h.lat.to_numpy())
            g.loc[h.index, "ux"], g.loc[h.index, "uy"] = x, y
        hit = g[np.array([len(tiles_for(files, g.iloc[[i]])) > 0 for i in range(len(g))], dtype=bool)]
        best.loc[hit.index, ["epsg", "ux", "uy"]] = hit[["epsg", "ux", "uy"]]
        found[hit.index] = True
    return best


def tiles_for(files, units):
    """{(e0, n0): file dict} of the tiles whose 1 km square meets a 100 m disc of `units`."""
    tiles = {}
    for f in files:
        m = TILE.search(f["name"])
        if m and f["name"].lower().endswith(".laz"):
            tiles[(int(m.group(1)), int(m.group(2)))] = f
    need = {}
    for x, y in zip(units.ux, units.uy):
        for e0 in {int((x - RADIUS) // 1000) * 1000, int((x + RADIUS) // 1000) * 1000}:
            for n0 in {int((y - RADIUS) // 1000) * 1000, int((y + RADIUS) // 1000) * 1000}:
                if (e0, n0) in tiles:
                    need[(e0, n0)] = tiles[(e0, n0)]
    return need


def download(f, dest, tries=4):
    """Stream one file to `dest` (skips a complete existing file)."""
    if dest.exists() and dest.stat().st_size == int(f["size"]):
        return dest
    for k in range(tries):
        try:
            with requests.get(f["url"], stream=True, timeout=300) as r:
                r.raise_for_status()
                tmp = dest.with_suffix(".part")
                with open(tmp, "wb") as fh:
                    for chunk in r.iter_content(1 << 22):
                        fh.write(chunk)
            tmp.rename(dest)
            return dest
        except Exception:
            time.sleep(20 * 2 ** k)
    raise RuntimeError(f"download failed: {f['name']}")


def to_point(a):
    """PDAL array -> POINT fields (Red = 0 where the tile has no RGB)."""
    b = np.zeros(len(a), POINT)
    for f in POINT.names:
        if f in a.dtype.names:
            b[f] = a[f]
    return b


def crop_tile(path, units):
    """{site_id: structured point array} of the discs of `units` inside one tile. One PDAL read (noise and withheld
    points dropped, cut to the discs' bounding box), then each disc is selected in numpy (discs of one tower plot's
    subplots overlap, so a multi-geometry PDAL crop could not be mapped back to units unambiguously)."""
    import json

    import pdal

    expr = " && ".join([f"Classification != {c}" for c in DROP_CLASSES] + ["Withheld != 1"])
    x0, x1 = units.ux.min() - RADIUS, units.ux.max() + RADIUS
    y0, y1 = units.uy.min() - RADIUS, units.uy.max() + RADIUS
    pipe = pdal.Pipeline(json.dumps({"pipeline": [
        {"type": "readers.las", "filename": str(path)},
        {"type": "filters.crop", "bounds": f"([{x0}, {x1}], [{y0}, {y1}])"},
        {"type": "filters.expression", "expression": expr},
    ]}))
    pipe.execute()
    a = np.concatenate([to_point(v) for v in pipe.arrays]) if pipe.arrays else np.zeros(0)
    out = {}
    if len(a) == 0:
        return out
    x, y = a["X"], a["Y"]
    for sid, ux, uy in zip(units.site_id, units.ux, units.uy):
        m = (x - ux) ** 2 + (y - uy) ** 2 <= RADIUS ** 2
        if m.any():
            out[sid] = a[m]
    return out


def make_cookie(parts, unit, month):
    """(cookie dict, meta dict, record) of one unit from its tile parts."""
    a = np.concatenate(parts)
    ux, uy = unit.ux, unit.uy
    xyz = np.stack([a["X"] - ux, a["Y"] - uy, a["Z"]], axis=1).astype(np.float32)
    cls = a["Classification"].astype(np.uint8)
    hag, has_ground = height_above_ground(xyz, cls)
    cookie = dict(xyz=xyz, hag=hag, intensity=a["Intensity"].astype(np.uint16),
                  return_number=a["ReturnNumber"].astype(np.uint8),
                  number_of_returns=a["NumberOfReturns"].astype(np.uint8), classification=cls)
    first = int((a["ReturnNumber"] == 1).sum())
    has_rgb = bool((a["Red"] > 0).any())
    meta = dict(tile=f"NEON_AOP_{unit.siteID}_{month}", lat=float(unit.lat), lon=float(unit.lon), epsg=int(unit.epsg),
                radius=RADIUS, n_points=int(len(xyz)), has_ground=bool(has_ground), collection_year=int(month[:4]),
                flight_month=month, site=unit.siteID, ql=None, source="NEON AOP DP1.30003.001",
                first_return_density=first / (np.pi * RADIUS ** 2), point_density=len(xyz) / (np.pi * RADIUS ** 2),
                has_rgb=has_rgb)
    return cookie, meta


def process_flight(site, month, units, files, out, tmp, workers):
    """Fetch all cookies of one site x flight month; returns manifest records."""
    need = tiles_for(files, units)
    d = tmp / f"{site}_{month}"
    d.mkdir(parents=True, exist_ok=True)
    recs, parts = [], {}
    try:
        with ThreadPoolExecutor(workers) as ex:
            paths = list(ex.map(lambda kv: download(kv[1], d / kv[1]["name"]), need.items()))
        for (e0, n0), p in zip(need, paths):
            near = units[(units.ux > e0 - RADIUS) & (units.ux < e0 + 1000 + RADIUS) &
                         (units.uy > n0 - RADIUS) & (units.uy < n0 + 1000 + RADIUS)]
            for sid, a in crop_tile(p, near).items():
                parts.setdefault(sid, []).append(a)
            p.unlink()
    finally:
        shutil.rmtree(d, ignore_errors=True)
    for u in units.itertuples(index=False):
        path = cookie_path(out, u.site_id)
        rec = dict(path=str(path), tile=f"NEON_AOP_{site}_{month}", flight_month=month, lat=u.lat, lon=u.lon, status="ok", n_points=0,
                   error="", site_id=u.site_id, timestamp=pd.Timestamp.now(), has_ground=False, unit_id=u.unit_id,
                   n_tiles=len(need), first_return_density=np.nan, has_rgb=False)
        if u.site_id not in parts:
            rec["status"] = "empty" if need else "no_tile"
        else:
            try:
                cookie, meta = make_cookie(parts[u.site_id], u, month)
                rec.update(n_points=meta["n_points"], has_ground=meta["has_ground"],
                           first_return_density=meta["first_return_density"], has_rgb=meta["has_rgb"])
                if meta["n_points"] < 100:
                    rec["status"] = "too_few_points"
                else:
                    validate_cookie(cookie)
                    save_cookie(path, cookie, meta)
            except Exception as e:
                rec["status"], rec["error"] = "error", repr(e)[:300]
        recs.append(rec)
    return recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(WORK / "benchmarking/aop_cache"))
    ap.add_argument("--tmp", default=None, help="tile download dir (default $TMPDIR or <out>/tmp)")
    ap.add_argument("--workers", type=int, default=8, help="concurrent tile downloads per flight")
    ap.add_argument("--token", default=os.environ.get("NEON_API_KEY"))
    ap.add_argument("--max-hours", type=float, default=None, help="stop before starting a flight after this")
    ap.add_argument("--retry-failed", action="store_true", help="also refetch sites whose last record is not 'ok'")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    t0 = time.time()
    out = Path(a.out)
    (out / "manifest").mkdir(parents=True, exist_ok=True)
    tmp = Path(a.tmp or os.environ.get("TMPDIR") or out / "tmp")
    u = load_units()
    months = flight_months(a.token)
    u["month_l1"] = [resolve_month(s, m, months) for s, m in zip(u.siteID, u.month)]
    u[["unit_id", "lidar_set", "siteID", "month", "month_l1", "site_id", "lat", "lon"]].to_parquet(
        RAW / "derived/aop_sites.parquet", index=False)
    m = read_manifest(out)
    done = set((m[m.status == "ok"] if a.retry_failed else m).site_id.astype(str))
    todo = u[~u.site_id.isin(done)]
    print(f"[aop] {len(u)} units, {u.site_id.nunique()} cookies, {len(todo)} to do; "
          f"{int(u.month_l1.isna().sum())} without a DP1.30003 month", flush=True)
    total_gb = 0.0
    for (site, month), g in todo.groupby(["siteID", "month"]):
        m1 = g.month_l1.iloc[0]
        if a.max_hours and (time.time() - t0) / 3600 > a.max_hours:
            print(f"[aop] --max-hours reached, stopping before {site} {month}", flush=True)
            break
        files = api_get(f"data/{PRODUCT}/{site}/{m1}", a.token)["files"] if m1 else []
        g = to_tile_zone(files, g)
        need = tiles_for(files, g)
        if not need:  # flight does not reach the plots (SOAP 2023): nearest other flight that does, later on ties
            yr = int(month[:4])
            for alt in sorted((m for m in months.get(site, []) if m != m1), key=lambda m: (abs(int(m[:4]) - yr), -int(m[:4]))):
                f2 = api_get(f"data/{PRODUCT}/{site}/{alt}", a.token)["files"]
                g2 = to_tile_zone(f2, g)
                if tiles_for(f2, g2):
                    print(f"[aop] {site} {month}: flight {m1} misses the plots, using {alt}", flush=True)
                    files, g, m1 = f2, g2, alt
                    need = tiles_for(files, g)
                    break
        gb = sum(int(f["size"]) for f in need.values()) / 1e9
        total_gb += gb
        print(f"[aop] {site} {month} (files {m1}): {len(g)} units, {len(need)} tiles, {gb:.1f} GB", flush=True)
        if a.dry_run:
            continue
        t1 = time.time()
        recs = process_flight(site, m1 or month, g.drop_duplicates("site_id"), files, out, tmp, a.workers)
        pd.DataFrame(recs).to_parquet(out / "manifest" / f"part-{site}-{month}-{int(time.time())}.parquet", index=False)
        st = pd.Series([r["status"] for r in recs]).value_counts().to_dict()
        print(f"[aop]   {st} in {time.time() - t1:.0f} s ({gb * 1e3 / max(time.time() - t1, 1):.0f} MB/s)", flush=True)
    print(f"[aop] {'planned' if a.dry_run else 'processed'} {total_gb:.0f} GB", flush=True)


if __name__ == "__main__":
    main()
