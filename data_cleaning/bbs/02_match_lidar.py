"""Stage 2: match each BBS route to one 3DEP product, keep the surveys near it in time, and split routes train / test.

Input: datasets/BBS_eval/data/{50-StopData_Stop1,Routes_withID,Surveys}.parquet (stage 1).

A route is one place with one lidar cookie and many survey years, so the lidar is chosen first and the surveys second:
  0. surveys that started in unsuitable weather are dropped (bad_start_weather); the other BBS quality criteria are not used,
     because they concern the whole 50-stop run or the random placement of routes, and only the first stop is used here;
  1. each route start point gets the covering 3DEP product with the collection year nearest REFERENCE_YEAR, i.e. the latest
     (eagle_als.match.match_3dep);
  2. surveys within MAX_YEAR_DIFF years of that product are kept (stage 3 pools them into one row per route).
Split: eagle_als.splits.unit_split by RouteID (whole routes, stable hash).
Route start points are NAD 83 lat/lon (release metadata) and used as WGS84 as they are (about 1 m difference).

Writes
  datasets/raw/BBS/derived/route_years.parquet   one row per kept survey: RouteID, RouteDataID, year (survey year), lat, lon,
                                                 product_name_AWS, collection_year_AWS, year_diff_AWS (of the survey),
                                                 als_site_id, test_split
  catalog/filter_counts.csv, catalog/year_gap_counts.csv, catalog/crs_check.csv
Next: the lidar check (scripts/litePT/check_lidar_sources.py --dataset bbs, see the README), then 03_export.py.

    pixi run python data_cleaning/bbs/02_match_lidar.py
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from eagle_als.crs import check_lonlat  # noqa: E402
from eagle_als.match import GAP_RANGE, match_3dep  # noqa: E402
from eagle_als.splits import unit_split  # noqa: E402

DATA = ROOT / "datasets/BBS_eval/data"
DERIVED = ROOT / "datasets/raw/BBS/derived"
CAT = Path(__file__).parent / "catalog"
REFERENCE_YEAR = 2026  # nearest to this = the latest product
MAX_YEAR_DIFF = 3
BBS_BBOX = (-180, 24, -50, 75)  # USA and Canada (lon_min, lat_min, lon_max, lat_max)



def bad_start_weather(s):
    """True where the wind / sky at the start of the run is unacceptable by the BBS weather table (RunType.pdf, page 2).

    The table crosses start and end conditions; only the first stop is used, so the start conditions are taken for both:
    wind of Beaufort 5 or more, or Beaufort 4 with drizzle (sky 5) or showers (sky 8). Code 9 = no data counts as
    unacceptable, as in the BBS rule.
    """
    return (s.StartWind >= 5) | (s.StartSky == 9) | ((s.StartWind == 4) & s.StartSky.isin([5, 8]))


def main():
    """Match, filter by year gap, split, and write the route-year table and the counts."""
    DERIVED.mkdir(parents=True, exist_ok=True)
    CAT.mkdir(exist_ok=True)
    stop1 = pd.read_parquet(DATA / "50-StopData_Stop1.parquet", columns=["RouteDataID", "RouteID", "Year"])
    surveys = stop1.drop_duplicates("RouteDataID").rename(columns={"Year": "year"})
    weather = pd.read_parquet(DATA / "Surveys.parquet", columns=["RouteDataID", "StartWind", "StartSky"])
    surveys = surveys.merge(weather, on="RouteDataID", validate="1:1")
    routes = pd.read_parquet(DATA / "Routes_withID.parquet", columns=["RouteID", "Latitude", "Longitude"])
    routes = routes.rename(columns={"Latitude": "lat", "Longitude": "lon"})
    routes = routes[routes.RouteID.isin(surveys.RouteID)]
    check_lonlat(routes.lat, routes.lon, bbox=BBS_BBOX).to_csv(CAT / "crs_check.csv", index=False)
    counts = [("1. surveyed routes", len(routes), len(surveys))]
    surveys = surveys[~bad_start_weather(surveys)].drop(columns=["StartWind", "StartSky"])
    routes = routes[routes.RouteID.isin(surveys.RouteID)]
    counts.append(("2. acceptable weather at the start of the run", len(routes), len(surveys)))

    # -> covered routes with product_name_AWS, collection_year_AWS, als_site_id
    matched, _ = match_3dep(routes.assign(reference_year=REFERENCE_YEAR), "lat", "lon", "reference_year")
    matched = matched[["RouteID", "lat", "lon", "product_name_AWS", "collection_year_AWS", "als_site_id"]]
    d = surveys.merge(matched, on="RouteID")
    d["year_diff_AWS"] = (d.year - d.collection_year_AWS).abs()
    d["test_split"] = unit_split(d, "RouteID")
    counts.append(("3. covered by a 3DEP footprint with a collection year", d.RouteID.nunique(), len(d)))

    gaps = []
    for n in GAP_RANGE:
        k = d[d.year_diff_AWS <= n]
        r = k.drop_duplicates("RouteID")
        gaps.append({"max_year_diff_N": n, "n_surveys": len(k), "n_routes": len(r),
                     "n_routes_train": int((~r.test_split).sum()), "n_routes_test": int(r.test_split.sum())})
    pd.DataFrame(gaps).to_csv(CAT / "year_gap_counts.csv", index=False)

    d = d[d.year_diff_AWS <= MAX_YEAR_DIFF].sort_values(["RouteID", "year", "RouteDataID"])
    counts.append((f"4. survey within {MAX_YEAR_DIFF} years of the lidar", d.RouteID.nunique(), len(d)))
    fc = pd.DataFrame(counts, columns=["step", "n_routes", "n_surveys"])
    fc["dropped_routes"] = (-fc.n_routes.diff()).fillna(0).astype(int)
    fc["dropped_surveys"] = (-fc.n_surveys.diff()).fillna(0).astype(int)
    fc.to_csv(CAT / "filter_counts.csv", index=False)
    d.to_parquet(DERIVED / "route_years.parquet", index=False)
    print(fc.to_string(index=False), "\n", pd.DataFrame(gaps).to_string(index=False), sep="")


if __name__ == "__main__":
    main()
