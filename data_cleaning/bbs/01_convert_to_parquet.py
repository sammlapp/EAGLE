"""Stage 1: convert the raw Breeding Bird Survey CSV files to parquet, for efficient storage and loading.

Input: datasets/raw/BBS/ (00_download.py; 2026 release, https://www.sciencebase.gov/catalog/item/52b1dfa8e4b0d9b325230cd9).
Output, datasets/BBS_eval/data/ (full converted data, alongside the eval task):
  50-StopData.parquet        counts at all 50 stops, one row per survey and species (AOU code)
  50-StopData_Stop1.parquet  the same for the first stop only, the one with a known position; adds RouteID
  Routes_withID.parquet      route table (start point, NAD 83), adds RouteID
  SpeciesList.parquet        AOU code -> names and taxonomy
  Surveys.parquet            one row per survey (date, protocol RPID, wind and sky at start and end, BBS quality flags)

    pixi run python data_cleaning/bbs/01_convert_to_parquet.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "datasets/raw/BBS"
OUT = ROOT / "datasets/BBS_eval/data"


def add_route_id(df):
    """Add RouteID, the unique "<country>_<state>_<route>" id (e.g. 840_02_001). Returns df."""
    df["RouteID"] = (df["CountryNum"].astype(str).str.zfill(2) + "_" + df["StateNum"].astype(str).str.zfill(2) + "_"
                     + df["Route"].astype(str).str.zfill(3))
    return df


def main():
    """Convert the five tables."""
    OUT.mkdir(parents=True, exist_ok=True)
    files = sorted((RAW / "50-StopData").glob("*.csv"))
    stops = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    stops.to_parquet(OUT / "50-StopData.parquet", index=False)

    # first stop per route
    stops = add_route_id(stops)
    stop1 = stops[["RouteDataID", "CountryNum", "StateNum", "Route", "RouteID", "RPID", "Year", "AOU", "Stop1"]]
    stop1.to_parquet(OUT / "50-StopData_Stop1.parquet", index=False)

    routes = add_route_id(pd.read_csv(RAW / "Routes.csv", encoding="latin1"))
    routes.to_parquet(OUT / "Routes_withID.parquet", index=False)

    species = pd.read_csv(RAW / "SpeciesList.csv", encoding="latin1")
    species.to_parquet(OUT / "SpeciesList.parquet", index=False)

    surveys = add_route_id(pd.read_csv(RAW / "Weather.csv", encoding="latin1", low_memory=False))
    surveys = surveys[["RouteDataID", "RouteID", "RPID", "Year", "Month", "Day", "StartWind", "EndWind", "StartSky", "EndSky",
                       "QualityCurrentID", "RunType"]]
    surveys.to_parquet(OUT / "Surveys.parquet", index=False)
    print(f"{len(files)} stop files, {len(stops):,} rows; {len(routes):,} routes; {len(species)} taxa; {len(surveys):,} surveys")


if __name__ == "__main__":
    main()
