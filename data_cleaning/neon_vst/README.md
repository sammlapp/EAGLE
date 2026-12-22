# NEON vegetation structure (`neon_vst`)

Ingestion of NEON DP1.10098.001 (vegetation structure) paired with 3DEP (AWS EPT) and NEON AOP lidar (DP1.30003.001).
This file holds the run order, the completed steps and the decisions taken (with the user's answers). Open decisions and
next steps are in `benchmarking_working_doc.md` (next step 00). (`PLANNING.md`, the first-pass planning notes of
2026-12-17, was merged into this file and removed on 2026-12-21.)

Raw data: `datasets/raw/neon_vst` -> `$WORK/datasets_raw/neon_vst` (data partition, `/work/hdd/bjud/sammlapp`), not in git.

## Run order (Delta, repo root, `PYTHONPATH=src`, default pixi env)

1. `pixi run python data_cleaning/neon_vst/01_download.py --provisional`: all 47 terrestrial sites, one site per request (an
   all-site request hits NEON's rate limit, HTTP 429), with backoff; resumable (`by_site/<site>/_done`). Needs a NEON API
   token in `$NEON_API_KEY` (or `--token`), required by NEON since June 2026. ~1 min per site. `--provisional` adds
   NEON's provisional data and uses `by_site_provisional/`. On 2026-12-17 this added only the new 2024-2026 events (702);
   the 2014-2024 released records were identical, so the issue 117604 fixes arrive with RELEASE-2027 (rerun 01-04 then).
   The release-only download of 2026-12-17 is in `release_only_20261217/`.
2. `02_plot_metrics.py [--drop-legacy]` -> `derived/unit_event_metrics.parquet` (one row per 20 x 20 m unit x event:
   20 x 20 m plots, and each measured subplot of 40 x 40 m tower plots), `catalog/filter_counts.csv`.
3. `03_match_lidar.py` -> `derived/unit_event_paired.parquet` (3DEP + nearest AOP flight per unit event),
   `derived/units_selected.parquet` (one event per unit: `lidar_set` "3dep" = closest to 3DEP, |gap| <= 3 y; "aop_only"
   = random 2017+ event with a same-year AOP flight), `derived/als_sites.parquet` (3DEP cookie sites of the "3dep" rows).
   With `derived/disc_check.parquet` present (step 5b), units whose 3DEP disc is empty fall back to another product /
   event (below, "3DEP fallback"). `match_3dep` and the other tasks are unchanged.
4. `04_export.py` -> `datasets/NEON_vst_eval/` (eval table of the "3dep" rows, `targets.csv` from `targets.yaml`, site
   split, exclusion list, figures). Registry table / task `neon_vst` (square footprint, side 20 m; `rotation_deg` = angle to the cookie's UTM grid).
5. 3DEP cookies into the shared eval cache (100 m discs around each unit centre):
   `cp $WORK/datasets_raw/neon_vst/derived/als_sites.parquet $WORK/benchmarking/als_cache/sites_neon_vst.parquet`
   `sbatch scripts/baseline_eval/lidar_cache_delta.sbatch --sites $WORK/benchmarking/als_cache/sites_neon_vst.parquet`
   (the later `--sites` overrides the global table; cached sites are skipped). Also rebuild the global table:
   `03_lidar_sites.py --out $WORK/benchmarking/als_cache/sites.parquet`.
   5b. `03b_disc_check.py`: points of each selected cookie inside the plot (s20) -> `derived/disc_check.parquet`. Then
   rerun 03 and 04, and step 5 for the new cookie sites; repeat 03b until 03 reports no new fallback.
6. Features: `lidr_metrics_delta.sbatch --only s20`, `embed_forpt_delta.sbatch --only s20`,
   `naip_clay_delta.sbatch --tasks neon_vst`, `01_extract_aef_ee.py --project eagle-lidar --tasks neon_vst`
   (envs/eagle-bench). Then light probes `--tasks neon_vst`.

7. NEON AOP lidar (DP1.30003.001): `sbatch data_cleaning/neon_vst/fetch_aop_delta.sbatch` (`05_fetch_aop.py`; resumable, `--retry-failed`
   refetches units without an ok cookie,
   `--dry-run` lists tiles and GB). 100 m discs for every selected unit (both lidar sets) at its AOP flight month, in
   the 3DEP cookie format, into `$WORK/benchmarking/aop_cache`; tiles are streamed and deleted. The tile UTM zone is
   taken from the tiles (BLAN: plots 18N, tiles 17N); a flight that misses the plots (SOAP 2023) falls back to the
   nearest flight that covers them (manifest `flight_month`). Meta / manifest carry first-return density and has_rgb.

## Other files

- `neon_3dep_match.py`: site-level 3DEP coverage (tower +-2 km grid) and AOP years -> `catalog/neon_site_3dep_*.csv`
- `catalog/aop_DP3.30015_chm_availability.json`: NEON AOP flight months per site (used by 03)

## Data notes (2026 release)

- In `vst_perplotperyear`, "OK" lives in `samplingImpractical`; `dataCollected` is `allGrowthForms`, `dendrometerOnly`
  (band re-measurement only, no inventory: dropped) or blank (2014-2017 legacy events).
- `legacyData` = paper-based workflow without the mobile app's entry-time QC (user guide rev G, Table 4); NEON sets it on
  every 2014-2017 record, so `--drop-legacy` removes all pre-2018 events. NEON docs (user guide, protocol, QC ATBD,
  quick start) are in `datasets/raw/neon_vst/docs/`.
- Stem key: eventID x individualID x tempStemID. Cleaning rules (repeats, height outliers, zeros): 02 docstring and
  "Completed steps and decisions" below.
- A plotID has one fixed centroid across events, so 3DEP cookies are per plot (and product), not per event.

## Completed steps and decisions

Status 2026-12-21. "User" marks the user's decisions; the rest are findings.

| step | state |
|---|---|
| 01 download (`--provisional`) | done 2026-12-17: 42 of 47 terrestrial sites have VST data; 6,858 plot events (702 provisional, 2024-2026) |
| 02 plot metrics | done: 8,579 unit events, 2,274 units (214 legacy events dropped, below) |
| 03 lidar match | done: 1,692 units with 3DEP (`lidar_set` "3dep"), 356 AOP only, 226 with neither; 3DEP fallback 2026-12-21 (100 units moved) |
| 04 eval table | done: `datasets/NEON_vst_eval/`, 1,582 units (1,163 train / 419 test), 1,171 plots, 32 sites, 11 targets (1,580 before the fallback) |
| 05 3DEP cookies | done: job 25435787, 1,692 sites in the shared cache; 100 fallback cookies job 25548403 |
| 06 3DEP features | 2026-12-21 after the fallback: lidR and ForPT 1,578/1,582, NAIP 1,449/1,582 (jobs 25548408-10), AlphaEarth 1,582 (64 changed surveys re-extracted); 03b: no new empty disc. Before: lidR r11.3 1,492/1,492 (25435789), ForPT 1,478/1,492 (25435790), NAIP 1,447/1,580 (25435791; 133 in no NAIP cell), AlphaEarth 1,580/1,580 |
| light probes | done for all feature sets, SatCLIP and location (+loc); light l2 = 1; rerun for the 11 targets and the fallback (job 25548450, 2026-12-21): mean R2 lidR 0.50, ForPT 0.46, NAIP 0.34, AEF 0.31, location 0.13 |
| 07 AOP cookies | done 2026-12-18: 2,045 of 2,048 ok, 3 empty, 19 GB in `$WORK/benchmarking/aop_cache` (job 25436493 + retry) |
| AOP features, AOP probes | not started (working doc, next step 00) |

### Survey unit, events, split

- **Survey unit (user, decision 1 = a + b):** every row is a 20 x 20 m unit; features are computed on that square (since
  2026-12-21; before, a disc of 11.3 m radius, same area), sides along NEON's UTM grid. 40 x 40 m tower plots give one unit per measured 400 m2 subplot (21 = SW, 23 = SE, 39 = NW, 41 = NE; checked with
  mapped stems from the plot-centre point 41), centred at the centroid +-10 m. The layout is decided per event (some
  40 x 40 m plots were sampled as a central 20 x 20 m plot in some years). 214 legacy events with stems in more subplots
  than `totalSampledAreaTrees` allows are dropped. The cleaned tree table stays in the raw folder for later tasks.
- **One event per unit (user):** the event closest to a 3DEP collection (|gap| <= 3 y, ties -> later survey); its AOP flight
  is the one nearest that survey (ties -> later flight). Units without 3DEP get a random 2017+ event with a same-year AOP
  flight (`lidar_set = aop_only`, for the AOP evaluation). Raw repeat visits are kept (revisit possible).
- **Split (user, decision 6):** by NEON site, not the 0.25° blocks. 8 test sites (BONA DELA JORN KONZ NIWO SCBI STEI
  UKFS; fixed random site order, seed 0, until 25% of the rows), 417 test units. A second, within-site task is open.
- **3DEP fallback past empty discs (user, 2026-12-21):** 102 eval units had no lidar features (88 empty cookies, 14 with
  no point in the 11.3 m disc: plots at collection edges, footprints being coarser than the point clouds). 03 now takes,
  for a (unit, product) pair with < 20 points in the disc (`derived/disc_check.parquet`, 03b), the best other pair among
  the unit's events that have a target and every product within +-3 y (`eagle_als.match.footprint_candidates`; 3DEP
  first, NOAA Digital Coast only when no 3DEP product works; smaller gap, later survey, later flight). 100 eval units
  moved (64 to another survey event, so their targets changed; gaps 0/1/2/3 y = 26/32/35/7; 19 in test; 1 NOAA, LENO);
  `lidar_fallback` marks them. 4 stay without lidar (2 DELA, 1 HARV, 1 SCBI: no other product). The eval table grew from
  1,580 to 1,582 units (two units whose first event had no target). All other units are unchanged (checked field by
  field). Only this task uses the fallback; other tables keep `match_3dep`'s nearest-year product.
- **Sites without 3DEP on EPT (user):** kept for the AOP evaluation, dropped from the 3DEP evaluation.
- **Temporal tolerance (user):** 3DEP +-3 y (repo standard), AOP nearest flight. Disturbance between survey and flight is
  not screened (not done for other tasks either).
- **Exclusion list:** all 2,286 unit centres and plot centroids of the download (not only eval rows) enter the
  pre-training eval-site exclusion (`neon_vst_all_units.parquet`).

### Stems and cleaning

- **Which stems (user, decision 2):** basal area, density, QMD and height targets use trees with DBH >= 10 cm (measured
  over the whole unit, mapped). Small stems (nested subplots, unmapped) give a separate small-stem target.
- **Live / dead (user):** live = status starting with "Live"; snags = "Standing dead" and "Dead, broken bole"; "No longer
  qualifies", "Removed", "Lost", "Downed" dropped.
- **legacyData kept (user, 2026-12-17).** It marks the paper workflow without the mobile app's entry-time QC (user guide
  rev G, Table 4 and p. 25): known issues are missing diameters of small growth forms, shapes inconsistent with shrubs,
  out-of-range values, missing growthForm / mapping / canopyPosition. NEON sets it on every 2014-2017 record
  (validation_10098), so it marks the era, not bad records; `--drop-legacy` would remove all pre-2018 events. The range
  checks below catch the out-of-range part.
- **Zero vs NaN (user: 0 is correct).** NEON records absence explicitly: "records with targetTaxaPresent = No are the
  mechanism by which NEON documents plots with zero qualifying vegetation" (quick start guide v2, p. 3); `treesPresent`
  etc. tell absent from not sampled (user guide rev G, 6.1). Rule: no stem >= 10 cm -> basal area / density 0 when
  targetTaxaPresent = N, treesPresent is filled in, or the event has any stem record; QMD and heights NaN. 344 events stay
  NaN (all presence fields blank, no stem record; 338 from 2014-2015). NEON issue 117604 (2026-11-12): presence and
  `totalSampledArea*` fields of the 2026 release are widely wrong; fixed in RELEASE-2027. The provisional download did not
  change the 2014-2024 records (compared field by field), so the fixes come only with RELEASE-2027 (rerun 01-04 then).
- **Height outliers (user: outlier rejection):** per site, robust z (median / MAD) of the residual of log(height) ~
  log(DBH) of live trees; |z| > 5 -> height NaN, DBH kept; broken boles exempt on the low side. 278 of 126k stems (e.g.
  SJER 29.8 cm DBH at 57.2 m; heights of 0.1-0.7 m on 13-38 cm stems). Tallest plot WREF 66 m (plausible Douglas-fir).
- **Repeated stems:** unique key eventID x individualID x tempStemID. The 2,173 apparent duplicates were boles of
  multi-stem individuals (real stems). Among trees >= 10 cm, 140 groups repeat the full key (83% legacy): 130
  near-identical (DBH within 5%, height within 1 m) -> latest kept; 10 differ -> kept as distinct stems. Density and
  heights count individuals (height = max over boles); basal area and QMD count stems.

### Targets (`targets.yaml`, 11 in 4 groups)

- First list (user, 2026-12-17): the ofo_trees set (live and snag basal area, live tree density, QMD, top and max height)
  plus Lorey's height (>= 3 trees), height SD (>= 5 trees), basal-area Gini (>= 5 trees), large-tree density (live trees
  >= 50 cm; multi-bole trees by sqrt of summed squared bole DBH) and small-stem density. AGB deferred.
- `dead_ba_fraction` removed 2026-12-18 (user: redundant with snag basal area; still in `units_selected.parquet`).
- **Small-stem density on a log scale only (user, 2026-12-21):** `small_stem_density_log` = ln(1 + live small trees (DBH
  < 10 cm) + saplings (DBH < 1 cm, ddh > 1 cm) per ha of `totalSampledAreaShrubSapling`) (protocol rev N, p. 41; shrubs
  left out). The raw density (0 to ~80,000/ha where 8 m2 nested areas hold dense regeneration) was dropped as a target: the
  log target shows the signal. Zeros follow the tree rule with `shrubsPresent`; desert sites (JORN, MOAB, ONAQ, SRER)
  are 0 (shrubs only).
- Crown-based targets (canopy cover from crowns, mean crown diameter) not added: crown diameters are filled for ~90% of
  trees only in 2014 and from 2020 (~750 lidar-matched events).

### Lidar processing

- **3DEP:** cookies from the shared eval cache (`eagle_als.cache`), 100 m discs around each unit centre. First run (plot
  centroids, job 25430511): 1,524 sites, 126 empty (8%, plots near collection edges; higher than other tasks' 1.5-3%);
  handled by the fallback above.
  Leaf state is mixed: of the 3DEP products at these sites 5 are tagged leaf-on, 15 leaf-off, the rest unknown.
- **AOP (DP1.30003.001):** 100 m discs per selected unit (both lidar sets) at its flight month, in the 3DEP cookie
  format; 1 km tiles are streamed and deleted. Always flown near peak greenness (leaf-on): **compare AOP with 3DEP
  with this difference in mind (user).** Point density differs between flights (sensor changes): recorded (first-return
  density, median 5.8 pts/m2 in the 100 m disc, 5-95% 3.0-37.8) and all density regimes allowed (user). NEON RGB not used
  but `has_rgb` is recorded for later work (user). Fixes in the 2026-12-18 retry: tiles with different LAZ fields (7);
  BLAN plots recorded in UTM 18N while tiles are 17N (zone now taken per plot / from the tiles); ABBY 2019-07 and SOAP
  2023 flights miss some plots (nearest covering flight used, manifest `flight_month`). 3 empty (SOAP 2026-04 2, LAJA
  2018-05 1; accepted); two more SOAP 2026-04 cookies have no points inside the 11.3 m disc.
- **Height normalization:** height above ground from each cloud's own ground class; classes 7 and 18 and withheld points
  dropped (pre-2020 NEON lacks the withheld bit).
- **CRS:** NEON plot centroids come as WGS84 lat/lon plus UTM easting/northing and `coordinateUncertainty` (source CRS
  verified). Mapped stem positions carry ~0.8 m horizontal uncertainty (+0.6 m for the rangefinder, user guide).

## NEON structural data products

Candidates for this and later tasks (from the 2026-12-17 inventory). Only DP1.10098.001 and DP1.30003.001 are used so far.

| Product | ID | What it gives | Coverage and access | Use here |
| --- | --- | --- | --- | --- |
| Vegetation structure | DP1.10098.001 | Per tree: DBH, height, crown diameters (max and 90°), canopy position, live/dead status, growth form, species; mapped stem positions (pointID + distance + azimuth); shrub groups (area, height); non-woody perennials (palms, cacti, yucca, ferns), merged in from DP1.10045 in 2022 | All terrestrial sites, 2014 onward; small tables | Main source of targets (this task) |
| Coarse downed wood log survey | DP1.10014.001 | Log tally along transects (diameter, decay class) | Most forested sites | Downed woody debris target (user interested) |
| CWD bulk density | DP1.10010.001 | Density by decay class, to turn volume into mass | Same | Pairs with DP1.10014 for fuel load |
| Plant presence and percent cover | DP1.10058.001 | Percent cover by species in 1 m² and 10/100 m² subplots | All terrestrial sites, every year | Understory and shrub cover by growth form |
| Herbaceous clip harvest | DP1.10023.001 | Herbaceous biomass from clip strips | Grassland and open sites | Herbaceous biomass (weak lidar signal) |
| Digital hemispherical photos | DP1.10017.001 | Raw fisheye photos for LAI; NEON gives images, not an LAI table | Most sites | LAI target only if we process the photos ourselves |
| Discrete return point cloud | DP1.30003.001 | Classified, RGB-colorized LAZ in 1 km UTM tiles | Every terrestrial site, most years since 2016 to 2017 | Second paired lidar column (AOP cache) |
| Canopy height model | DP3.30015.001 | 1 m CHM raster | Same flights | QC and baseline, not a target (lidar-derived); its availability JSON gives the flight months used by 03 |
| Elevation (DTM/DSM), slope/aspect | DP3.30024.001, DP3.30025.001 | 1 m rasters | Same flights | Height normalization check |
| NEON-SD structural diversity | (paper product) | 30 m lidar metrics | 45 sites, 2013 to 2022 | Baseline only; no ground truth |

Vegetation structure sampling design (user guide rev E.1):

- Distributed plots are 20 × 20 m (four 10 × 10 m subplots), up to 20 per site, sampled every 5 years.
- Tower plots are 40 × 40 m at forested sites with only two random 20 × 20 m subplots measured, and 20 × 20 m at
  short-stature sites; all tower plots every 5 years, plus an annual subset of 5 at most sites (none at MOAB, JORN, SRER,
  ONAQ).
- Trees with DBH ≥ 10 cm are measured over the whole sampled area and are mapped. Smaller stems are measured in nested
  subplots (1 to 100 m²) and are not mapped; per-hectare values need the `totalSampledArea*` and `nestedSubplotArea*`
  fields.
- Quality flags: `legacyData`, `multiPlotDuplicate`, `measurementError`, duplicate individualIDs.

## Lidar coverage at NEON sites

Site-level screen of 2026-12-17 (`neon_3dep_match.py`, tower coordinates): 3DEP collection years on EPT within ±2 km of
the tower, NEON AOP flight years, and the smallest gap between an AOP year and a 3DEP year. 38 of 47 sites are covered
by 3DEP on EPT; 37 of those have a 3DEP flight within 3 years of an AOP flight. The 9 without EPT coverage (SERC, NOGP,
CLBJ, ONAQ, ABBY, WREF, TOOL, DEJU, HEAL) may have 3DEP not yet on EPT: re-check before publication. Per-product table
(QL, leaf-on, share of the 4 × 4 km area covered): `catalog/neon_site_3dep_products.csv`. The plot-level match is
`03_match_lidar.py`.

| Site | State | 3DEP years (EPT) | NEON AOP years | Min gap |
| --- | --- | --- | --- | --- |
| BART | NH | 2016 | 2014,2016,2017,2018,2019,2022,2024,2025,2026 | 0 |
| HARV | MA | 2013 | 2014,2016,2017,2018,2019,2022,2024,2025 | 1 |
| BLAN | VA | 2011,2012,2020 | 2016,2017,2019,2021,2022,2025,2026 | 1 |
| SCBI | VA | 2011,2012,2014,2020,2022 | 2016,2017,2019,2021,2022,2023,2025,2026 | 0 |
| SERC | MD | none | 2016,2017,2019,2021,2022,2025,2026 |  |
| DSNY | FL | 2018 | 2014,2016,2017,2018,2019,2021,2023,2025,2026 | 0 |
| JERC | GA | 2016,2017,2020 | 2014,2016,2017,2018,2019,2021,2023,2024,2026 | 0 |
| OSBS | FL | 2012,2018,2019 | 2014,2016,2017,2018,2019,2021,2023,2025,2026 | 0 |
| GUAN | PR | 2015,2016,2018 | 2018,2022 | 0 |
| LAJA | PR | 2015,2016,2018 | 2018,2022 | 0 |
| STEI | WI | 2015 | 2016,2017,2019,2020,2022,2024,2025 | 1 |
| TREE | WI | 2015 | 2016,2017,2019,2020,2022,2024,2025 | 1 |
| UNDE | MI | 2013,2018,2022 | 2016,2017,2019,2020,2022,2024,2025 | 0 |
| KONA | KS | 2006,2010,2015,2016,2018 | 2016,2017,2018,2019,2020,2022,2023,2024 | 0 |
| KONZ | KS | 2006,2010,2015,2016,2018 | 2016,2017,2018,2019,2020,2022,2023,2024 | 0 |
| UKFS | KS | 2006,2010,2015,2018 | 2016,2017,2018,2019,2020,2022,2023,2024 | 0 |
| GRSM | TN | 2011,2016 | 2015,2016,2017,2018,2021,2022,2026 | 0 |
| MLBS | VA | 2016 | 2015,2017,2018,2021,2022,2023,2026 | 1 |
| ORNL | TN | 2015 | 2015,2016,2018,2021 | 0 |
| DELA | AL | 2016,2020 | 2015,2016,2017,2018,2019,2021,2023,2024 | 0 |
| LENO | AL | 2018,2023 | 2015,2016,2017,2018,2019,2021,2023,2024,2026 | 0 |
| TALL | AL | 2016 | 2015,2016,2017,2018,2019,2021,2023,2024,2026 | 0 |
| DCFS | ND | 2020 | 2016,2017,2019,2020,2021,2023,2025,2026 | 0 |
| NOGP | ND | none | 2016,2017,2019,2020,2021,2023,2025,2026 |  |
| WOOD | ND | 2020 | 2016,2017,2019,2020,2021,2023,2025,2026 | 0 |
| CPER | CO | 2018 | 2013,2017,2020,2021,2024,2026 | 1 |
| RMNP | CO | 2013,2020,2021 | 2017,2018,2020,2022,2023,2024,2025,2026 | 0 |
| STER | CO | 2019 | 2013,2017,2021,2022,2024,2026 | 2 |
| CLBJ | TX | none | 2016,2017,2018,2019,2021,2022,2023,2024,2025 |  |
| OAES | OK | 2009 | 2016,2017,2018,2019,2021,2022,2023,2024,2025 | 7 |
| YELL | WY | 2020,2023 | 2018,2019,2020,2022,2023,2025 | 0 |
| MOAB | UT | 2020,2022 | 2017,2018,2019,2020,2021,2022,2023 | 0 |
| NIWO | CO | 2020 | 2017,2018,2019,2020,2023,2024,2026 | 0 |
| JORN | NM | 2018 | 2017,2018,2019,2021,2022,2025,2026 | 0 |
| SRER | AZ | 2020,2021 | 2017,2018,2019,2021,2022,2024,2025,2026 | 0 |
| ONAQ | UT | none | 2017,2019,2021,2022,2023,2026 |  |
| ABBY | WA | none | 2017,2018,2019,2021,2022,2023,2025 |  |
| WREF | WA | none | 2017,2018,2019,2021,2022,2023,2025 |  |
| SJER | CA | 2019,2022 | 2013,2017,2018,2019,2021,2023,2024,2026 | 0 |
| SOAP | CA | 2022 | 2013,2017,2018,2019,2021,2023,2024,2026 | 1 |
| TEAK | CA | 2022 | 2013,2017,2018,2019,2021,2023,2024,2026 | 1 |
| BARR | AK | 2018 | 2017,2018,2019,2025 | 0 |
| TOOL | AK | none | 2017,2018,2019,2022,2025 |  |
| BONA | AK | 2017 | 2017,2018,2019,2021,2023,2024,2025 | 0 |
| DEJU | AK | none | 2017,2018,2019,2021,2023,2024,2025 |  |
| HEAL | AK | none | 2017,2018,2019,2021,2023,2024,2025 |  |
| PUUM | HI | 2018,2023 | 2019,2020,2025 | 1 |
