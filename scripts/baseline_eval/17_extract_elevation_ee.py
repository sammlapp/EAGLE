"""Sample ground elevation at every benchmark location through Google Earth Engine (minutes for ~150k points).

    python scripts/baseline_eval/17_extract_elevation_ee.py --project eagle-lidar
    python scripts/baseline_eval/17_extract_elevation_ee.py --project eagle-lidar --tasks nlcd

Input of the nearest-neighbour location baseline (06_location_baseline.py --knn). Sources: eagle_bench.elevation.
Output: one shard per run, <features>/elevation/part_<n already done>.parquet. Rerunning skips locations already sampled.
"""

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from eagle_bench import elevation  # noqa: E402
from eagle_bench.feature_sets import features_dir  # noqa: E402
from eagle_bench.tasks import TASKS, load_task  # noqa: E402


def main():
    """Sample the locations of the requested tasks that are not in the table yet and write them as one new shard."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True, help="Earth Engine cloud project id")
    ap.add_argument("--tasks", nargs="*", default=list(TASKS))
    ap.add_argument("--out", default=str(features_dir() / "elevation"))
    ap.add_argument("--workers", type=int, default=8, help="concurrent Earth Engine requests")
    a = ap.parse_args()

    import ee

    ee.Initialize(project=a.project)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pts = pd.concat([load_task(t).df[["lat", "lon"]] for t in a.tasks]).dropna()
    pts = pts.assign(key=elevation.point_key(pts)).drop_duplicates("key")
    done = elevation.load(out)  # locations sampled by earlier runs
    if len(done):
        pts = pts[~pts["key"].isin(set(done["key"]))]
    print(f"[elevation] {len(pts)} locations to do, {len(done)} done", flush=True)
    if pts.empty:
        return
    res = elevation.sample(pts.reset_index(drop=True), workers=a.workers)  # key, lat, lon, elevation, source
    res.to_parquet(out / f"part_{len(done)}.parquet")
    print(f"[elevation] wrote {len(res)} locations; sources {res['source'].value_counts().to_dict()}; "
          f"elevation {res['elevation'].min():.0f} to {res['elevation'].max():.0f} m", flush=True)


if __name__ == "__main__":
    main()
