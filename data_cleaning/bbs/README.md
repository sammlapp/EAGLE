# Breeding Bird Survey dataset ingestion

The North American Breeding Bird Survey (BBS) is a yearly bird monitoring effort along roadside routes in the United States and
Canada. Each route has 50 stops, with a 3-minute count at each. We use the first stop only, the one with a known position, and
match it to 3DEP lidar. Output: [datasets/BBS_eval/](../../datasets/BBS_eval/README.md), one row per route.

## Source

| item | value |
|---|---|
| citation | Ziolkowski Jr., D.J., Lutmerding, M., Skalos, S.M., English, W.B., and Hudson, M-A.R., 2026, North American Breeding Bird Survey Dataset 1966 - 2025: U.S. Geological Survey data release, https://doi.org/10.5066/P144YU3S |
| page | https://www.sciencebase.gov/catalog/item/52b1dfa8e4b0d9b325230cd9 (parent of all releases); 2026 release = item `6a0b0b0ab66b0188da36aedd` |
| download | first by the user in August 2026; again on 2026-12-22 with `00_download.py` (MD5 checked, `catalog/download_log.csv`). The converted tables are identical |
| CRS | NAD 83 lat/lon of the route start point (release metadata, the `.xml` file). Used as WGS84 as is (about 1 m difference) |

## Run order

From the repo root, with `pixi run python <script>`. Raw and derived files: `datasets/raw/BBS/` (gitignored).

| step | does | writes |
|---|---|---|
| `data_cleaning/bbs/00_download.py` | downloads and verifies the release | `datasets/raw/BBS/`, `catalog/download_log.csv` |
| `data_cleaning/bbs/01_convert_to_parquet.py` | converts the large, sparse CSV files to parquet | `datasets/BBS_eval/data/`: `50-StopData`, `50-StopData_Stop1`, `Routes_withID`, `SpeciesList`, `Surveys` |
| `data_cleaning/bbs/02_match_lidar.py` | drops surveys started in unsuitable weather; one 3DEP product per route, surveys within 3 years of it, split by route | `datasets/raw/BBS/derived/route_years.parquet`, `catalog/{filter_counts,year_gap_counts,crs_check}.csv` |
| `scripts/litePT/check_lidar_sources.py --dataset bbs --cache <cookie cache>` | keeps routes whose cookie has >= 1,000 points; fetches cookies that are not cached. On Delta the cache is `$WORK/benchmarking/als_cache`; needs `PYTHONPATH=src` and the `envs/eagle-bench` environment | `derived/route_years_als_available.parquet`, `route_years_als_status.csv` |
| `data_cleaning/bbs/03_export.py` | pools the surveys of a route, drops taxa that are not species | `datasets/BBS_eval/`: `bbs_eval.parquet`, `species_summary.csv`, `figures/`; last row of `filter_counts.csv` |

## Rules

| rule | why |
|---|---|
| first stop only | the position of the other 49 stops is not published |
| acceptable weather at the start of the run (user, 2026-12-22): wind below Beaufort 5, and below 4 with drizzle or showers | BBS's own weather table (`RunType.pdf`, page 2) applied to `StartWind` / `StartSky`, because only the first stop is used. Drops 33 surveys and no route of the final table |
| other BBS criteria not used (`QualityCurrentID`, `RunType`, `RPID`, `RouteTypeDetailID`; the columns are in `Surveys` and `Routes_withID`) | user, 2026-12-22: they concern the whole 50-stop run (finish time, stops completed, end weather), date and start time, the protocol, or the random placement of routes |
| 3DEP product nearest 2026 (the latest), then surveys within 3 years of it | a route has one location and many survey years, so the lidar is chosen first. This differs from the usual match per survey year |
| one row per route, species present if counted in any kept year | place-level tables pool visits, so that a cookie appears once |
| split by route (`unit_split`), not by 0.25-degree block | routes are the sampling unit of the BBS design |
| unidentified taxa, hybrids and subspecies forms dropped | not species; their counts are not added to the parent species |

## Results

| step | routes | surveys |
|---|---|---|
| surveyed routes | 5,123 | 86,503 |
| acceptable weather at the start of the run | 5,123 | 86,176 |
| covered by a 3DEP footprint with a collection year | 3,443 | 62,546 |
| survey within 3 years of the lidar | 2,923 | 13,809 |
| usable lidar | **2,813** | 13,295 |

Routes by maximum gap N = 0..5: 1,947 / 2,629 / 2,818 / 2,923 / 3,015 / 3,061 (`catalog/year_gap_counts.csv`, before the lidar check).
The 4 rows "outside expected region" in `crs_check.csv` are real routes on Ellesmere Island (81 N), without 3DEP.

**Rebuilt 2026-12-22.** The table before (2,788 routes) used 3DEP collection years from before their correction
(`datasets/USGS_3dep/leaf_on/collection_year_changes.csv`): 697 of its 12,934 surveys, on 503 routes, were more than 3 years from the
lidar. The rebuild gained 47 routes and lost 22; no route changed side of the split.

## Legacy

The notebooks `bbs_to_parquet.ipynb` and `match_bbs_als_and_split.ipynb` and the tables in `datasets/BBS/` were replaced by the files
above and removed on 2026-12-22 (in git history before that date).
