# NEON structural data paired with 3DEP and NEON lidar: planning and decisions

_Copied from the shared planning doc on 2026-12-17, including review notes added there. Edit here going forward._

Prepared 2026-12-17 for the morning review. Files are in the project folder under `eagle/neon/`.

## Where things stand

- 38 of the 47 NEON terrestrial sites are covered by 3DEP in the AWS EPT collection (the repo’s `usgs_3dep_resources_AWS.geojson`), and 37 of those have a 3DEP flight within 3 years of at least one NEON AOP flight. The 9 without EPT coverage: SERC, NOGP, CLBJ, ONAQ, ABBY, WREF, TOOL, DEJU, HEAL. Some of these may have 3DEP that is not yet on EPT (the 2-year lag you noted in September).
- NEON AOP lidar exists for every terrestrial site, usually every 1 to 2 years since 2016 to 2017, always flown near peak greenness. So the NEON lidar column will almost always have a same-year or 1-year match, while 3DEP gaps are often 2 to 7 years and many 3DEP flights are leaf-off.
- The 3DEP side works from here: I read 50 m discs at SJER (two products) and HARV straight from EPT with a small laspy reader (no PDAL needed).
- The NEON side could not run here: this cloud session’s network blocks data.neonscience.org (and the USGS TNM API), so I wrote the NEON download and ingest scripts as drafts to run on Delta. I read NEON product metadata and the user guide through a web reader instead.
- Storage is fine: the project folder is large, and the NEON tables are small. NEON point-cloud tiles are the only large item (1 km tiles), so the plan fetches only tiles that contain plots.

## NEON structural products

| Product | ID | What it gives | Coverage and access | Use here |
| --- | --- | --- | --- | --- |
| Vegetation structure | DP1.10098.001 | Per tree: DBH, height, crown diameters (max and 90°), canopy position, live/dead status, growth form, species; mapped stem positions (pointID + distance + azimuth); shrub groups (area, height); non-woody perennials (palms, cacti, yucca, ferns), merged in from DP1.10045 in 2022 | All terrestrial sites, 2014 onward; tables via `neonutilities.load_by_product` (small: well under 1 GB for all sites) | Main source of targets |
| Coarse downed wood log survey | DP1.10014.001 | Log tally along transects (diameter, decay class) | Most forested sites | Downed woody debris target (already a sheet row) |
| CWD bulk density | DP1.10010.001 | Density by decay class, to turn volume into mass | Same | Pairs with DP1.10014 for fuel load |
| Plant presence and percent cover | DP1.10058.001 | Percent cover by species in 1 m² and 10/100 m² subplots | All terrestrial sites, every year | Understory and shrub cover by growth form |
| Herbaceous clip harvest | DP1.10023.001 | Herbaceous biomass from clip strips | Grassland and open sites | Herbaceous biomass (weak lidar signal) |
| Digital hemispherical photos | DP1.10017.001 | Raw fisheye photos for LAI; NEON gives images, not an LAI table | Most sites | LAI target only if we process the photos ourselves |
| Discrete return point cloud | DP1.30003.001 | Classified, RGB-colorized LAZ in 1 km UTM tiles | Every terrestrial site, most years since 2016 to 2017 | Second paired lidar column |
| Canopy height model | DP3.30015.001 | 1 m CHM raster | Same flights | QC and baseline, not a target (it is lidar-derived) |
| Elevation (DTM/DSM), slope/aspect | DP3.30024.001, DP3.30025.001 | 1 m rasters | Same flights | Height normalization check |
| NEON-SD structural diversity | (paper product) | 30 m lidar metrics | 45 sites, 2013 to 2022 | Baseline only; no ground truth (as in the sheet) |

Key facts from the vegetation structure user guide (rev E.1):

- Distributed plots are 20 × 20 m (four 10 × 10 m subplots), up to 20 per site, sampled every 5 years.
- Tower plots are 40 × 40 m at forested sites with only two random 20 × 20 m subplots measured, and 20 × 20 m at short-stature sites; all tower plots every 5 years, plus an annual subset of 5 at most sites (none at MOAB, JORN, SRER, ONAQ).
- Trees with DBH ≥ 10 cm are measured over the whole sampled area and are mapped. Smaller stems are measured in nested subplots (1 to 100 m²) and are not mapped; per-hectare values need the `totalSampledArea*` and `nestedSubplotArea*` fields.
- Mapped stem positions carry about 0.8 m horizontal uncertainty (the guide suggests adding 0.6 m for the rangefinder).
- Data quality flags to handle: `legacyData` (pre-2017 paper records), `multiPlotDuplicate`, `measurementError`, duplicate individualIDs (keep the latest).

## Lidar coverage at NEON sites

Per site: 3DEP collection years on EPT within ±2 km of the tower, NEON AOP flight years, and the smallest gap between any AOP year and any 3DEP year. Tower coordinates stand in for plot locations until the plot table is downloaded. Full per-product table (QL, leaf-on, share of the 4 × 4 km area covered): `catalog/neon_site_3dep_products.csv`.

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

Leaf-on status: of the 3DEP products touching these sites, 5 are tagged leaf-on, 15 leaf-off and the rest unknown in the repo’s table.

## Probe results

3DEP discs of 50 m radius at the site coordinates, read from EPT with a PDAL-free laspy reader (since removed; cookies now come from `eagle_als.cache`):

| Site | 3DEP product | Year | Points per m² | p95 height above ground |
| --- | --- | --- | --- | --- |
| SJER | CA\_SierraNevada\_11\_B22 | 2022 | 16.9 | 22.7 m |
| SJER | CA\_FEMAR9Fresno\_2\_2019 | 2019 | 12.5 | 22.3 m |
| HARV | USGS\_LPC\_MA\_NE\_CMGP\_Sandy\_Z18\_2013 | 2013 | 4.9 | 23.7 m |

The site coordinates are the flux tower, so these discs include the tower itself (max heights near 39 m at SJER). They only show that fetching works; real probes need plot coordinates. HARV 2013 has only ground and unclassified points, no noise class.

Decision points for the morning

1. **Survey unit.** The repo convention is one point plus one disc radius per task. Options:
   - (a) One row per plot and event, disc of 11.3 m (same area as a 20 × 20 m plot). Simple, but the disc and the square differ at the corners.
   - (b) For 40 × 40 m tower plots, use each measured 20 × 20 m subplot as its own row, since only 2 of 4 subplots are measured.
   - (c) A separate tree-level task from the mapped trees (height, crown diameter, live/dead), like the raw data kept for finer tasks.
   - My suggestion is (a) plus (b), and keep the cleaned tree table in the raw folder for (c) later.
   - agreed: a and b to start; keep the raw data for optional further tasks; make a note to support square as well as circular tiles in the future.
2. **Which stems count.** Use only DBH ≥ 10 cm trees for basal area, density, QMD and height targets (whole-plot sampling, mapped). Small stems and shrubs (nested subplots, unmapped) go into separate understory targets, or are left out.
   1. separate small-stem density target 
3. **Targets.** Draft list, mirroring `ofo_trees`: live basal area, snag basal area, live tree density, QMD, top height (tallest 100 per ha), max height, plus understory stem density (< 10 cm, scaled) and shrub cover from shrub groups. Optional: conifer vs hardwood basal area (needs a taxon lookup).
    - let's review a full list of plot-level structural metrics we could derive from the data, possibly some that aren't in ofo_trees. For instance, canopy cover and gaps size, something about the vertical height profile, large ground objects like boulders/coarse woody debris/ground rugosity?
4. **Dead and missing stems.** Live = status starting with “Live”. Snags = “Standing dead” and “Dead, broken bole”. Drop “No longer qualifies”, “Removed”, “Lost”, “Downed”. Decide whether to drop `legacyData` (pre-2017) records entirely.
   1. good. I’m curious about a specific downed coarse woody debris as well - it may be in a separate NEON product
   2. Need documentation of what legacyData means and how it differs from post-2017. 
5. **Repeat visits.** One row per plot and event, or one row per plot using the event nearest each lidar flight. Repeat visits must stay on one side of the split (group by plotID).
    6. I think one row per plot with closest match, but we can leave a note to possibly revisit this decision and keep the raw survey data for repeated visists. 
6. **Split.** `spatial_split` uses 0.25° blocks, so whole NEON sites go to train or test (about 19 sites each). That is a strong geographic hold-out with few units. Alternative: within-site plot-level split, which is easier but leakier. Worth deciding with the benchmark’s purpose in mind.
    - we should simply explicitly use NEON site as the split level. We should also define an alternative task where the split is on plots within sites and trian/eval each site separately, for a different lens (within-site inference rather than cross-site inference)
7. **Temporal tolerance.** 3DEP at the repo standard of ±3 years, and NEON AOP at ±1 year (nearly always available). Disturbances inside the window matter here (for example fire and hurricane sites), so we may want to drop plot events with a known disturbance between survey and flight.
    - true but we don't do it for other survey types; future improvements item
8. **Which NEON lidar year.** Nearest flight to the survey, ties to the later flight. NEON’s sensor and point density changed over the years, so record points per m² per flight and consider limiting to one density regime.
    - record points per m2; allow different density regimes
9. **Leaf-on versus leaf-off.** NEON AOP is always leaf-on; many 3DEP products are leaf-off or unknown. Keep a `leaf_on` column and report results by it.
    - correct; when comparing NEON and 3DEP results, remember this difference
10. **Height normalization and filtering.** Compute height above ground from each cloud’s own ground class; drop classes 7 and 18 and withheld points (pre-2020 NEON lacks the withheld bit, as you noted); drop NEON RGB so both sources carry the same attributes.
    - NEON RGB is an interesting direction for future work; simply record in the lidar table whether its available, so that we can revisit it in the future. 
11. **CRS.** NEON plot centroids come as WGS84 lat/lon with UTM easting/northing and a `coordinateUncertainty` field, so the source CRS can be marked verified. NEON lidar tiles are in UTM; 3DEP EPT is in Web Mercator, which the existing cookie code already handles.
  - correct. 
12. **Sites without 3DEP on EPT.** Keep them with only the NEON lidar column, or drop them from this task. Rechecking them against the full USGS collection is possible but slow.
- keep them for NEON AOP eval; when performing 3DEP eval they should be dropped; leave a note to re-check availability before dataset publication
13. **Where to run the NEON side.** This cloud session cannot reach the NEON API. Either run the drafts on Delta (my suggestion), or allow data.neonscience.org for these sessions so I can run them here.
  - Delta. 

## Proposed sheet rows

These follow the `datasets` tab’s columns and add two new columns: **paired 3DEP source** and **paired NEON lidar source**. I haven’t written anything to the sheet.

| name | data | spatial coverage | survey area | N | taxa | category | notes | task | eval | train | data obtained | paired with lidar | paired 3DEP source | paired NEON lidar source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NEON Vegetation structure (update existing row) | DP1.10098.001 via neonutilities | US, 47 terrestrial sites | 20 × 20 m plot (11.3 m disc); 20 × 20 m subplots of tower plots | about 1,500 to 2,000 plots, several thousand plot events (estimate, to confirm after download) | woody plants | structure | trees ≥ 10 cm DBH mapped over whole plot; smaller stems in nested subplots; tower plots partly sampled | regression: live and snag basal area, tree density, QMD, top and max height, understory stem density, shrub cover | TRUE | FALSE | FALSE | FALSE | AWS EPT, nearest year, ±3 yr (38 of 47 sites covered) | DP1.30003.001, nearest flight, ±1 yr |
| NEON Vegetation structure, mapped trees | DP1.10098.001 | US, 47 terrestrial sites | single tree | tens of thousands of mapped trees (estimate) | trees | structure | stem positions ±0.8 m; for a later tree-level task | tree height, crown diameter, live vs dead | FALSE | FALSE | FALSE | FALSE | AWS EPT, ±3 yr | DP1.30003.001, ±1 yr |
| NEON Coarse downed woody debris (update existing row) | DP1.10014.001 + DP1.10010.001 | US, forested sites | transects within plots | to check |  | structure; fuel loading | volume from line-intersect tally; mass with bulk density | downed wood volume or mass per ha | FALSE | FALSE | FALSE | FALSE | AWS EPT, ±3 yr | DP1.30003.001, ±1 yr |
| NEON Plant presence and percent cover | DP1.10058.001 | US, 47 terrestrial sites | 1, 10 and 100 m² nested in 20 × 20 m plots | to check | plants | structure; veg community | annual; cover by species, can be summed by growth form | shrub and herbaceous cover; growth-form cover | FALSE | FALSE | FALSE | FALSE | AWS EPT, ±3 yr | DP1.30003.001, ±1 yr |
| NEON Hemispherical photos (LAI) | DP1.10017.001 | US, most terrestrial sites | plot | to check |  | structure | raw fisheye images; LAI must be computed by us | leaf area index | FALSE | FALSE | FALSE | FALSE | AWS EPT, ±3 yr | DP1.30003.001, ±1 yr |

## Files

In the project folder `eagle/neon/`:

- `data_cleaning_neon_vst/`: draft ingestion laid out like the repo’s `data_cleaning/<name>/` (copy it in as `data_cleaning/neon_vst/` when ready). `neon_3dep_match.py` and a PDAL-free EPT reader (removed 2026-12-17) ran here; `01_download.py`, `02_plot_metrics.py` and `03_match_lidar.py` are untested drafts for Delta.
- `data_cleaning_neon_vst/catalog/`: site-level 3DEP match tables and the NEON AOP flight list.
- `probe/3dep/`: the three probe discs as LAZ.
- `raw/3dep_index/resources.geojson`: current EPT boundaries from the hobuinc/usgs-lidar repo (2,287 products versus 2,278 in the repo copy), if you want to refresh coverage.

Nothing was pushed to the EAGLE repo.

## Findings from the first full run (2026-12-17, Delta)

- 42 of 47 terrestrial sites have VST data; 5,662 usable plot events (after dropping dendrometer-only events and 4
  duplicate plot-event records); 4,530 inside 3DEP EPT coverage, 3,121 within +-3 years; NEON AOP within +-1 year for
  5,137. 3DEP cookies (job 25430511, 2.6 min): 1,524 sites, 1,397 ok, 126 empty (8%; higher than other tasks, 1.5-3%:
  plots near collection edges; check with `10_cookie_qc.py`).
- **legacyData** (user guide rev G, Table 4 and p. 25, in `datasets/raw/neon_vst/docs/`): "Data recorded using a
  paper-based workflow that did not implement the full suite of front-end quality control features associated with
  the mobile data entry application workflow." Known issues: missing diameters for small growth forms, measurements
  inconsistent with shrub shape, out-of-range values (wrong units etc.), missing growthForm, missing mapping data,
  missing canopyPosition. NEON sets it by eventID year for every 2014-2017 record (validation_10098), so it marks the
  paper era, not individually bad records. Dropping it removes all pre-2018 events. Kept by default (`--drop-legacy`
  to drop); the range checks below catch the out-of-range part. Still the user's call.
- **Zero vs NaN** (user, 2026-12-17: 0 is correct). NEON records absence explicitly in `vst_perplotperyear`, not by an
  empty list: "records with targetTaxaPresent = No are the mechanism by which NEON documents plots with zero
  qualifying vegetation" (quick start guide v2, p. 3); `treesPresent` etc. tell absent from not sampled (user guide rev G,
  6.1). Rule: no stem >= 10 cm -> 0 basal area / density when targetTaxaPresent = N, treesPresent is filled in, or the
  event has any stem record (1,461 events); QMD and heights NaN. 344 stay NaN (all presence fields blank and no stem
  record; 338 from 2014-2015). Caveat: issue 117604 (2026-11-12) says the presence and totalSampledArea fields of the
  2026 release are widely wrong (blank, wrong, miscalculated); NEON rechecked them against the paper datasheets, fixed
  in RELEASE-2027 and in the current provisional data. Consider re-downloading with `include_provisional=True` (or after
  RELEASE-2027) before the table is final; most of the 344 should resolve then.
- **legacyData: kept** (user, 2026-12-17).
- **Height outliers** (user: outlier rejection): per site, robust z (median/MAD) of the residual of log(height) ~
  log(DBH) of live trees; |z| > 5 -> height NaN, DBH kept; broken boles exempt on the low side. 278 of 126k stems
  (e.g. SJER 29.8 cm DBH at 57.2 m, z = 6.3; heights of 0.1-0.7 m on 13-38 cm stems). SJER max height now 24.1 m;
  tallest plot WREF 66 m (plausible Douglas-fir).
- **Repeated stems**: the unique key is eventID x individualID x tempStemID (readme). The 2,173 "duplicates" seen
  earlier were boles of multi-stem individuals (distinct tempStemIDs), i.e. real stems. Among trees >= 10 cm, 140 groups
  repeat the full key (83% legacy, mostly entered on two dates): 130 near-identical (DBH within 5%, height within 1 m)
  -> one stem kept (latest); 10 differ (e.g. 14 vs 52 cm DBH) -> kept as distinct stems under one tag.
- Fix that followed: density and heights now count individuals (height = max over boles), basal area and QMD count stems.
- **Targets added** (user, 2026-12-17; AGB deferred): `lorey_height_m` (basal-area-weighted mean height, >= 3 trees),
  `height_sd_m` (SD of tree heights, >= 5 trees), `ba_gini` (Gini of tree basal area, >= 5 trees),
  `large_tree_density_per_ha` (live trees >= 50 cm, diameter = sqrt(sum of squared bole DBH)), `dead_ba_fraction` (removed from the targets 2026-12-18, user: redundant with snag basal area)
  (snag / (live + snag) basal area), and `small_stem_density_per_ha`: live 'small tree' (DBH < 10 cm) + 'sapling'
  (DBH < 1 cm, ddh > 1 cm) individuals (protocol rev N, p. 41) per ha of `totalSampledAreaShrubSapling` (nested
  subplots shared with shrubs; shrubs left out). Small-stem zeros follow the tree rule with `shrubsPresent`. Desert
  sites (JORN, MOAB, ONAQ, SRER) are 0 (shrubs only). Heavy right tail (up to ~80,000/ha where 8 m2 nested areas hold
  dense regeneration): probe it on a log scale. Crown-based targets (canopy cover from crowns, mean crown diameter)
  not added: crown diameters are filled for ~90% of trees only from 2020 (and 2014), i.e. ~750 lidar-matched events.

## Eval table v1 (2026-12-17, Delta)

- **Provisional download**: adds 702 events from 2024-2026 (6,858 plot events in all); the presence and sampled-area
  fields of the released 2014-2024 records are unchanged (compared field by field), so the issue 117604 fixes are
  not in provisional data for old records: they come with RELEASE-2027.
- **Survey units (decision 1, a + b)**: every row is a 20 x 20 m unit. 40 x 40 m tower plots give one unit per measured
  400 m2 subplot (21 = SW, 23 = SE, 39 = NW, 41 = NE; checked with mapped stems from the plot-centre point 41), centred
  at the centroid +-10 m. The layout is decided per event (some 40 x 40 m plots were sampled as a central 20 x 20 m plot
  in some years). 214 legacy events with stems in more subplots than `totalSampledAreaTrees` allows are dropped.
  8,579 unit events, 2,274 units.
- **One event per unit (user, 2026-12-17)**: the event closest to a 3DEP collection (|gap| <= 3 y, ties -> later
  survey): 1,692 units; its AOP flight is the one nearest the same survey. Units without 3DEP: a random 2017+ event
  with a same-year AOP flight (356 units, `lidar_set = aop_only`, for the later NEON-lidar evaluation); 226 have
  neither. AOP point clouds are not fetched yet.
- **Eval table** `datasets/NEON_vst_eval/`: 1,580 units with a target (112 of the 1,692 have no recorded absence and no
  trees), 1,169 plots, 32 sites. Split by NEON site (decision 6): 8 test sites (BONA DELA JORN KONZ NIWO SCBI STEI UKFS),
  417 test units (26%). Within-site split task still to define.
- Registered as table / task `neon_vst` (radius 11.3 m); the exclusion list (all 2,286 unit centres and plot
  centroids) also enters the pre-training eval-site exclusion.
