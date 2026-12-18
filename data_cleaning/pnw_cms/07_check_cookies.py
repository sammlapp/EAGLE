"""Check the cached lidar cookies of the PNW CMS plots against the field data: evidence for the open decisions.

    PYTHONPATH=src pixi run --manifest-path envs/eagle-bench/pixi.toml python data_cleaning/pnw_cms/07_check_cookies.py \
        --cache $WORK/benchmarking/als_cache --workers 16

1. Coverage per project: cookie status, points in the plot disc, first-return density.
2. Radius: Spearman correlation of canopy height (95th percentile of height above ground) with field top height, and of
   canopy cover (share of first returns > 2 m; all returns where return numbers are missing) with live basal area, for discs
   of several radii and for each plot's own radius.
3. Location (datum not stated): the canopy-height correlation with the disc moved 10-80 m in 8 directions. If the coordinates
   are right it peaks at 0 m. A NAD27 origin (~100 m) is past the cookie's edge but would show as a rise towards one side.
Outputs: catalog/cookie_check_{projects,radius,offset}.csv. Only plots with lidar gap <= 3 y.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from eagle_als.cache import cookie_path, read_manifest

RAW = Path("datasets/raw/PNW_CMS/derived")
CAT = Path("data_cleaning/pnw_cms/catalog")
RADII = [11.3, 12.7, 16.1, 17.9, 25.0, 30.0]
OFFSETS = [10, 20, 40, 80]
DIRS = {"E": (1, 0), "NE": (.7071, .7071), "N": (0, 1), "NW": (-.7071, .7071), "W": (-1, 0), "SW": (-.7071, -.7071),
        "S": (0, -1), "SE": (.7071, -.7071)}


def disc(z, r, dx=0.0, dy=0.0):
    """(n points, HAG p95, cover above 2 m, first returns per m2) in a disc of radius r centred at (dx, dy)."""
    xyz, hag, rn, cls = z
    m = (xyz[:, 0] - dx) ** 2 + (xyz[:, 1] - dy) ** 2 <= r * r
    m &= np.isfinite(hag) & (hag > -2) & (hag < 100) & ~np.isin(cls, (7, 18))  # older flights have no noise class
    if m.sum() < 10:
        return int(m.sum()), np.nan, np.nan, 0.0
    h, first = hag[m], rn[m] == 1
    cover = (h[first] > 2).mean() if first.any() else (h > 2).mean()
    return int(m.sum()), float(np.percentile(h, 95)), float(cover), float(first.sum() / (np.pi * r * r))


def one(args):
    """All disc measurements of one plot: a flat dict (None if the cookie is unreadable)."""
    path, pid, own = args
    try:
        c = np.load(path, allow_pickle=False)
        z = (c["xyz"], c["hag"], c["return_number"], c["classification"])
    except Exception as e:
        return dict(plot_id=pid, error=repr(e)[:200])
    out = dict(plot_id=pid)
    for r in RADII + ["own"]:
        out[f"n_{r}"], out[f"p95_{r}"], out[f"cover_{r}"], out[f"dens_{r}"] = disc(z, own if r == "own" else r)
    for k in OFFSETS:
        for d, (ux, uy) in DIRS.items():
            out[f"p95_off_{k}_{d}"] = disc(z, min(own, 99.0 - k), k * ux, k * uy)[1]
    return out


def rho(a, b, g=None):
    """Spearman correlation of two columns; with `g`, the n-weighted mean within groups of at least 25 rows."""
    k = a.notna() & b.notna()
    if g is None:
        return a[k].corr(b[k], method="spearman")
    v = [(len(i), a[i].corr(b[i], method="spearman")) for i in g[k].groupby(g[k]).groups.values() if len(i) >= 25]
    return np.average([x for _, x in v], weights=[n for n, _ in v]) if v else np.nan


def main():
    """Measure every cookie, then write the three summary tables."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    d = pd.read_parquet(RAW / "plots_matched.parquet")
    d = d[d.year_diff_AWS <= 3].reset_index(drop=True)
    m = read_manifest(a.cache).set_index("site_id").status
    d["status"] = d.als_site_id.map(m).fillna("not fetched")
    print("[07] cookie status:", d.status.value_counts().to_dict(), flush=True)
    ok = d[d.status == "ok"]
    assert len(ok), "no cookies fetched yet"
    jobs = [(str(cookie_path(a.cache, s)), p, float(r)) for s, p, r in zip(ok.als_site_id, ok.plot_id, ok.plot_radius_m)]
    with ProcessPoolExecutor(a.workers) as ex:
        res = pd.DataFrame(list(ex.map(one, jobs, chunksize=8)))
    if "error" in res:
        print("[07] unreadable cookies:", int(res.error.notna().sum()))
    d = d.merge(res, on="plot_id", how="left")

    pr = d.groupby("project").agg(n=("plot_id", "size"), n_ok=("status", lambda s: int((s == "ok").sum())),
                                  n_lt10_pts=("n_own", lambda s: int((s < 10).sum())), pts_median=("n_own", "median"),
                                  first_per_m2=("dens_own", "median"), p95_median=("p95_own", "median"),
                                  top_height_median=("top_height_m_imp", "median"))
    pr["rho_height"] = [rho(g.p95_own, g.top_height_m_imp) for _, g in d.groupby("project")]
    pr.round(2).to_csv(CAT / "cookie_check_projects.csv")
    rad = pd.DataFrame([dict(radius=r, rho_height=rho(d[f"p95_{r}"], d.top_height_m_imp),
                             rho_height_within=rho(d[f"p95_{r}"], d.top_height_m_imp, d.project),
                             rho_cover_ba=rho(d[f"cover_{r}"], d.live_ba_m2ha),
                             rho_cover_ba_within=rho(d[f"cover_{r}"], d.live_ba_m2ha, d.project)) for r in RADII + ["own"]])
    rad.round(3).to_csv(CAT / "cookie_check_radius.csv", index=False)
    off = pd.DataFrame([dict(offset_m=k, direction=q, rho_height_within=rho(d[f"p95_off_{k}_{q}"], d.top_height_m_imp, d.project))
                        for k in OFFSETS for q in DIRS]).pivot(index="offset_m", columns="direction", values="rho_height_within")
    off.loc[0] = rho(d.p95_own, d.top_height_m_imp, d.project)
    off.sort_index()[list(DIRS)].round(3).to_csv(CAT / "cookie_check_offset.csv")
    pd.set_option("display.width", 220)
    for t in (pr.round(2), rad.round(3), off.sort_index()[list(DIRS)].round(3)):
        print(t.to_string(), "\n")


if __name__ == "__main__":
    main()
