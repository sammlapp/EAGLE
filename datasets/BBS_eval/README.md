# BBS route-level species occurrence evaluation table

North American Breeding Bird Survey (BBS) routes matched to 3DEP lidar collected within 3 years of the surveys. After selecting a lidar cookie, we pool surveys across years from -3 through +3 years relative to LiDAR collection, which gives 1-7 surveys per route. We only use the survey from the _first stop_ of the route, as this is the survey with a known position; we discard the surveys from the other stops. **One row per route**: the label of a species is 1 if it was counted at stop 1 in **any** of the route's pooled survey years, else 0. One route = one lidar cookie (the route start point), so every label refers to the one lidar product in its row. Source: BBS 2026 release, https://doi.org/10.5066/P144YU3S. Built by the scripts in [data_cleaning/bbs/](../../data_cleaning/bbs/README.md) (provenance, run order, filter counts).

(Before 2026-12-01 the task had one row per route-year, 12,934 rows, with each cookie repeated about 4.6 times. Place-level datasets pool visits first: `data_cleaning/DATASET_INGESTION.md`.)

## Files

| file | contents |
|---|---|
| `bbs_eval.parquet` | 2,813 routes (1,400 train / 1,413 test), 14 metadata columns + `RouteID` + 445 `occ__<species>` columns |
| `species_summary.csv` | per species: routes present in train and test, prevalence in each. 137 species have >= 20 presences and absences in both splits |
| `data/` | the full BBS release converted to parquet (all 50 stops, first stop, routes, species list, surveys) |
| `figures/` | split map, years and year gap, species prevalence |

## Columns

| column | meaning |
|---|---|
| `RouteID` | BBS route id as in the source (e.g. `124_93_066`); unique |
| `lat`, `lon` | route start point, from BBS `Routes.csv`: NAD 83 per the release metadata, used as WGS84 (about 1 m difference) |
| `year` | **survey year of the route = rounded mean of its survey years** (int). Used as the reference year for annual imagery (AlphaEarth, NAIP) |
| `year_mean`, `first_year`, `last_year`, `n_years` | the survey years pooled into the labels (2003-2025; median 5 years per route) |
| `product_name_AWS`, `collection_year_AWS` | the 3DEP project covering the route and **its lidar collection year** (kept separate from the survey year) |
| `year_diff_AWS` | `abs(year - collection_year_AWS)`; `year_diff_AWS_max` = largest gap over the pooled survey years (<= 3, the matching rule) |
| `als_site_id`, `als_n_points` | cookie id (`<product>__<lat>_<lon>`) and point count. 8 pairs of routes share a start point and so a cookie; 2 pairs straddle train and test (`FL_Peninsular_FDEM_Desoto_2018`, `USGS_LPC_NM_Animas_2014_LAS_2017`) |
| `test_split` | True = test. Unit split by route (not spatial blocks), a stable hash of `RouteID` |
| `occ__<species>` | 0/1, species counted at stop 1 in any pooled survey year |

## Caveats

- Labels are **stop-1 counts only** (the first of 50 stops), not whole-route counts; the lidar disc (150 m registry radius; cookies hold 100 m) covers the area around the route start.
- Pooling years makes "occurrence" mean "counted in some year within +/-3 years of the lidar", not "on the day of a survey". Abundance and effort (years pooled: `n_years`) are not modelled: routes with more years have more chances to see a species.
- **Dropped taxa:** unidentified birds (`unid. ...`), hybrids (`hybrid A x B`, `Brewster's Warbler (A x B)`), and subspecies/form records written `(Form) Species` (e.g. `(Oregon Junco) Dark-eyed Junco`). Their counts are not added to the parent species, so e.g. Dark-eyed Junco is under-recorded where observers entered a form. Species never counted on a matched route are dropped.
- **Quality filter: weather at the start of the run only** (wind below Beaufort 5, and below 4 with drizzle or showers; BBS's own table applied to the start conditions, because only stop 1 is used). It removed 33 surveys and no route. The other BBS criteria (`RunType`, `QualityCurrentID`: date, time, completion, protocol, random placement) are not applied; the columns are in `data/Surveys.parquet`.
- Matching used the 3DEP product nearest 2026, then kept surveys within 3 years of it.
- Rebuilt 2026-12-22 with the corrected 3DEP collection years (before: 2,788 routes, some surveys more than 3 years from the lidar). Scores from before that date refer to the old table.
