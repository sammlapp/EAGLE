"""Stage 3b: count the 3DEP points inside each selected unit's plot (20 x 20 m square), so 03 can fall back past empty products.

For every "3dep" row of derived/units_selected.parquet whose cookie is in the shared eval cache, counts the points
inside --footprint (s20, the plot; the 11.3 m disc before 2026-12-21, same pairs flagged), without noise classes 7 / 18 (the cache fetched before
2026-11-12 kept them). Cookies with status empty / too_few_points count as 0. Rows whose cookie is not fetched yet are
skipped. Results accumulate in derived/disc_check.parquet (unit_id, product_name_AWS, als_site_id, n_disc), the input
of the fallback in 03_match_lidar.py (pairs with n_disc < its --min-disc-points are not used).

Loop (README, run order 3-5): 03 -> 04 -> cookies -> 03b -> 03 again; stop when 03 reports no new fallback.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from eagle_als.cache import cookie_path, read_manifest
from eagle_als.fetch import load_cookie
from eagle_als.footprint import inside

RAW = Path("datasets/raw/neon_vst")
CACHE = Path("/work/hdd/bjud/sammlapp/benchmarking/als_cache")


def n_in_plot(path, footprint):
    """Points of a cached cookie inside the footprint (eagle_als.footprint), noise classes 7 and 18 left out."""
    c, _ = load_cookie(path)
    x, y = c["xyz"][:, 0], c["xyz"][:, 1]
    return int((inside(x, y, footprint) & ~np.isin(c["classification"], (7, 18))).sum())


def main(cache=CACHE, footprint="s20"):
    s = pd.read_parquet(RAW / "derived/units_selected.parquet")
    s = s[s.lidar_set == "3dep"][["unit_id", "product_name_AWS", "als_site_id"]]
    out = RAW / "derived/disc_check.parquet"
    old = pd.read_parquet(out) if out.exists() else pd.DataFrame(columns=["als_site_id"])
    s = s[~s.als_site_id.isin(old.als_site_id)]
    st = read_manifest(cache).set_index("site_id").status
    s["status"] = s.als_site_id.map(st)
    s = s[s.status.notna()].copy()
    s["n_disc"] = [n_in_plot(cookie_path(cache, a), footprint) if st_ == "ok" else 0
                   for a, st_ in zip(s.als_site_id, s.status)]
    s["footprint"] = footprint
    new = pd.concat([old, s], ignore_index=True)
    new.to_parquet(out, index=False)
    print(f"[03b] {len(s)} cookies checked ({(s.n_disc == 0).sum()} with no point in the plot, {footprint}); "
          f"{len(new)} in {out}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cache", type=Path, default=CACHE)
    p.add_argument("--footprint", default="s20")
    a = p.parse_args()
    main(a.cache, a.footprint)
