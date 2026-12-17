# PNW CMS forest inventory plots (RDS-2020-0026)

**Status (2026-12-17): ingestion steps 1-6 done (raw data, profile, metric conversion, location filters, 3DEP match,
year-gap table). Not exported or registered yet: the user picks the targets and the plot radius first (see "Decisions
needed").**

Field plots used by Hudak et al. (2020) to map aboveground biomass across the northwestern USA from lidar, Landsat,
topography and climate. Every plot is a fixed-area plot with a differentially corrected GNSS centre, measured within
3 years of a project lidar flight. Trees are stored in Forest Vegetation Simulator (FVS) input format, in English units,
and **trees with DBH < 5.0 in (12.7 cm) were removed by the provider**.

## Source

| item | value |
|---|---|
| citation | Fekety, P.A.; Hudak, A.T.; Bright, B.C. 2020. Field observations for "A carbon monitoring system for mapping regional, annual aboveground biomass across the northwestern USA". Fort Collins, CO: Forest Service Research Data Archive. https://doi.org/10.2737/RDS-2020-0026 |
| paper | Hudak et al. 2020, Environ. Res. Lett. 15: 095003, https://doi.org/10.1088/1748-9326/ab93f9 |
| version | published 2020-04-29, metadata update 2024-04-18 |
| download | manual, by the user, into `datasets/raw/PNW_CMS/` (on Delta, 2026-12-17; date is the folder's mtime). Files unmodified |
| licence | US Government funded, usable without permission; cite the data publication |
| SHA-256 | `PlotData.csv` 638cf684...3960, `TreeData.csv` c8340fbd...23e7, `ProjectSource.csv` a410260a...802f, `SpeciesCodes.csv` 03d2f3be...d13f (full hashes: `sha256sum datasets/raw/PNW_CMS/*/*`) |

Contents: 2,680 plots (`Data/PlotData.csv`, one row per `STAND_ID`), 62,914 tree records (`Data/TreeData.csv`), 25
projects from 2002-2017 in WA, OR and ID (`Supplements/ProjectSource.csv`), 53 species codes (USDA PLANTS;
`Supplements/SpeciesCodes.csv` is latin-1 encoded). 1,125 of the paper's 3,805 plots were withheld (private land,
non-federal funding). Documentation: `datasets/raw/PNW_CMS/file_index/_metadata_RDS-2020-0026.html`.

## Run order (repo root, `PYTHONPATH=src`, default pixi env; ~1 min in total, no network)

1. `pixi run python data_cleaning/pnw_cms/01_build_plots.py`: metric conversion, tree QC, plot filters, plot metrics ->
   `datasets/raw/PNW_CMS/derived/{trees_metric,plots_metric}.parquet`, `catalog/{filter_counts,crs_check,tree_qc_counts,project_summary}.csv`
2. `02_match_lidar.py`: `eagle_als.match.match_3dep` on (lat, lon, inventory year), provisional spatial split ->
   `derived/plots_matched.parquet`, `derived/als_sites.parquet` (297 cookie sites), `catalog/{year_gap_counts,match_by_project}.csv`
3. `03_figures.py` -> `figures/01_map_match.png`, `02_year_gap.png`, `03_targets.png`
4. `04_lidar_sources.py [--wesm path]` (network: OpenTopography catalog API, DOGAMI layer; WESM.gpkg on disk): public
   lidar beyond the AWS 3DEP index -> `catalog/lidar_sources_by_plot.csv`, `lidar_best_source.csv`,
   `lidar_sources_by_project.csv`, `dogami_projects_by_plot.csv`
5. `05_probe_lidar_sources.py [tmpdir]`: samples points from each source type -> `catalog/lidar_source_probe.csv`

## Units and conversions (01)

| raw (FVS) | stored as | factor |
|---|---|---|
| DBH, DG (in) | `dbh_cm`, `dg_cm` | x 2.54 |
| HT, HTTOPK, CANOPY_BASE_HT (ft) | `ht_m`, `httopk_m`, `canopy_base_ht_m` | x 0.3048 |
| ELEVFT (ft) | `elev_m` | x 0.3048 |
| trees per acre | `tph` (trees per ha represented by a record) | / 0.40468564 |
| plot size (1/acres) | `subplot_area_m2`, `plot_radius_m` | 4046.86 m2 / E |

Tree expansion follows the FVS convention: a record represents `TREE_COUNT x E / NUM_PLOTS` trees per acre, with
E = -BASAL_AREA_FACTOR (inverse large-tree plot area) for DBH >= BRK_DBH and INV_PLOT_SIZE below it. Eleven projects
(USFS Region 6, Idaho Panhandle NF and others; SlateCreek partly) use BASAL_AREA_FACTOR = 0, INV_PLOT_SIZE = 1, BRK_DBH = 999: their
TREE_COUNT already is trees per acre, and the plot size is read from it (10 -> 1/10 acre). Plot sizes found:

| projects | large-tree plot | radius |
|---|---|---|
| most Idaho projects, Damon, SlateCreek, UpperLolo, MoscowMtn | 1/10 acre, 405 m2 | 11.3 m |
| CoosBay | 1/8 acre, 506 m2 | 12.7 m |
| StJoe, ColvilleNF2016/2017 | 1/5 acre, 809 m2 | 16.1 m |
| USFSR6_OchocoNF | 1/4.5 acre, 899 m2 | 16.9 m |
| USFSR6_FSVeg, USFSR6_FremontWinemaNF | 1/4 acre, 1,012 m2 | 17.9 m |
| DCEF_NFP | 1/24 acre, 169 m2 | 7.3 m |
| PREF_FIA2011 | FIA cluster: 4 subplots of 1/24 acre, centres up to 36.6 m apart | 7.3 m each, footprint 43.9 m |

## Coordinates (CRS)

`LATITUDE` / `LONGITUDE` in decimal degrees. **The datum is not stated** in the metadata or the paper ("Projected plot
locations to LATITUDE and LONGITUDE, if needed"); `crs_status: unverified`. NAD83 or WGS84 would differ by ~1 m; a
NAD27 origin would shift points by ~100 m in this region. Evidence that the coordinates are good: the provider fitted
these plots against their lidar (R2 = 0.8 for biomass), and 272 of the 297 matched plots below fall on that same lidar
acquisition. Worth confirming with the authors before export, and a quick check is possible after caching: correlate
`top_height_m_imp` with the cookie's canopy height p95 at 0 m vs shifted offsets. `check_lonlat`: all 2,680 inside the
metadata bounding box, none swapped (`catalog/crs_check.csv`). Precision: most coordinates have 6-13 decimals (projected
then converted); 6 plots have < 4 decimals and are dropped.

## Filters (`catalog/filter_counts.csv`)

| step | plots | dropped | why |
|---|---|---|---|
| all plots | 2,680 | | |
| valid lat/lon inside the metadata bounding box | 2,680 | 0 | |
| >= 4 decimals on lat and lon | 2,674 | 6 | 2-3 decimals (110-1,100 m) cannot place a 7-18 m plot (BuncoRoush, CampDawson, Homestead, TepeeCreek, PREF_FIA, 1 FSVeg) |
| (kept) plots without tree records | 91 | 0 | zero-tree plots, FVS convention; comments say grassy field, meadow, clearcut, "no trees" |
| 3DEP footprint with a collection year | 1,045 | 1,629 | `match_3dep` |
| 3DEP gap <= 3 y | **297** | 748 | repo standard |

## 3DEP match (`catalog/match_by_project.csv`, `catalog/year_gap_counts.csv`)

**39% of plots (1,045 / 2,674) lie in a 3DEP (AWS EPT) footprint, and 11% (297) within 3 years of the inventory.**

| N (max gap, y) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| plots | 95 | 198 | 296 | 297 | 398 | 533 |
| train / test (provisional split) | 40 / 55 | 73 / 125 | 163 / 133 | 164 / 133 | 216 / 182 | 281 / 252 |

- The 297 come from 8 projects, almost all in northern Idaho: StJoe 79, MoscowMtn2003 84, SlateCreek 83, UpperLolo 26
  (these 272 match **the same lidar acquisition the provider used**, now in 3DEP as `USGS_LPC_ID_SaintJoe_2003`,
  `..._MoscowMountain_2003`, `..._SlateLolo_2006`), CampDawson2017 9, BuncoRoush2017 7, USFSR6_FSVeg 6, CFLRA 3.
- No 3DEP footprint at all: CoosBay (890 plots, BLM South Coast 2009 lidar), DCEF_NFP, Stanley, TepeeCreek, Sanchez2016,
  and most of FSVeg (Lane County, Upper Rogue, Tulalip) and OchocoNF. All of southwest Oregon, which holds the tallest
  and densest stands, is lost.
- Covered but too far in time: the project's own lidar is not in 3DEP, only a 2019-2023 QL1/QL2 collection (Colville
  2022, Northern Idaho 2019 for PREF and PREF_FIA, Upper John Day 2020 for Damon, North Fork Payette 2020 for
  CascadeEastZone = gap 12, Fremont-Winema 2020/2022). MoscowMtn2009 matches the 2003 flight (gap 6) because the
  2007/2009 flights are not in 3DEP.
- Signed gaps in the N <= 3 set: -3..+2 y (lidar mostly before the inventory). Larger N buys plots from forests that
  were harvested or burned in between (the paper excluded such plots), so N = 3 stays the recommendation.
- Provisional split (standard `spatial_split`, 0.25 deg blocks): 20 blocks, 8 test; test share 0.45, but whole projects
  fall on one side (MoscowMtn2003 and UpperLolo all test, SlateCreek and CampDawson all train). 297 plots in 20 blocks is
  a small, clustered task: expect noisy scores.
- Plot radius in the 297: 11.3 m (212), 16.1 m (StJoe 79), 17.9 m (FSVeg 6).

## Lidar beyond the AWS 3DEP index (04, 2026-12-17)

General notes on these sources (catalog, access, streaming, how they differ from 3DEP): `data_cleaning/LIDAR_SOURCES.md`.

**2,027 of 2,674 plots (76%) have public lidar within 3 years, 1,963 of them on the flight the provider paired with
the plot** (vs 297 on AWS 3DEP). 1,659 are on streamable sources (AWS EPT or NOAA EPT/COPC).

| source (first with gap <= 3 y wins) | plots | format | projects |
|---|---|---|---|
| USGS 3DEP AWS EPT (current pipeline) | 297 | EPT | StJoe, MoscowMtn2003, SlateCreek, UpperLolo, CampDawson, BuncoRoush, CFLRA, 6 FSVeg |
| NOAA Digital Coast | 1,362 | EPT + COPC | CoosBay 886 (DOGAMI South Coast 2008), OchocoNF 141, FSVeg 110, FremontWinema 92, Damon 98, Colville 35 |
| USGS LPC not on AWS (legacy work units) | 328 | plain LAZ tiles, `.vpc` tile index | PREF 96, PREF_FIA 56, DCEF_NFP 73, ClearCreek 53, OchocoNF 35, FSVeg 11, CoosBay 4 |
| OpenTopography (Idaho Lidar Consortium) | 40 | plain LAZ tiles | CascadeEastZone (South Fork Salmon 2008) |
| none found | 647 | | Colville 148, FSVeg 244 (Umatilla 2014 and Upper Rogue 2015 are DOGAMI-only, Tulalip 2013 likely WA DNR), MoscowMtn2009 89, TepeeCreek 39, Fernan 30, Stanley 27, Homestead 21, CFLRA 18, BuncoRoush 28, ... |

Per project: `catalog/lidar_sources_by_project.csv`. Caveats from sampled points (`catalog/lidar_source_probe.csv`):
the older flights have no noise class (classes 1/2 only) and at most 4 returns, the USGS legacy LAZ tiles carry no CRS,
and **`USGS_LPC_ID_SaintJoe_2003` (already used for the 79 StJoe plots) is 0.56 pts/m2 with `NumberOfReturns` = 0 on
every point**. Using these sources needs a reader for per-dataset EPT CRS (`eagle_als.fetch` assumes EPSG:3857), a LAZ
tile path, and a class-independent noise filter; see LIDAR_SOURCES.md.

## Data quality flags

| flag | extent | handling |
|---|---|---|
| no trees < 12.7 cm DBH (removed by the provider) | all | every metric is "trees >= 12.7 cm"; no regeneration / small-stem target possible; stem density and QMD are not comparable with NEON (>= 10 cm) or OFO (>= 25.4 cm) without re-thresholding |
| heights subsampled | 43% of tree records have no height; plot median share of live trees with a height 0.16 (FSVeg) to 1.0 | measured-height metrics plus `_imp` versions with missing heights from a log-log height-DBH fit per project x species (fallback variant x species, variant), as FVS does. Only 141 of the 297 plots have >= 80% measured heights |
| provider-predicted heights | FremontWinemaNF: 14-39% of heights per species lie exactly on a smooth height-DBH curve, 70% non-integer feet | not separable; treat its heights as partly modelled (it has no plot in the N <= 3 set) |
| height outliers | 110 records (HT = 500 ft PSME; 1-4 ft on 7 in trees; ...) | robust z > 5 per variant x species (MAD floored at 0.12) or > 100 m -> `ht_m` NaN, record kept |
| crown ratio column holds the height | BuncoRoush2017, Homestead2017 (CRRATIO == HT on 43%; values up to 157) | crown ratio of these projects -> NaN (928 records) |
| height to top-kill > total height | 145 records (mostly OchocoNF, 1-7 ft above) | flag `httopk_above_ht` only |
| tally records | 5 records with TREE_COUNT 46-246 where it is a count (ColvilleNF2017, CFLRA), e.g. 246 trees of 9 in DBH on a 1/5-acre plot | plot flag `suspect_tally` (4 plots, none in the N <= 3 set) |
| odd per-acre values | Damon: 22 records with TREE_COUNT 2.4-60.6 instead of 10 | used as given (trees per acre); plot size from the usual value |
| plot size for 4 FSVeg stands | TREE_COUNT = 24 only (1/24 acre?) | radius from the project's usual 1/4 acre; ambiguous |
| R6 plot sizes larger than the paper says | inferred 1,012 m2 (FSVeg, Fremont-Winema) and 899 m2 (Ochoco) vs "169 to 809 m2" in the paper | densities are right either way (TREE_COUNT is per acre); only the disc radius is uncertain. Confirm with the authors if these projects matter (6 plots at N <= 3) |
| repeat measurements | MoscowMtn2003 / MoscowMtn2009: ~80 plots re-measured 6 y later at < 2 m | split groups by location; only the 2003 visit survives N <= 3 |
| burned / dead stands | CascadeEastZone: median dead share of basal area 1.0 (post-fire) | real signal; only matters if the project enters at a larger N |
| species composition | conifer share of live basal area is 1.0 on most plots; 2 of the 297 plots are hardwood-dominated | conifer/hardwood targets carry almost no variance here |
| datum not stated | all | see Coordinates |
| FVS-only fields | DG, HTG, damage, TREEVALUE, AGE, PV codes, CONDID: 70-100% missing | not used |

## Candidate targets (plot-level, trees >= 12.7 cm DBH)

All computed in `01_build_plots.py` (`plots_metric.parquet`); live = HISTORY 0-5, snag = 6-9 (dead at the inventory).
Columns 3-4 give non-missing plots / median in the 297-plot set (all 2,674 plots in brackets).

| target | definition | NEON / OFO | n (all) | median (all) |
|---|---|---|---|---|
| `live_ba_m2ha` | live basal area | both | 297 (2,674) | 30.5 (31.0) |
| `snag_ba_m2ha` | standing-dead basal area | both | 297 | 2.4 (1.8) |
| `dead_ba_fraction` | snag / (live + snag) basal area | NEON | 277 | 0.08 (0.06) |
| `live_tree_density_per_ha` | live trees per ha | both | 297 | 346 (300) |
| `qmd_cm` | quadratic mean DBH of live trees (>= 3 trees) | both | 259 | 31.5 (34.4) |
| `large_tree_density_per_ha` | live trees >= 50 cm per ha | NEON | 297 | 24.7 (24.7) |
| `very_large_tree_density_per_ha` | live trees >= 75 cm per ha | OFO (> 75 cm) | 297 | 0 (0); 5.6 mean |
| `ba_gini` | Gini of live tree basal area, expansion-weighted (>= 5 trees) | NEON | 243 | 0.39 (0.42) |
| `top_height_m(_imp)` | mean height of the tallest 100 live trees / ha | both | 269 / 274 | 27.1 / 27.8 |
| `max_height_m(_imp)` | tallest live tree | NEON | 269 / 274 | 31.7 / 32.3 |
| `lorey_height_m(_imp)` | basal-area-weighted mean height (>= 3 trees) | NEON | 255 / 259 | 25.3 / 24.4 |
| `height_sd_m(_imp)` | SD of live tree heights (>= 5 trees) | NEON | 232 / 243 | 7.0 / 6.0 |
| `conifer_ba_m2ha`, `hardwood_ba_m2ha`, `conifer_ba_fraction` | live basal area by softwood / hardwood | OFO | 297 | conifer share 1.0 |
| `dominant_species` | species with the most live basal area (classification) | new | 274 | PSME 60, ABGR 60, THPL 48, PIPO 29, PICO 24, LAOC 18, PIEN 11, TSHE 9 |
| `n_species_live` | live species count on the plot | new | 297 | 3 |
| `mean_crown_ratio_pct` | expansion-weighted mean crown ratio | new | 248 | 51 |

Not available: small-stem / regeneration density (trees < 12.7 cm removed), downed wood, understory. Possible but not
computed: aboveground biomass (the paper's target; needs FVS-FFE or the Jenkins / NSVB equations per species; the
provider's plot AGB is not published), canopy base height (97% missing), stand age (98% missing).

Recommended set, mirroring `neon_vst` / `ofo_trees`: the basal-area group (live, snag, dead fraction), the size-density
group (density, QMD, large trees >= 50 cm, Gini) and the height group (top, Lorey, max, SD; `_imp` versions so plots
with subsampled heights are not lost). Leave out conifer/hardwood (no variance in the 297) unless CoosBay-like plots
enter later; `dominant_species` would be a small 8-class task.

## Decisions needed before export

1. **Targets**: confirm the recommended set (and measured vs `_imp` heights; `_imp` keeps 5 more plots, measured keeps
   heights untouched by a model).
2. **Radius**: one disc per task (registry `radius`). 11.3 m fits 212 of 297; StJoe plots are 16.1 m. Options: 11.3 m
   for all (StJoe discs see 49% of their plot), 16.1 m for all, or per-row radius (would need `eagle_bench` support).
3. **Lidar sources**: stay with AWS 3DEP (297 plots) or add NOAA EPT (+1,362, streamable) and the LAZ-tile sources
   (+368), as a separate `lidar_source` condition.
4. **Year gap**: N = 3 gives 297 plots; N = 5 gives 533 but adds 2019-2022 flights over 2011-2016 inventories (harvest /
   fire risk).
5. **Datum**: accept as unverified, or ask the authors (contact in the metadata).

Then: `04_export.py` (targets.yaml, `datasets/PNW_CMS_eval/`, split counts, figures), registry entry, cookie cache
(`sites_pnw_cms.parquet` -> `lidar_cache_delta.sbatch --sites ...`), features, light probes.
