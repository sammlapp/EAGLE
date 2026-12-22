# NLCD reference points: ingestion

Builds the land-cover evaluation table in [datasets/NLCD_eval/](../../datasets/NLCD_eval/README.md) (read that README for columns,
tasks and caveats) from the NLCD 2021 accuracy-assessment points: 30 m pixels labelled by trained analysts for 2016, 2019 and 2021.

## Source

| item | value |
|---|---|
| citation | Wickham et al. 2026, https://doi.org/10.5066/P9JZ7AO3 |
| files | `datasets/raw/NLCD_AA2021/` (gitignored): `AA2021Fsort_LG_DGS_merge.xlsx` (labels), `AA2021F.shp` (used for its CRS) |
| download | ingested 2026-10-08; the download date and file hashes were not recorded |
| CRS | EPSG:5070 (Albers), read from the shapefile; converted to WGS84 lat/lon |

## Run order (repo root)

| script | does | writes |
|---|---|---|
| `01_build_table.py` | long table of (point, label year), 3DEP match, split, class-balanced subset | `datasets/NLCD_eval/nlcd_lidar_eval.parquet` |
| `02_check_streaming.py` (optional) | counts lidar points within 50 m of each point; resumable | `datasets/NLCD_eval/nlcd_lidar_eval_als_status.csv` |

## Rules

| rule | why |
|---|---|
| label year = date of the interpreted imagery if within 2 years of the map epoch, else the epoch | the year the label really describes |
| each point keeps the (label year, 3DEP product) pair with the smallest gap, then the latest label year | a point has three label years, so the match is over pairs |
| gap = 0 only (`MAX_YEAR_DIFF`), stricter than the usual 3 | the three label years leave enough exact matches: 937 of 3,245 points |
| `spatial_split`, 0.25-degree blocks | protocol default |
| balanced subset: up to 100 points per Level II class, at most 10 per 3DEP project and class | otherwise a few classes and projects dominate |
| `rotation_deg` = angle of the Albers pixel against the cookie's UTM grid | features are cropped to exactly the labelled pixel |
