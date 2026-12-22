# PNW CMS forest inventory plots (RDS-2020-0026)

**Status (2026-12-21): ingestion complete.** All decisions are made (end of this file) and nothing is left to fetch or compute.

| step | state |
|---|---|
| eval table `datasets/PNW_CMS_eval/` | 1,578 plots (938 train, 640 test), each with its own radius (11.3-17.9 m) |
| tasks | `pnw_cms` (11 regression targets) and `pnw_cms_species` (dominant species, 1,175 plots, 16 species) |
| lidar cookies (USGS 3DEP + NOAA Digital Coast) | fetched and checked against the field data (07) |
| features at each plot's radius | AlphaEarth and NAIP: all plots; ForPT and lidR: 1,569. The other 9 have no usable lidar at the plot: BuncoRoush 3, CFLRA 2, FSVeg 4 |
| light probes, with and without location | done for both tasks |
| full (CV) probes | `pnw_cms_species` done (not lidR); `pnw_cms` not run (final numbers only) |

Scores: `scripts/baseline_eval/results/`. Two plot counts appear below: **1,659** = plots paired with lidar within 3 y (output of 02);
**1,578** = the eval table, after dropping StJoe (79) and 2 plots with suspect tallies.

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

## Run order (repo root, `PYTHONPATH=src`, default pixi env; ~2 min in total; 04-05 need network)

1. `pixi run python data_cleaning/pnw_cms/01_build_plots.py`: metric conversion, tree QC, plot filters, plot metrics ->
   `datasets/raw/PNW_CMS/derived/{trees_metric,plots_metric}.parquet`, `catalog/{filter_counts,crs_check,tree_qc_counts,project_summary}.csv`
2. `02_match_lidar.py`: `eagle_als.match.match_3dep(..., sources=("AWS", "NOAA"))` on (lat, lon, inventory year),
   provisional spatial split -> `derived/plots_matched.parquet`, `derived/als_sites.parquet` (1,659 cookie sites),
   `catalog/{year_gap_counts,match_by_project}.csv`. Needs `datasets/NOAA_digital_coast/noaa_dc_resources_AWS.geojson`
   (`src/streaming/noaa/fetch_noaa_metadata.py`)
3. `03_figures.py` -> `figures/01_map_match.png`, `02_year_gap.png`, `03_targets.png`
4. `04_lidar_sources.py [--wesm path]` (network: OpenTopography catalog API, DOGAMI layer; WESM.gpkg on disk): public
   lidar beyond the AWS 3DEP index -> `catalog/lidar_sources_by_plot.csv`, `lidar_best_source.csv`,
   `lidar_sources_by_project.csv`, `dogami_projects_by_plot.csv`, `dropped_laz_only_plots.csv`
5. `05_probe_lidar_sources.py [tmpdir]`: samples points from each source type -> `catalog/lidar_source_probe.csv`

6. `06_export.py [--out dir]`: `targets.yaml` -> `datasets/PNW_CMS_eval/`
7. `07_check_cookies.py --cache $WORK/benchmarking/als_cache`: cookies vs field data (coverage per project, best disc radius,
   location offsets as a datum check) -> `catalog/cookie_check_{projects,radius,offset}.csv`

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
locations to LATITUDE and LONGITUDE, if needed"); `crs_status: assumed` in the registry. NAD83 or WGS84 would differ by ~1 m; a
NAD27 origin would shift points by ~100 m in this region. Evidence that the coordinates are good: the provider fitted
these plots against their lidar (R2 = 0.8 for biomass), and 1,607 of the 1,659 paired plots below fall on that same
lidar acquisition; NOAA cookies of 6 test plots gave canopy heights (HAG p99 in a 50 m disc) in line with field top
heights. Checked on all cookies (07, `catalog/cookie_check_offset.csv`): the correlation between lidar canopy height and field top
height is highest at the given coordinates (0.79) and falls when the plots are shifted 10 m (0.73-0.75) or 80 m (0.51-0.56) in
any direction, so an unnoticed NAD27 origin is ruled out. Accepted as is (user, 2026-12-21). `check_lonlat`: all 2,680 inside the
metadata bounding box, none swapped (`catalog/crs_check.csv`). Precision: most coordinates have 6-13 decimals (projected
then converted); 6 plots have < 4 decimals and are dropped.

## Filters (`catalog/filter_counts.csv`)

| step | plots | dropped | why |
|---|---|---|---|
| all plots | 2,680 | | |
| valid lat/lon inside the metadata bounding box | 2,680 | 0 | |
| >= 4 decimals on lat and lon | 2,674 | 6 | 2-3 decimals (110-1,100 m) cannot place a 7-18 m plot (BuncoRoush, CampDawson, Homestead, TepeeCreek, PREF_FIA, 1 FSVeg) |
| (kept) plots without tree records | 91 | 0 | zero-tree plots, FVS convention; comments say grassy field, meadow, clearcut, "no trees" |
| footprint of a 3DEP or NOAA EPT with a collection year | 2,127 | 547 | `match_3dep(sources=("AWS", "NOAA"))` |
| lidar gap <= 3 y | 1,659 | 468 | repo standard |
| no suspect tally (06) | 1,657 | 2 | ColvilleNF2017, see the flags below |
| not StJoe (06) | **1,578** | 79 | 0.56 lidar points/m2 and no return numbers (user, 2026-12-21) |
| of the 468: lidar within 3 y exists, but only as plain LAZ tiles | | 368 | not streamable: dropped (user, 2026-12-17); `catalog/dropped_laz_only_plots.csv` |

## Lidar pairing (02; `catalog/match_by_project.csv`, `catalog/year_gap_counts.csv`)

Sources (user decision 2026-12-17): **USGS 3DEP EPT** (`s3://usgs-lidar-public`, the repo default) and **NOAA Digital
Coast EPT** (`s3://noaa-nos-coastal-lidar-pds`, product names `NOAA_DC_<id>`), both streamed by `eagle_als.fetch`.
Counts in this section are for the 1,659 paired plots; the eval table has 218 3DEP plots (no StJoe) and 1,360 NOAA plots.
Nearest collection year over both; tie -> 3DEP. Column `lidar_source` = `usgs_3dep` / `noaa_dc`. Source notes
(access, noise classes, density, returns): `data_cleaning/LIDAR_SOURCES.md`.

| N (max gap, y) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| plots | 288 | 552 | 1,629 | 1,659 | 1,666 | 1,772 |
| train / test | 185 / 103 | 327 / 225 | 986 / 643 | 1,004 / 655 | 1,004 / 662 | 1,044 / 728 |
| (3DEP only, for reference) | 95 | 198 | 296 | 297 | 398 | 533 |

| source | plots (gap <= 3) | projects |
|---|---|---|
| USGS 3DEP | 297 | StJoe 79, MoscowMtn2003 84, SlateCreek 83, UpperLolo 26 (the provider's own 2003 / 2006 flights), CampDawson 9, BuncoRoush 7, FSVeg 6, CFLRA 3 |
| NOAA Digital Coast | 1,362 | CoosBay 886 (DOGAMI South Coast 2008), OchocoNF 141 (OLC 2013 / 2014), FSVeg 110 (OLC Four Rivers, Lane County; USFS Willamette), Damon 98 (USFS Malheur 2007), FremontWinemaNF 92 (USFS 2016), Colville 35 (OLC 2014, USFS Wedge 2016) |

- 1,607 of the 1,659 are on the provider's own flight (collection year within 1 y of `LIDAR_YEAR`).
- Signed gaps (lidar minus inventory): -3 (30), -2 (1,061), -1 (223), 0 (288), +1 (41), +2 (16). Many flights span two
  calendar years and the start year is recorded (CoosBay: South Coast flown 2008-05 to 2009-04, inventory 2010), so the
  -2 peak is partly bookkeeping. N = 3 stays the rule (larger N adds few plots: 1,772 at N = 5).
- In the eval table: gap 0 y 246 plots, 1 y 225, 2 y 1,077, 3 y 30.
- Split: standard `spatial_split`, 0.25 degree blocks; **test share 0.41** (938 / 640), below the 0.45 tolerance and accepted by the user
  (2026-12-21). CoosBay is 514 train / 372 test, and several projects fall almost entirely on one side, e.g. Damon 97 / 1,
  MoscowMtn2003 0 / 84 (`datasets/PNW_CMS_eval/split_projects.csv`).
- Plot radius in the eval table: 12.7 m (CoosBay 886), 11.3 m (310), 17.9 m (FSVeg, Fremont-Winema 208), 16.9 m (Ochoco 141),
  16.1 m (Colville 33).

### Dropped: lidar only as plain LAZ tiles (368 plots; `catalog/dropped_laz_only_plots.csv`, from 04)

These plots have public lidar within 3 years, but not in a streamable (EPT / COPC) format, so they are **not in the
benchmark task** (user decision 2026-12-17). Using them would need a LAZ tile download path (tile index, per-file CRS:
the USGS legacy tiles carry none) and the cleaning steps in LIDAR_SOURCES.md.

| project | plots | where the lidar is |
|---|---|---|
| PREF_2011, PREF_FIA2011 | 96, 56 | USGS legacy `ID_PRIEST_2011` (rockyweb LAZ) |
| DCEF_NFP | 73 | USGS legacy `ID_DECEPTION_2011` |
| ClearCreek | 53 | USGS legacy `ID_CLEARCREEK_2009` |
| CascadeEastZone | 40 | OpenTopography `ILC08_SFSalmon` (Idaho Lidar Consortium 2008) |
| USFSR6_OchocoNF | 35 | USGS legacy `OR_OLC_OCHOCO_2011` |
| USFSR6_FSVeg | 11 | USGS `WA_Western_North_2016` (on the AWS bucket but not yet in our 3DEP registry; returns after the registry refresh) |
| CoosBay | 4 | USGS legacy `OR_SOUTHCOAST_2008` / `OR_OLC_ROGUE_2012` |

Another 279 plots have no public lidar within 3 years that we found (Colville 148 likely on the WA DNR portal; FSVeg 244
minus the above, with Umatilla 2014 and Upper Rogue 2015 on DOGAMI only and Tulalip 2013 likely WA DNR; MoscowMtn2009,
TepeeCreek, Fernan, Stanley, Homestead, CFLRA, BuncoRoush 2016 flights: none found). Search details: "Lidar beyond the
AWS 3DEP index" below.

## Lidar beyond the AWS 3DEP index (04, 2026-12-17)

**2,027 of 2,674 plots (76%) have public lidar within 3 years, 1,963 of them on the flight the provider paired with
the plot.** 1,659 are streamable (3DEP or NOAA EPT; paired in 02), 368 only as plain LAZ (dropped, above).

| source (first with gap <= 3 y wins) | plots | format |
|---|---|---|
| USGS 3DEP AWS EPT | 297 | EPT |
| NOAA Digital Coast | 1,362 | EPT + COPC |
| USGS LPC not on AWS (legacy work units) | 328 | plain LAZ tiles, `.vpc` tile index |
| OpenTopography (Idaho Lidar Consortium) | 40 | plain LAZ tiles |
| none found | 647 | |

Per project: `catalog/lidar_sources_by_project.csv`. Caveats from sampled points (`catalog/lidar_source_probe.csv`): the
older flights sampled (NOAA South Coast 2008, West Ochoco 2013, Malheur 2007) have **no noise class** (classes 1/2
only), so noise is not removed from their cookies, and at most 4 returns (Fremont-Winema 2016 has classes 7 and 18); **`USGS_LPC_ID_SaintJoe_2003` (the 79 StJoe plots) is
0.56 pts/m2 with `NumberOfReturns` = 0 on every point**.

## Data quality flags

| flag | extent | handling |
|---|---|---|
| no trees < 12.7 cm DBH (removed by the provider) | all | every metric is "trees >= 12.7 cm"; no regeneration / small-stem target possible; stem density and QMD are not comparable with NEON (>= 10 cm) or OFO (>= 25.4 cm) without re-thresholding |
| heights subsampled | 43% of tree records have no height; FSVeg and MoscowMtn2003 mostly | **not imputed** (user 2026-12-21: measured targets, not modeled ones). Height targets are NaN unless >= 90% of the live trees (by trees/ha) were measured, as in `ofo_trees` |
| provider-predicted heights | FremontWinemaNF (92 plots in the set): 14-39% of heights per species lie exactly on a smooth height-DBH curve, 70% non-integer feet | not separable: no height targets for this project (measured-only rule) |
| height outliers | 110 records (HT = 500 ft PSME; 1-4 ft on 7 in trees; ...) | robust z > 5 per variant x species (MAD floored at 0.12) or > 100 m -> `ht_m` NaN, record kept |
| crown ratio column holds the height | BuncoRoush2017, Homestead2017 (CRRATIO == HT on 43%; values up to 157) | crown ratio of these projects -> NaN (928 records) |
| height to top-kill > total height | 145 records (mostly OchocoNF, 1-7 ft above) | flag `httopk_above_ht` only |
| tally records | 5 records with TREE_COUNT 46-246 where it is a count (ColvilleNF2017, CFLRA), e.g. 246 trees of 9 in DBH on a 1/5-acre plot | plot flag `suspect_tally` (4 plots; **2 in the set**, Colville): dropped at export |
| odd per-acre values | Damon: 22 records with TREE_COUNT 2.4-60.6 instead of 10 | used as given (trees per acre); plot size from the usual value |
| plot size for 4 FSVeg stands | TREE_COUNT = 24 only (1/24 acre?) | radius from the project's usual 1/4 acre; ambiguous |
| R6 plot sizes larger than the paper says | inferred 1,012 m2 (FSVeg, Fremont-Winema) and 899 m2 (Ochoco) vs "169 to 809 m2" in the paper | densities are right either way (TREE_COUNT is per acre); only the disc radius is uncertain (349 plots in the set) |
| repeat measurements | MoscowMtn2003 / MoscowMtn2009: ~80 plots re-measured 6 y later at < 2 m | split groups by location; only the 2003 visit survives N <= 3 |
| burned / dead stands | CascadeEastZone: median dead share of basal area 1.0 (post-fire) | dropped (LAZ-only) |
| no noise class in the lidar | sampled NOAA flights 2007-2013 (classes 1/2 only; CoosBay, Ochoco West, Damon) | cookies keep noise points; feature code should be robust (HAG bounds, quantiles) |
| low-density / no return numbers | StJoe (3DEP SaintJoe 2003, 0.56 pts/m2, NumberOfReturns = 0) | 79 plots, **dropped** (user 2026-12-21) |
| datum not stated | all | see Coordinates |
| FVS-only fields | DG, HTG, damage, TREEVALUE, AGE, PV codes, CONDID: 70-100% missing | not used |

## Targets (plot-level, trees >= 12.7 cm DBH)

All computed in `01_build_plots.py` (`plots_metric.parquet`); live = HISTORY 0-5, snag = 6-9 (dead at the inventory). n and median
over the 1,578 plots of the eval table. The 11 targets of `pnw_cms` (`targets.yaml`; user, 2026-12-18 / 21) are in the first table.

| target | group | definition | NEON / OFO | n | median |
|---|---|---|---|---|---|
| `live_ba_m2ha` | basal area | live basal area | both | 1,578 | 33.2 |
| `snag_ba_m2ha` | basal area | standing-dead basal area | both | 1,578 | 1.0 (mean 6.1) |
| `conifer_ba_fraction` | composition | softwood share of live basal area | OFO | 1,523 | 1.0 (mean 0.90) |
| `live_tree_density_per_ha` | size, density | live trees per ha | both | 1,578 | 297 |
| `qmd_cm` | size, density | quadratic mean DBH of live trees (>= 3 trees) | both | 1,457 | 36.7 |
| `large_tree_density_per_ha` | size, density | live trees >= 50 cm per ha | NEON | 1,578 | 29.7 |
| `ba_gini` | size, density | Gini of live tree basal area, expansion-weighted (>= 5 trees) | NEON | 1,382 | 0.43 |
| `top_height_m` | height | mean height of the tallest 100 live trees / ha | both | 1,223 | 30.5 |
| `max_height_m` | height | tallest live tree | NEON | 1,223 | 38.7 |
| `lorey_height_m` | height | basal-area-weighted mean height (>= 3 trees) | NEON | 1,167 | 30.7 |
| `height_sd_m` | height | SD of live tree heights (>= 5 trees) | NEON | 1,100 | 8.2 |

Heights are measured only, never imputed (rule under "Data quality flags").

| other column | use |
|---|---|
| `dominant_species` | label of `pnw_cms_species` (below) |
| `top_species`, `top_species_ba_fraction` | metadata: species with the most live basal area, and its share |
| `dead_ba_fraction` | computed, left out: redundant with snag basal area (user, 2026-12-18) |
| `very_large_tree_density_per_ha` (>= 75 cm), `conifer_ba_m2ha`, `hardwood_ba_m2ha`, `mean_crown_ratio_pct` | computed in 01, not targets |

Not available: small-stem / regeneration density (trees < 12.7 cm removed), downed wood, understory. Possible but not
computed: aboveground biomass (the paper's target; needs FVS-FFE or the Jenkins / NSVB equations per species; the
provider's plot AGB is not published), canopy base height (97% missing), stand age (98% missing).

### Expansion (what "trees per ha" means)

A fixed-area plot samples a known area, so each tallied tree stands for 1 / plot area trees per ha: on a 405 m2 plot
(0.0405 ha) one tree = 24.7 trees/ha. That factor is `tph`. Basal area per ha = sum(tph x stem basal area), density = sum(tph).
Means and spreads (QMD, Lorey height, height SD, Gini) weight each record by `tph`; if all trees have the same factor this
equals the plain mean, and it only matters where a record stands for several trees or small trees had a smaller plot. Here that is
CoosBay: in 219 plots the 12.7 cm trees were tallied on a 1/50 acre subplot (5.1 m radius) inside the 1/8 acre plot (12.7 m), so each
counts 6.26 times; ignoring it would lower their live basal area by 5% (median). At least 98% of the records of every project
have factor 1 / plot area. Not explained yet: 4 Damon plots with uneven factors. It is sampling arithmetic, not a growth model.

### Dominant species (`pnw_cms_species`, classification task on the same table)

Label `dominant_species` = the species with **>= 60% of the live basal area** (user, 2026-12-21); plots without one are left out of
the task. Threshold from the USFS Region 1 single-species dominance type (Vandendriesche 2013, *A Compendium of NFS Regional
Vegetation Classification Algorithms*, p. R1-1; Region 3 uses the same 60% on canopy cover). Of the 1,525 plots with live trees, 1,183
have a dominant species; four species (8 plots) occur in only one split and are dropped (class rule in
`data_cleaning/DATASET_INGESTION.md`), leaving 1,175 plots (706 train, 469 test). "All" = 16 species; ">= 20 in train and test" = 3
(Pseudotsuga menziesii, Pinus ponderosa, Abies grandis; 577 / 349 plots). Counts: `dominant_species_counts.csv`.

## Decisions (all made; user)

1. **Lidar** (2026-12-17): 3DEP and NOAA Digital Coast EPTs, gap <= 3 y; plots with lidar only as plain LAZ tiles dropped.
2. **Targets** (2026-12-18 / 21): the 11 above; heights measured only; no species count. Dominant species as a separate task.
3. **Radius** (2026-12-21): each plot's own (`radius_m`).
4. **Split** (2026-12-21): protocol split kept, test share 0.41.
5. **StJoe** (2026-12-21): dropped. **Datum**: accepted as unverified.
6. **Imagery years** (2026-12-18): evaluate AlphaEarth and NAIP anyway, and report the year gap.
   AlphaEarth starts in 2017 (`emb_year` = survey year clipped to 2017-2025; NAIP uses 2010-2021). Gap, AlphaEarth
   year minus survey year, over 1,657 plots (before StJoe was dropped): **median 7 y** (train and test alike), range 0-15 y:

   | gap (y) | 0 | 1 | 2 | 3 | 7 | 8 | 9 | 10 | 13 | 14 | 15 |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | plots | 35 | 139 | 165 | 62 | 886 (CoosBay) | 1 | 82 | 124 | 38 | 89 | 36 |

   `06_export.py` writes it per split (`imagery_year_gap.csv`). NAIP image year minus survey year
   (1,578 plots, 2026-12-21): median 1 y, range 0-9 (0 y 222, 1 y 1,062, 2-4 y 210, 7-9 y 84). Quote the gap next to the scores: harvest, fire and
   growth since the survey count against the imagery sets, while lidar is within 3 y.

Not explained, no effect on the setup: 4 Damon plots with uneven tree-count factors (above).
