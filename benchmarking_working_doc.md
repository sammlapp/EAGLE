# Baseline benchmarking: working doc

Claude: use this doc to keep notes and look for my feedback during this session.

Operational state (machines, environments, paths, commands to resume) is in `CLAUDE.md`; this doc holds decisions,
open questions, results and the dated log. Newest first in each log.

## Open questions for the user

- **Variable radius, other tasks**: NPS VMI not recommended (1,634 of 6,264 rows have plot dimensions, 2.8-40 m); **VegBench** and  
**LFRDB** have no plot size in the eval table. Added raw data to Delta's $WORK/datasets_raw but plot shapes and sizes are not clear in either. VegBench: seems to be the vegetation type assigned at a single point based on landscape polygons? confused by how the data was generated. LFRDB: did not find info on plot size yet. 
- **Tiling vs capping** for BBS (150 m) and SatBird (300 m) in a later run (proposal below); this run caps at 100 m.

## Next steps

- **Square footprints (`neon_vst` s20, `nlcd` s30; code committed 2026-12-21).** Jobs: lidR 25554751, ForPT 25554752, Clay NAIP  
25554834, then light probes 25554835 (neon_vst, nlcd, nlcd_level1, nlcd_forest) and full probes 25554836 (the three nlcd  
tasks). When done:  
a. Check row counts (as many rows in `s20` / `s30` as the disc had: 1,578 / 875 per lidar set), commit `results/`.  
b. **Remove the superseded disc data** (user, 2026-12-21: no stale circular data for square tasks). Only after a, and only  
   (site, footprint) pairs no task wants (`tasks.lidar_site_footprints`), because folders are shared:  
   `forpt/r11.3_z`, `lidr_stdmetrics/r11.3`: the 1,578 neon_vst rows of 1,883 (305 belong to pnw_cms / ofo_trees: keep);  
   `forpt/r15_z`, `lidr_stdmetrics/r15`: all 875 rows (nlcd only), so the whole folders;  
   Clay NAIP: the pooled tables are rewritten by 25554834; the partial sums (`$WORK/benchmarking/naip_clay/partial`)  
   still hold the disc sums of both tasks. Also copies of the features dir on other machines (Mac `~/EAGLE_features`).  
   Older leftovers of the same kind, not from this change: r50 (ForPT 9,951 rows, lidR 8,895), r30 (78 each).  
c. NEON AOP features (step below) use s20, not r11.3.  
d. Choose the footprint of `nps_vmi` (table in the decision below); re-tune the neon_vst light l2 only if targets change.

0. **NEON VST (`neon_vst`; status 2026-12-21)**: 3DEP-based features + light probes **done** (11 targets since 2026-12-21,  
light l2 = 1). 3DEP fallback adopted and **done** 2026-12-21 (decision above): features for the 100 moved units (jobs  
25548403-10, AEF directly; 03b found no new empty disc, min 770 points), light probes 25548450 committed. Lidar  
features now for 1,578 of 1,582 units. **AOP cookies complete** (2,045 of 2,048 ok, 19 GB in `$WORK/benchmarking/aop_cache`). Completed steps  
and decisions: `data_cleaning/neon_vst/README.md`. Remaining, in order:  
a. Let the lidR / ForPT scripts read the AOP cache + site ids (`derived/aop_sites.parquet`), compute r11.3 features  
(lidR, ForPT) for both lidar sets (1,692 "3dep" + 356 "aop_only" units).  
b. AOP light probes, compared with 3DEP on the same units (AOP leaf-on vs 3DEP's mixed leaf state, and denser AOP;  
first-return density median 5.8 pts/m2). Also decide whether the 356 "aop_only" units (sites without 3DEP, e.g.  
ABBY, WREF, SERC) form a larger AOP-only task. Yes, when using AOP we'll report completely separate results from the 3DEP results, and the task will include all sites with AOP tiles. 

   **Open decisions (user):**
   - *Within-site split task* (user asked for it, not defined): split plots within each site, train/eval per site (or  
   pooled with site-held-in folds), as a within-site inference lens next to the cross-site split. Needs a rule for  
   sites with few units (< ~20) and a choice of per-site vs pooled scoring.  
   Answer: The task has to be per-site to evaluate the real world use case: label a few of my plots with ground-truth, use lidar across my study area. We can limit the investigation to sites with >=20 plots, how many is that? The plots can be randomly rather than spatially split, as this fits with the idea of within-study-area interpolation/extrapolation. 
   - Later / future work (user notes): square tiles as well as discs (units are 20 x 20 m squares scored as 11.3 m discs);  
   a tree-level task from the mapped stems (height, crown diameter, live/dead; positions +-0.8 m); more plot targets  
   (canopy cover and gap size, vertical profile, downed woody debris from DP1.10014 + DP1.10010, cover by growth form  
   from DP1.10058, LAI from hemispherical photos); screening disturbance between survey and flight; NEON RGB  
   (`has_rgb` recorded); re-check 3DEP availability for the 9 sites without EPT coverage before publication (with  
   step 0000). Consider including repeated visits as separate surveys.
1. **BLM AIM rebuilt 2026-11-28** (9,911 rows: +678 from 2025; radius 22.9 m; 8 grouped targets). Light probes use the new  
table and r22.9 lidar features, but the 678 new rows have no features in any set (`n_no_embedding`). Still to do:  
cookies for the new sites (`03_lidar_sites.py` + `run_lidar_cache.sh`); AEF (`01_extract_aef_ee.py --tasks blm_aim`);  
Clay NAIP (`09_fetch_naip_clay.py`); ForPT and lidR at r22.9 (`--radii 22.9`); then probe `--tasks blm_aim` for every  
model. The full-probe numbers below are stale (old 12 targets, 9,233 rows, 50 m), except the committed `+loc` runs  
(AEF, NAIP: 8 targets).  
0b. **OFO rebuilt and PNW CMS registered 2026-12-21** (166 and 1,578 plots, own radii): features and light probes, see the log. Open:  
full probes of both (the full OFO results still use old tables).
2. lidR stdmetrics: **done** at r11.3 (neon_vst), r15, r22.9 (blm_aim), r30, r50, r100; light probes done. Open: full  
probes (none run for lidR), then gradient boosting.  
1b. **Gain beyond location, full probe**: AEF and NAIP done (1282832). ForPT and lidR cancelled by the user until the data  
are final (the committed `results/forpt+loc/` is partial: no blm_aim / ofo_trees); light gains exist for all sets (2b). Then AEF + lidar the same way  
(`--base`, not written yet).
3. **Light probes done 2026-11-29** in interactive job 24782747 (Results). Batch copies 24782601-03 also ran (21:32,  
same config, same numbers). lidR light with blm_aim r22.9: **done** (24782604/05, 2026-11-30 03:26; committed  
afe3162; other tasks' numbers unchanged). Light table complete.  
2a. **OFO light l2 tuning: done 2026-12-17.** The 2026-11-30 retune (job 24806293) result had stayed in a git stash;  
`light_l2.yaml` (now tracked) has ofo_trees 10 and neon_vst 1; ofo_trees light probes rerun for every set and  
spliced (`16_splice_task_results.py`). Results section updated.  
2b. **Light gain beyond location done 2026-11-30** (interactive GPU job 24805434; Results). Full-probe gains for  
forpt / lidR still open (1b); with final data, rerun the full `--with-location` probes for every model.
4. ~~Compact the lidR feature shards~~ **done 2026-11-30**: one `part_00000.parquet` per radius (log below); loading  
r100 now takes < 1 s. Probes have since run on them, so `$WORK/benchmarking/trash/lidr_stdmetrics_r*_shards_20261130` can be deleted  
(not deleted yet).  
3b. **Data audit follow-ups (2026-11-30, log below)**: SatBird USA summer **ingested** (eval table in  
`datasets/SATBIRD_USA_summer_eval/`, on HF), **registered** as `satbird_summer` / task `satbird_summer_occupancy`  
(benchmark only: no in-training `eval_tasks` entry, user 2026-11-30). **Features all done** (checked 2026-12-18):  
cookies 24805576, NAIP 24805578 (92,127/92,127 points), lidR 24805580 (59,827 cookies), ForPT 24805579 (59,825/59,827,  
finished 2026-12-02), AEF 2026-11-30. **Light probes done 2026-12-21** (job 25546717, all models, +location; Results).  
Full probes not run. BBS and butterflies  
notebook-to-script cleanups: BBS done 2026-12-22 (log); butterflies open. VegBench README written.
5. Later: lidar-nuisance-only baseline (point density, year, quality level: are labels confounded with acquisition?),  
AEF + lidar metrics concatenated (does lidar add anything beyond the satellite embedding?).
6. *AGB* (deferred 2026-12-17) on forest structure datasets (NEON VST, OFO, & PNW CMS): would needs species-level allometries (e.g. Jenkins / Chojnacky by taxon), DBH >= 10 cm trees; check what was used in the original studies if anything. NEON: check what was used when creating ABG data products; PNW CMS paper has biomass calculations from allometry -> lidar model -> regional model from satellite imagery.
7. Investigate performance of joint features, eg location + elevation + AEF/SatClip + Lidar embedding
8. Esther's suggestion: NAIP embed with an image-only model, eg Dinov3-sat, since CLAY may be a mix of training inputs?

### Dataset cleanup (list of 2026-12-22, against `data_cleaning/DATASET_INGESTION.md`)

Before rematching all datasets:

1. **3DEP registry**: the refreshed files are in the repo root, not in `datasets/USGS_3dep/`. The new AWS file (2,287 products, +10 / -1)
   has the uncorrected collection year for 784 of the 789 products in `leaf_on/collection_year_changes.csv` and lacks the `leaf_on`
   columns. Reapply the corrections (`src/streaming/3dep/leaf_on/`), also date the 10 new products, then replace the registered file.
2. **Raw files not on Delta**, needed to rerun the matching: `NLCD_AA2021/`, `snapshotUSA_2019-2023/`, `butterfly-data-paper-slim/`.
   (`nps_vmi/` is missing too, but its matching step reads `vmi_core_events.parquet`, which is in git.)

Per dataset (the first four rows need code, best done together with the rematch):

| dataset | to do |
|---|---|
| butterflies | replace the notebook by scripts; one row per site with `occ__` columns and a stable site id (now numbered in arbitrary order); one lidar product per site (17 more cookies than sites now); filters with counts, both READMEs, figures; source, version, date and CRS; rename to `butterflies_eval` |
| nps_vmi | `07_filter_split.py`: run from the repo root, use `match_3dep`, columns `lat` / `lon`, integer years, drop the 156 rows without macrogroup / group; write filter, year-gap, CRS and class-per-split counts; figures; download dates (the log has none); choose the footprint |
| lfrdb, snapshot_usa, vegbench | switch from `get_nearest_year_product` to `match_3dep`; `crs_check.csv`; year-gap table N = 0..5 for lfrdb, and in the standard form for snapshot_usa |
| nlcd | `catalog/` (filter, year-gap and class-per-split counts), figures; the streaming-status file has 1,006 rows and predates the current 937-row table; unused `summary.ipynb` |
| snapshot_usa | `year_diff_AWS` in the location tables (only `_mean` and `_max` now) |
| neon_vst | `crs_check.csv`; year-gap counts per split; integer `collection_year_AWS` / `year_diff_AWS`; `lidar_source` column (one unit is NOAA) |
| pnw_cms | figures into `datasets/PNW_CMS_eval/figures/` |
| satbird | source CRS not stated by the provider (registry `assumed`); one winter cookie is shared by a val and a test hotspot (harmless while val is unused) |
| USGS_3dep READMEs | name notebooks that no longer exist and old row counts |
| not registered | `data_cleaning/nestwatch`, `vegbank`: finish or remove |

For the user: download dates of NLCD, SnapShot USA and VegBench; where the VegBench copy came from and its licence (CC BY 4.0 in
`croissant.json`, "TODO" in the data card); source of the butterfly data.

### For version 1.0 benchmark dataset and results:

**[Done Dec 22 2026]** Refresh the 3DEP registry (noted 2026-12-17): `usgs_3dep_resources_AWS.geojson` lags the bucket by 25 products (e.g. `ID_NCentral_1/4/5/6_D22`, `USGS_LPC_WA_Western_North_2016_LAS_2018`, `CA_NorthernCA_*_B22`, `IL_19County_*_D24`). Rerun `src/streaming/3dep/fetch_3dep_metadata.py` ; it changes 3DEP matches of every eval table and the pre-training sampling pool, so rerun the matches, the site table and the eval-site exclusion afterwards, and note it in both working docs. [Skip leaf on and remove outdated tables from this experiment; the leaf-on tests didn't work well and the results are not used elsewhere].

- need to re-run all matching pipelines against the new registry

*[when NEON 2027 released] refresh data using RELEASE-2027* (NEON issue 117604: presence and sampled-area fields wrong in the 2026 release; 344 events NaN for lack of presence records): rerun 01-04, features for changed units and the probes when it is out.

Re-run ingestion and feature extraction using finalized tasks (sets of included rows, square vs circle, radius/side length, angle of square)

**Rerun full probes on versioned benchmark** Several tasks have out of date results on the full probes. the BBS *full* probe results, the comparison table and the Clay NAIP table below still show the old route-year task (12,934 rows) and are stale until the final full probes.

## Decisions (user)

- **Footprint = the area the labels describe (2026-12-21, user):** features are computed on the shape, size and angle of the plot the
  labels were measured on. This is a matter of correctness, decided from the survey design and not from which shape probes
  better. Code: `eagle_als.footprint` (strings `r11.3`, `s20`, `s30a-8.9`), registry `shape`, `side`, `side_col`, `rotation_col`;
  replaces the "radius" wording of older entries. Squares are capped at 141.4 m (they must fit the 100 m cookie), discs at 100 m.

  | table | labels describe | footprint | status |
  |---|---|---|---|
  | neon_vst | the whole 20 x 20 m plot / subplot | s20; angle 0 except 5 BLAN units (3.8 deg, NEON's UTM zone is not the cookie's). Assumes plot sides follow NEON's UTM grid | square |
  | nlcd | one 30 m pixel of the Albers grid | s30 with the pixel's angle to the cookie's UTM grid (-16 to 17 deg) | square |
  | ofo_trees | tree metrics computed inside a disc that fits the plot | r11.1-30, the same disc. Plots are mixed (133 of 166 circles); a square would need targets recomputed in it | disc, matches |
  | pnw_cms | fixed-area plots, equal-area disc from the plot size | r11.3-17.9 | disc |
  | blm_aim | 75 ft radius plot | r22.9 | disc, matches |
  | nps_vmi | plots of mixed shape: 2,289 circle, 659 square, 824 rectangle, 2,447 unknown; area known for 1,634 of 6,264 | r30 for all: a neighbourhood, not the plot | **open** |
  | lfrdb, vegbench | plot shape and size not in the tables | r50 default | neighbourhood |
  | bbs, butterflies, snapshot_usa, satbird_* | species around a point or route | registry radius | neighbourhood by design |

  Raw NAIP with an image model (DINOv3-sat, planned): do not crop the image to the plot (20 m is 20-33 px, 1-2 patches of 16 px).
  Proposal: a fixed larger north-up image at fixed resolution, patch tokens averaged by their overlap with the footprint.
- **NEON 3DEP fallback (2026-12-21, user):** neon_vst units whose 3DEP disc is empty take the next product / survey within  
+-3 y (`03_match_lidar.py` + `03b_disc_check.py`; `eagle_als.match.footprint_candidates`, opt-in). 100 units moved (64 to  
another survey), 4 left without lidar; table 1,582 units. Only neon_vst: `match_3dep` and the other tasks are unchanged.
- **NEON small-stem density log only (2026-12-21, user):** `small_stem_density_per_ha` dropped as a target, `small_stem_density_log`  
kept (the log target shows the signal); neon_vst now has 11 targets. Light probes rerun (job 25546499).
- **Measured targets, not modeled ones (2026-12-21, user):** imputed heights dropped from pnw_cms. Height targets need >= 90% of the live  
trees measured; FremontWinemaNF has none, because its provider mixed in predicted heights (Claude's application of the rule).  
Species count dropped. StJoe dropped (0.56 pts/m2, no return numbers). Test share 0.41 and the unstated datum accepted.
- **PNW CMS dominant species (2026-12-21, user):** task `pnw_cms_species` = single species with >= 60% of live basal area; mixed plots  
ignored; scored with all classes and with classes >= 20 in train and test, as the other datasets.
- **OFO split (2026-12-21, user):** OFO's published split kept, although 8 Eshom2020 test plots are 300-500 m from a train plot.
- **OFO survey unit (2026-12-21, user; replaces 2026-11-29):** each plot's largest inscribed disc at its centre, 11-30 m; trees and  
metrics recomputed in it.
- **Radius per plot (2026-12-21, user):** a table may give each row its own analysis radius (registry `radius_col`, column  
`radius_m`, rounded to 0.1 m); lidR, ForPT and NAIP use it, `Task.df.radius_m` carries it. Tables without it keep one  
radius. Extends the 2026-11-12 decision below. First user: `pnw_cms` (11.3-17.9 m).
- **Targets changed (2026-12-18, user):** `dead_ba_fraction` dropped from neon_vst (now 12 targets) and pnw_cms (redundant  
with snag basal area); conifer and hardwood basal area replaced by `conifer_ba_fraction` (own group `composition`) in  
ofo_trees (now 7 targets) and pnw_cms (11). Light probes of both registered tasks rerun as job 25483788  
(`light_task_delta.sbatch neon_vst ofo_trees`); **until its results are committed, the neon_vst and ofo_trees numbers**  
**below use the old targets (13 and 8)**. The light l2 values (1 and 10) were tuned on the old targets and kept.
- **PNW CMS imagery years (2026-12-18):** evaluate AlphaEarth and NAIP although most surveys predate them; record the gap  
distribution and median (AlphaEarth: median 7 y, range 0-15 y; NAIP after extraction) and quote them with the scores.
- **Light l2 per task for small tables** (2026-11-30): the user asked to tune ofo_trees' l2 and use it in the light  
probe: one value for all feature sets, chosen on train rows (3-fold CV x 5 seeds; minimizes the mean shortfall from  
each feature set's own best l2, over location, each set alone and location + each set). Stored in  
`scripts/baseline_eval/light_l2.yaml`, read by `probes.light_l2`; other tasks stay at 1e-2.
- **Light probe while data change** (2026-11-29): until tasks and features are final, probe with `02_linear_probe.py --light`: one fit at a fixed l2 = 1e-2 (no CV), all classes (min_count 1). Features only by default; the user asked  
for the light gain beyond location on 2026-11-30 (`--light --with-location` -> `results/light/<model>+loc/`).  
Results in `results/light/<model>/` and `results/light/summary.md`. The full probe (CV over 8 penalties, both class  
sets, gain beyond location) is for the final numbers.
- **OFO survey unit (2026-11-29):** one standardized 30 m disc per plot at the plot centre, metrics from the stem-mapped  
trees inside it; plots that cannot hold the disc are dropped. Consistent with the other tasks and removes the  
instability of tiny plots; whole-plot footprints may be considered later. Targets (trees >= 25.4 cm DBH): live,  
snag, conifer and hardwood basal area; QMD; large-tree (> 75 cm) and live-tree density; top height.
- **Radius (2026-11-12):** one radius per task for every area-based feature set (point-only ones, AEF centre pixel  
and location/SatCLIP, excepted), following the task's `radius` in `datasets/registry.yaml`; tables without one use  
the documented 50 m default.
- **Lidar capped at 100 m for this evaluation run (2026-11-12):** ForPT and lidR features use each task's registry  
radius capped at the cached cookie's 100 m (`eagle_bench.tasks.lidar_radius`): nlcd 15 m; nps_vmi, ofo_trees 30 m;  
lfrdb, vegbench, butterflies, blm_aim 50 m (default); snapshot_usa 100 m; **bbs 100 m (registry 150 m) and**  
**satbird_winter 100 m (registry 300 m) are capped**, so on those two tasks lidar sees a smaller area than Clay NAIP.  
Features are computed from the points in the disc only (crop, then embed / compute metrics). Output dirs per radius  
(`r15`, `r30`, `r50`, `r100`); the probe picks each task's with `--embeddings '<dir>/r{radius}...'`.
- **One linear probe for everything (2026-11-12):** `eagle_als.linear_probe`, a single torch `nn.Linear` on standardized  
features, full-batch L-BFGS from zero weights; class-balanced softmax (multiclass), per-target sigmoid BCE  
(multilabel), squared error on standardized targets (regression); NaN labels masked; `l2/2 ||W||^2` with l2 from  
1e2 to 1e-5 chosen by 3-fold CV on train (balanced accuracy / mean AUROC / mean R2). Consistency across experiments  
matters more than matching sklearn. Used by the benchmark (`eagle_bench.probes`) and the pre-training evaluation  
(`eagle_als.probe`, `probe_table`). Synthetic check vs sklearn: bal. acc. 0.510 vs 0.506, AUROC 0.925 vs 0.925,  
R2 0.962 vs 0.962.
- **Lidar derived metrics (2026-11-10):** `lidR::stdmetrics` (Roussel et al. 2020) on height above ground in the  
analysis disc, with and without a few terrain metrics (elevation, slope, aspect from ground points; TWI from a  
provider). No intensity, no GEDI simulation. Probes: linear and gradient boosting. `lidRmetrics` (Tompalski et al.)  
is a later candidate. Reason: standard feature sets over custom code.
- **lidR probe features (2026-11-29):** the stored lidR features include 13 intensity metrics (`i*`), `n` and `area`  
(`lidr_metrics.R` passes Intensity to `stdmetrics`). They are excluded at probe time, since intensity is uncalibrated  
across 3DEP collections and `n` mostly measures pulse density; no recompute. With terrain:  
`--exclude "^i|^n$|^area$"`; without: `--exclude "^i|^n$|^area$|^terrain_|^n_ground$"`. That leaves 41 stdmetrics  
(+ 8 terrain columns).
- **NAIP imagery (2026-11-11):** Clay v1.5 NAIP embeddings, averaged over a disc of the task's radius; nothing but the  
pooled vector per point is stored. DINOv3-Sat is a possible later option.
- **Official implementations (2026-11-11):** use the authors' code (ForPT, SatCLIP), cloned or installed outside the  
repo, rather than re-implementations.
- **Sites at collection edges (2026-11-12):** accepted and documented, not rematched (see Known data issues).
- **BLM AIM targets and reporting (2026-11-28):** 8 targets in 3 groups, chosen in `data_cleaning/blm_aim/targets.yaml`:  
cover_gap (TotalFoliarCover, AH_ShrubCover, AH_SagebrushCover, GapCover > 1 m), height (Hgt_Woody, Hgt_Shrub,  
Hgt_Herbaceous), richness (NumSpp_Total). Reported per target and as mean R2 per group (`r2__<group>`), never one mean  
over all targets. Radius 22.9 m = the plot radius. The PSU split is kept.
- **BBS now one row per route (2026-12-01)**: `bbs_occurrence` rows in the *light* tables are updated (light, with and without

location);

## Proposal: lidar embeddings for radii above 100 m (Claude, 2026-11-12, for review)

The cache holds 100 m-radius cookies; ForPT / lidR / QC currently cut a fixed 50 m disc from them. lidR metrics on a
larger disc only need more points (download). The point encoders (ForPT, EAGLE) are trained on 100 m cookies, so a
300 m area in one pass is out of distribution and ~9x the memory. Proposal:

1. The unit of embedding is always a training-sized cookie (100 m radius); centres on a square grid of spacing s over
   the task disc (s = 100 m: every point within 71 m of its nearest centre, so >= ~30 m of context).
2. Each point takes the up-cast encoder features (concatenated stage features of the voxels it belongs to; no decoder
   needed, this is what the cookie mean already pools) from its nearest-centre cookie (square cells).
3. Mean over points per 5 m cell, then over the cells inside the exact disc (area weighting instead of point-density
   weighting; no partial-square weights).

For radius <= ~30 m this is one centred cookie, as now. Cost for SatBird at 300 m: ~35-40 cookies/site, ~1.5 M passes,
~75 GPU-h at the measured 5.5 cookies/s (over the 30 GPU-h threshold; s = 141 m halves it), and the 400 m read around
each site is several TB, so it would stream (fetch, embed, keep only the pooled vector) like the NAIP fetch.
Suggested order: ForPT / lidR now at min(task radius, 100 m) from the existing cache (13 of 15 tasks exact, BBS and
SatBird labelled as capped); then the tiled path for BBS and SatBird, first checked on SnapShot (100 m: one cookie vs
tiles).

## Feature sets

| model | input | dim | state |
|---|---|---|---|
| AlphaEarth (AEF) | annual embedding, centre pixel (Earth Engine) | 64 | **done** (torch probe) |
| Location (RFF) | lat/lon, random Fourier features at several km scales | | **done** (torch probe) |
| SatCLIP L10 / L40 | lat/lon, official package + Hugging Face checkpoints | 256 | **done** (torch probe) |
| Clay v1.5 NAIP | NAIP chip embeddings averaged over the task disc | 1024 | **done** (results below) |
| ForPT | 3DEP cookie, task disc (<= 100 m), frozen LitePT-S teacher | 1008 | embedded at all radii (r15 875, r30 6,061, r50 25,227, r100 51,533); probe not run |
| lidR stdmetrics | 3DEP cookie, HAG in the task disc (+ 7 terrain columns) | 56 (+7) | computed at r15 875, r30 6,061, r50 24,171, r100 51,533 (job 24526193, 2026-11-25); blm_aim r22.9 not yet; probe not run |

Notes per model:

- **AlphaEarth:** trained on Sentinel-1/2, Landsat, GEDI, DEM, climate and geotagged text. Year = survey year clipped to
  2017-2025. Validated against the COG files (cosine median 1.000). Points on Delta: `$WORK/benchmarking/features/alphaearth`
  (features dir, log 2026-11-30).
- **ForPT** (`prs-eth/ForPT`, `epoch_30.pth`, LitePT-S 12.4M params): the teacher backbone loads into EAGLE's vendored
  LitePT with every key matching. Recipe from ForPT's linear-probe configs: xyz only, CenterShift, 5 cm grid, all 5
  encoder stages up-cast and concatenated, mean over points. Domain gap: pretrained on dense forest scans (ALS/ULS/MLS);
  3DEP is 2-30 pts/m² and mostly not forest, so expect it to do best on forest-structure tasks.
- **Clay NAIP:** one 1024-d embedding per non-overlapping 256x256 px chip: 256 m at 1 m NAIP (2010-2017), ~154 m at
  60 cm (2016+). Discs below ~150 m return the chip under the point, not centred on it. Year = NAIP year nearest the
  survey year (clipped to 2010-2021). File of a point = arithmetic on lat/lon (USGS quarter-quads), no STAC search.
  Code: `src/eagle_bench/naip_clay.py`, `scripts/baseline_eval/09_fetch_naip_clay.py`.

## Results

### Light probe, all models (2026-11-29, interactive job 24782747)

One fit per task at l2 = 1e-2 (tuned per task where set in `light_l2.yaml`: ofo_trees 10, neon_vst 1, pnw_cms 1), all classes, features only (decision below). Tables:
`scripts/baseline_eval/results/light/summary.md` (task scores, blm_aim and ofo_trees per target) and
`results/light/per_target.md` (per-target spread: full per-target table for tasks with <= 16 targets; for the others
quartiles of per-class F1 / per-species AUROC and the 3 best and worst targets with >= 10 positive test rows).
lidR columns from the batch light probes 24782604/05 (2026-11-30, all tasks incl. blm_aim at r22.9).

| task (score) | AEF centre | NAIP Clay | ForPT | lidR + terrain | lidR | location RFF | SatCLIP L10 | SatCLIP L40 |
|---|---|---|---|---|---|---|---|---|
| nlcd (bal_acc) | **0.591** | 0.469 | 0.233 | 0.332 | 0.280 | 0.188 | 0.198 | 0.205 |
| nlcd_level1 (bal_acc), 2026-12-21 | **0.727** | 0.615 | 0.389 | 0.470 | 0.413 | 0.271 | 0.283 | 0.276 |
| nlcd_forest (bal_acc), 2026-12-21 | **0.911** | 0.788 | 0.840 | 0.894 | 0.909 | 0.653 | 0.692 | 0.672 |
| lfrdb_ecosys (bal_acc) | **0.244** | 0.124 | 0.106 | 0.102 | 0.062 | 0.106 | 0.087 | 0.107 |
| lfrdb_nvc_group (bal_acc) | **0.221** | 0.122 | 0.105 | 0.090 | 0.063 | 0.114 | 0.113 | 0.098 |
| nps_vmi_macrogroup (bal_acc) | **0.372** | 0.253 | 0.209 | 0.251 | 0.136 | 0.173 | 0.213 | 0.180 |
| nps_vmi_group (bal_acc) | **0.353** | 0.230 | 0.164 | 0.161 | 0.117 | 0.113 | 0.108 | 0.111 |
| vegbench_formation (bal_acc) | **0.414** | 0.300 | 0.239 | 0.185 | 0.146 | 0.162 | 0.142 | 0.186 |
| vegbench_division (bal_acc) | **0.433** | 0.293 | 0.257 | 0.209 | 0.143 | 0.169 | 0.113 | 0.104 |
| vegbench_macrogroup (bal_acc) | **0.344** | 0.249 | 0.191 | 0.215 | 0.122 | 0.181 | 0.124 | 0.125 |
| vegbench_group (bal_acc) | **0.293** | 0.193 | 0.150 | 0.151 | 0.084 | 0.125 | 0.118 | 0.132 |
| bbs_occurrence (auroc) | **0.897** | 0.838 | 0.698 | 0.762 | 0.718 | 0.857 | 0.879 | 0.862 |
| butterflies_occurrence (auroc) | 0.734 | 0.725 | 0.529 | 0.585 | 0.531 | **0.779** | 0.771 | 0.762 |
| snapshot_usa_occurrence (auroc) | **0.771** | 0.694 | 0.655 | 0.725 | 0.696 | 0.746 | 0.767 | 0.748 |
| satbird_winter_occupancy (auroc) | **0.925** | 0.912 | 0.791 | 0.808 | 0.724 | 0.893 | 0.899 | 0.897 |
| satbird_summer_occupancy (auroc), 2026-12-21 | **0.937** | 0.928 | 0.814 | 0.830 | 0.745 | 0.904 | 0.904 | 0.911 |
| blm_aim (r2) | **0.481** | 0.390 | 0.173 | 0.210 | 0.114 | 0.227 | 0.199 | 0.254 |
| ofo_trees (r2), l2 = 10 (2026-12-21, 166 plots) | 0.269 | 0.307 | **0.508** | 0.359 | 0.346 | 0.208 | 0.216 | 0.248 |
| pnw_cms (r2), l2 = 1 (2026-12-21, 11 targets) | 0.400 | 0.262 | **0.589** | 0.555 | 0.550 | 0.094 | 0.066 | 0.047 |
| pnw_cms_species (bal_acc), 2026-12-21 | **0.332** | 0.287 | 0.268 | 0.286 | 0.250 | 0.207 | 0.188 | 0.224 |
| neon_vst (r2), l2 = 1 (2026-12-21: 11 targets, 3DEP fallback) | 0.307 | 0.343 | 0.459 | 0.495 | **0.497** | 0.127 | 0.133 | -0.256 |

Observations (light probe; not final numbers):
- SatCLIP (added 2026-12-21) scores like the location RFF baseline on most tasks: within 0.03 on 16 of 20 (L10) and 15 of 20 (L40). It is a second
  location-only baseline, not a competitor to the imagery and lidar features. L40 is negative on neon_vst (-0.23, L10 0.12). The
  l2 values of ofo_trees, neon_vst and pnw_cms were tuned without SatCLIP and are used as they are.
- AEF is best on every classification task, on 3 of 4 occurrence tasks and on blm_aim; NAIP Clay second. ForPT and
  the lidR metrics are near the location-only baseline on the vegetation-class tasks and below it on occurrence.
- Location alone beats every feature set on butterflies (AUROC 0.78) and beats NAIP/ForPT/lidR on BBS: occurrence
  tasks are largely geography under this split.
- lidR with terrain >> without on every task (e.g. nps_vmi_macrogroup 0.25 vs 0.14). `terrain_elev_mean` is absolute
  elevation, a geographic proxy; the "+terrain" gain is partly location, not structure.
- **Lidar wins where structure is the target.** OFO: lidR+terrain mean R2 0.61 (live BA 0.77, conifer BA 0.81, top
  height 0.77) vs AEF 0.21; ForPT best on large-tree density (0.69) and QMD (0.67, AEF 0.01). blm_aim: ForPT best on
  woody height (R2 0.55 vs AEF 0.46), poor on cover; the lidR metrics are the same (woody height 0.55, 0.56 with
  terrain) and also poor on cover (lidR 0.03-0.05, +terrain 0.13-0.25, below location alone 0.16-0.38) and on
  herbaceous height (<= 0.07). The 22.9 m AIM plots are sparse shrubland, where 3DEP returns little cover signal.
  OFO has only 22 test plots.
- (The OFO numbers in the bullets above and below are from 2026-11-29: old 109-plot table, l2 = 1e-2. The table row is the
  166-plot rebuild at l2 = 10; not comparable, the test set changed from 23 to 49 plots.)
- **OFO with the light probe is unreliable for wide features**: 86 training plots and a fixed l2 give strongly
  negative R2 (NAIP 1024-d: snag BA -0.99; location top height -1.85). OFO needs the CV-tuned l2 (full probe).
- BBS per species (AUROC; route-level table, 2026-12-01): AEF median 0.93 (q10 0.74), NAIP 0.88 (0.67), ForPT 0.72 (0.49). The
  examples that follow come from the earlier route-year table and were not rechecked. Low for all feature sets: wide-ranging
  or water/raptor species (Turkey Vulture 0.42-0.49, Osprey, Bald Eagle); high: range-restricted species
  (Olive Sparrow, Lucy's Warbler) and, for ForPT, wet-forest species (Pacific Wren 0.97, Varied Thrush 0.95).

### Nearest-neighbour location baseline (2026-12-21)

`location_knn1`, `location_knn10` (`06_location_baseline.py --knn K`) and the comparison with a random split: method, table and
interpretation in `scripts/baseline_eval/SPATIAL_HOLDOUT.md`. In short, the hold-outs weaken the location signal but on most tasks
do not remove it; BBS and NLCD are so sparse that the split hardly changes the distance to the nearest train row.

### Light probe: gain beyond location (2026-11-30, interactive GPU job 24805434)

`02_linear_probe.py --features <m> --light --with-location`: location alone (192 RFF), features alone and both, all at
l2 = 1e-2, on the rows with features. Gain = both - location; 95% cluster-bootstrap interval (0.25 degree cells of test
rows, 500 replicates); **bold** = interval above zero. Files: `results/light/<model>+loc/gains.md`; interactive:
`results/results.html`, Light view, "Gain over location". Location = location-alone score on AEF's rows.

| task (metric) | location | AEF centre | NAIP Clay | ForPT | lidR + terrain | lidR |
|---|---|---|---|---|---|---|
| nlcd (bal_acc) | 0.188 | **+0.356 [+0.30, +0.42]** | **+0.285 [+0.24, +0.34]** | **+0.096 [+0.05, +0.14]** | **+0.069 [+0.02, +0.12]** | **+0.073 [+0.03, +0.12]** |
| lfrdb_ecosys (bal_acc) | 0.106 | **+0.157 [+0.12, +0.19]** | **+0.056 [+0.03, +0.09]** | **+0.055 [+0.02, +0.09]** | **+0.061 [+0.04, +0.10]** | **+0.042 [+0.02, +0.08]** |
| lfrdb_nvc_group (bal_acc) | 0.114 | **+0.099 [+0.07, +0.13]** | **+0.045 [+0.02, +0.07]** | **+0.025 [+0.01, +0.06]** | **+0.058 [+0.04, +0.10]** | **+0.040 [+0.01, +0.08]** |
| nps_vmi_macrogroup (bal_acc) | 0.173 | **+0.170 [+0.13, +0.23]** | **+0.084 [+0.04, +0.13]** | **+0.087 [+0.05, +0.14]** | **+0.105 [+0.08, +0.17]** | **+0.050 [+0.03, +0.10]** |
| nps_vmi_group (bal_acc) | 0.113 | **+0.177 [+0.15, +0.23]** | **+0.100 [+0.06, +0.15]** | **+0.100 [+0.08, +0.14]** | **+0.115 [+0.08, +0.16]** | **+0.096 [+0.06, +0.13]** |
| vegbench_formation (bal_acc) | 0.162 | **+0.220 [+0.15, +0.28]** | **+0.134 [+0.09, +0.19]** | **+0.101 [+0.05, +0.17]** | **+0.091 [+0.06, +0.14]** | **+0.061 [+0.05, +0.09]** |
| vegbench_division (bal_acc) | 0.170 | **+0.217 [+0.17, +0.28]** | **+0.130 [+0.09, +0.18]** | **+0.115 [+0.07, +0.17]** | **+0.115 [+0.08, +0.16]** | **+0.061 [+0.04, +0.09]** |
| vegbench_macrogroup (bal_acc) | 0.181 | **+0.142 [+0.11, +0.18]** | **+0.085 [+0.04, +0.12]** | **+0.074 [+0.05, +0.11]** | **+0.063 [+0.04, +0.09]** | **+0.035 [+0.02, +0.06]** |
| vegbench_group (bal_acc) | 0.125 | **+0.148 [+0.11, +0.17]** | **+0.072 [+0.03, +0.11]** | **+0.078 [+0.06, +0.11]** | **+0.084 [+0.06, +0.11]** | **+0.043 [+0.02, +0.07]** |
| bbs_occurrence (mean_auroc) | 0.857 | **+0.039 [+0.03, +0.04]** | **+0.029 [+0.02, +0.03]** | -0.005 [-0.01, +0.00] | **+0.011 [+0.01, +0.02]** | **+0.012 [+0.01, +0.02]** |
| butterflies_occurrence (mean_auroc) | 0.779 | -0.006 [-0.02, +0.01] | +0.010 [-0.00, +0.03] | -0.044 [-0.07, -0.02] | -0.025 [-0.04, -0.00] | -0.030 [-0.05, -0.01] |
| snapshot_usa_occurrence (mean_auroc) | 0.746 | **+0.008 [+0.00, +0.03]** | -0.030 [-0.05, +0.00] | -0.055 [-0.07, -0.02] | +0.009 [-0.00, +0.03] | +0.014 [-0.00, +0.03] |
| satbird_winter_occupancy (mean_auroc) | 0.893 | **+0.037 [+0.03, +0.04]** | **+0.037 [+0.03, +0.04]** | **+0.012 [+0.01, +0.02]** | **+0.018 [+0.02, +0.02]** | **+0.014 [+0.01, +0.02]** |
| satbird_summer_occupancy (mean_auroc), 2026-12-21 | 0.904 | **+0.038 [+0.04, +0.04]** | **+0.040 [+0.04, +0.04]** | **+0.020 [+0.02, +0.02]** | **+0.022 [+0.02, +0.02]** | **+0.016 [+0.02, +0.02]** |
| blm_aim (mean_r2) | 0.223 | **+0.278 [+0.26, +0.30]** | **+0.195 [+0.17, +0.21]** | **+0.107 [+0.09, +0.12]** | **+0.128 [+0.11, +0.15]** | **+0.080 [+0.06, +0.10]** |
| ofo_trees (mean_r2), l2 = 10, 166 plots | 0.208 | **+0.158 [+0.09, +0.50]** | +0.096 [-0.08, +0.24] | **+0.257 [+0.10, +0.75]** | +0.293 [-0.76, +0.59] | +0.295 [-0.85, +0.59] |
| pnw_cms (mean_r2), l2 = 1, 11 targets | 0.094 | **+0.307 [+0.27, +0.40]** | **+0.151 [+0.10, +0.26]** | **+0.481 [+0.44, +0.62]** | **+0.482 [+0.45, +0.63]** | **+0.484 [+0.45, +0.64]** |
| pnw_cms_species (bal_acc) | 0.207 | **+0.127 [+0.05, +0.25]** | +0.044 [-0.04, +0.14] | +0.068 [-0.01, +0.14] | **+0.086 [+0.02, +0.16]** | +0.069 [-0.01, +0.15] |
| neon_vst (mean_r2), l2 = 1, 11 targets, 3DEP fallback (2026-12-21) | 0.126 | **+0.220 [+0.03, +0.36]** | **+0.239 [+0.01, +0.40]** | **+0.325 [+0.21, +0.48]** | **+0.401 [+0.29, +0.65]** | **+0.415 [+0.30, +0.65]** |

**neon_vst** (2026-12-21: 11 targets, small-stem density on a log scale only, 3DEP fallback; 1,162 train / 416 test units
with lidar of 1,582, 8 test sites; per target in `results/light/per_target.md`): the lidar sets lead (mean R2: lidR 0.50,
lidR + terrain 0.50, ForPT 0.46, NAIP 0.34, AEF 0.31, location 0.13). Heights: lidR R2 0.78-0.79 for Lorey / top / max
height (ForPT 0.69-0.73, AEF 0.32-0.46); live basal area lidR 0.62, ForPT 0.59, NAIP 0.50, AEF 0.45; height SD lidR 0.60;
QMD 0.42; large-tree density 0.40; basal-area Gini 0.27. Snag basal area stays poor (<= 0.16). Small-stem density (log):
AEF 0.31, lidR 0.19, location alone 0.28, location + features 0.32-0.35: understory density is mostly geography here.
Gains over location are positive for every set (lidR +0.42, ForPT +0.33; AEF and NAIP +0.22-0.24 with lower bounds near 0;
8 test sites). Before the fallback and the target change (13 targets, 1,478 units with lidar) lidR was 0.41, ForPT 0.39:
part of the rise is the dropped raw small-stem target (R2 <= 0), part the 100 recovered units.
OFO at its tuned l2 = 10 (the 2026-11-30 retune had never been committed: `light_l2.yaml` existed only in a stash):
location -0.37 -> 0.005, ForPT 0.27 -> 0.59, NAIP -0.22 -> 0.08, but lidR+terrain 0.61 -> 0.36 (one l2 for all sets).

**pnw_cms and rebuilt ofo_trees** (2026-12-21, each plot's own radius; per target in `results/light/per_target.md`):
- pnw_cms, test R2: top height ForPT 0.84, lidR 0.82, AEF 0.60, NAIP 0.39; live basal area ForPT 0.71, lidR 0.71, AEF 0.51, NAIP 0.29; conifer share
  ForPT 0.40, lidR 0.04, AEF 0.25, NAIP 0.14. Snag basal area is not predicted by any set (<= 0.10). AEF imagery is a median 7 y
  after the survey (NAIP 1 y), which counts against AEF. 9 plots have no lidar features (2 test).
- pnw_cms_species, **full probe** (balanced accuracy; chance 0.33 / 0.06):

  | classes | AEF | ForPT | NAIP | location RFF | SatCLIP L10 / L40 | gain over location: AEF | ForPT | NAIP |
  |---|---|---|---|---|---|---|---|---|
  | >= 20 (3 species) | 0.722 | **0.724** | 0.570 | 0.569 | 0.549 / 0.564 | **+0.156 [+0.01, +0.40]** | **+0.243 [+0.05, +0.44]** | +0.038 [-0.11, +0.23] |
  | all (16 species) | **0.332** | 0.322 | 0.291 | 0.171 | 0.161 / 0.188 | **+0.146 [+0.05, +0.26]** | **+0.101 [+0.03, +0.19]** | +0.068 [-0.03, +0.18] |

  ForPT + location scores 0.810 on the 3 species. "All" is noisy: 9 of the 16 species have fewer than 10 plots in train or in test.
- ofo_trees: top height ForPT 0.76, lidR 0.72, AEF 0.42, NAIP 0.46; live basal area ForPT 0.73, lidR 0.62, AEF 0.57, NAIP 0.54. Intervals are still wide
  (49 test plots, few cells): only AEF's and ForPT's gains exclude zero. 4 train plots have no lidar features.

Observations (light, not final):
- Every feature set adds beyond location on all 9 vegetation-class tasks and blm_aim; AEF adds most everywhere
  (+0.10 to +0.36 bal. acc.; blm_aim +0.28 R2). The lidar sets add +0.03 to +0.12 bal. acc. on the vegetation classes,
  about as much as NAIP Clay there; lidR + terrain adds more than lidR alone (terrain carries elevation).
- Occurrence: small gains on BBS and SatBird for all but ForPT (AEF and NAIP +0.04 AUROC on SatBird); on butterflies
  nothing adds and ForPT / lidR make it worse (fixed-l2 overfitting on a small table); Snapshot USA only AEF (+0.008).
- ofo_trees (old 109-plot table): intervals were meaningless (22 test plots in few cells: a bootstrap R2 on 2-3 resampled cells explodes);
  location alone is R2 -0.38 at the fixed l2. Use the full probe for OFO.
- Fixed-l2 caveat: the block weights (1/sqrt(d) per block) were rescaled for the light probe, see the log.

### Comparison, torch probe (test split, min_count=20)

Combined table: `scripts/baseline_eval/results/summary.md` (`07_unified_summary.py`); per model
`results/<model>/summary.md`. AEF, location and SatCLIP use the centre point; Clay NAIP and ForPT the task disc (ForPT
capped at 100 m). lidR to add.

| task | metric | AlphaEarth | location RFF | SatCLIP L10 | SatCLIP L40 | Clay NAIP | ForPT |
|---|---|---|---|---|---|---|---|
| nlcd | bal. acc. | **0.738** | 0.306 | 0.402 | 0.396 | 0.606 | 0.415 |
| nlcd_level1 (2026-12-21; 6 of 8 classes) | bal. acc. | **0.776** | 0.383 | 0.441 | 0.424 | 0.707 | 0.527 |
| nlcd_forest (2026-12-21) | bal. acc. | **0.924** | 0.601 | 0.684 | 0.747 | 0.877 | 0.914 |
| lfrdb_ecosys | bal. acc. | **0.571** | 0.283 | 0.244 | 0.220 | 0.370 | 0.381 |
| lfrdb_nvc_group | bal. acc. | **0.437** | 0.146 | 0.179 | 0.198 | 0.264 | 0.289 |
| nps_vmi_macrogroup | bal. acc. | **0.466** | 0.271 | 0.245 | 0.285 | 0.365 | 0.297 |
| nps_vmi_group | bal. acc. | **0.577** | 0.197 | 0.272 | 0.305 | 0.395 | 0.366 |
| vegbench_formation | bal. acc. | **0.519** | 0.227 | 0.236 | 0.237 | 0.412 | 0.373 |
| vegbench_division | bal. acc. | **0.462** | 0.188 | 0.180 | 0.211 | 0.382 | 0.353 |
| vegbench_macrogroup | bal. acc. | **0.404** | 0.144 | 0.170 | 0.166 | 0.330 | 0.258 |
| vegbench_group | bal. acc. | **0.344** | 0.116 | 0.148 | 0.140 | 0.237 | 0.229 |
| bbs_occurrence | mean AUROC | **0.895** | 0.858 | 0.870 | 0.860 | 0.863 | 0.718 |
| butterflies_occurrence | mean AUROC | 0.664 | **0.715** | 0.704 | **0.715** | 0.683 | 0.570 |
| snapshot_usa_occurrence | mean AUROC | **0.806** | 0.761 | 0.727 | 0.760 | 0.752 | 0.680 |
| satbird_winter_occupancy | mean AUROC | **0.927** | 0.897 | 0.901 | 0.905 | 0.915 | 0.802 |
| blm_aim (stale: old 12 targets, 9,233 rows, 50 m) | mean R2 | **0.511** | 0.192 | 0.169 | 0.231 | 0.458 | 0.246 |
| ofo_trees | mean R2 | **0.295** | 0.291 | -0.026 | 0.243 | 0.249 | 0.267 |

AlphaEarth is best on 14 of 15 tasks; on butterflies, location alone beats every image embedding. Location-only is
close to AEF on the bird/mammal occurrence tasks (AUROC within 0.03-0.05) and on OFO, far below it on the vegetation
classifications. Compared with the old sklearn probes most scores moved by a few hundredths either way (AEF NLCD 0.751
-> 0.738; SatCLIP L40 lfrdb_ecosys 0.290 -> 0.220), the exception being location RFF on OFO (-0.004 -> 0.291).

ForPT (frozen 3DEP cookies, 2026-11-25) is the weakest feature set on the occurrence tasks (AUROC 0.68-0.80, below
location alone, which it does not see) and on NLCD, but beats location and SatCLIP on every vegetation classification
and beats Clay NAIP on the two LFRDB tasks; on OFO trees (0.267) it is behind AEF and location (0.295, 0.291). Structure alone carries vegetation-type
signal but no geography.

### Clay NAIP, all tasks (torch probe, 2026-11-12)

`scripts/baseline_eval/results/naip_clay/summary.md`.

| task | radius | metric | score | chance / prevalence |
|---|---|---|---|---|
| nlcd | 15 m | bal. acc. | 0.606 | 0.125 |
| lfrdb_ecosys | 50 m* | bal. acc. | 0.370 | 0.045 |
| lfrdb_nvc_group | 50 m* | bal. acc. | 0.264 | 0.037 |
| nps_vmi_macrogroup | 30 m | bal. acc. | 0.365 | 0.042 |
| nps_vmi_group | 30 m | bal. acc. | 0.395 | 0.043 |
| vegbench_formation | 50 m* | bal. acc. | 0.412 | 0.091 |
| vegbench_division | 50 m* | bal. acc. | 0.382 | 0.062 |
| vegbench_macrogroup | 50 m* | bal. acc. | 0.330 | 0.037 |
| vegbench_group | 50 m* | bal. acc. | 0.237 | 0.024 |
| bbs_occurrence (163 spp.) | 150 m | mean AUROC / AP | 0.863 / 0.197 | AP 0.037 |
| butterflies_occurrence (51 spp.) | 50 m* | mean AUROC / AP | 0.683 / 0.577 | AP 0.408 |
| snapshot_usa_occurrence (37 spp.) | 100 m | mean AUROC / AP | 0.752 / 0.287 | AP 0.128 |
| satbird_winter_occupancy (467 spp.) | 300 m | mean AUROC / AP | 0.915 / 0.483 | AP 0.109 |
| blm_aim (12 targets) | 50 m* | mean R2 | 0.458 | |
| ofo_trees (2 targets) | 30 m | mean R2 | 0.249 | |

\* no radius in the registry, 50 m default (no effect for Clay below ~130 m). NAIP years were clipped to 2021 for all
SatBird rows, 67% of OFO and 45% of LFRDB. 87,298 of 87,749 points have an embedding (451 touch no NAIP cell, 350 of
them LFRDB plots, probably outside CONUS). OFO needed the strong end of the l2 grid (l2 0.1 gave R2 -1.2).

## Known data issues

Details and paths in `CLAUDE.md` (Known data issues).

- **Noise points:** the old PDAL filter `Classification![7:7],Classification![18:18]` dropped nothing (PDAL ORs ranges
  on one dimension). Fixed 2026-11-12 with `eagle_als.fetch.NOISE_FILTER` (`filters.expression`), also used by the
  pre-training data code and `scripts/3dep/dataset.py`. Most of the Delta cache was fetched before the fix, so the
  feature scripts keep dropping classes 7/18.
- **Sites at collection edges:** matching uses footprint polygons, which are coarser than the point clouds, so a site
  can get a cookie with points on one side only or none in the disc. `10_cookie_qc.py` flags cookies with fewer than
  50% of the 3DEP minimum points (QL0/1 8, QL2 2, QL3/unknown 0.5 pulses/m² x disc area): 1,702 of 82,160 (SatBird
  3.2%, others <= 1.5%), 436 with an empty disc. 1,263 of the flagged cover < 50% of the disc's 5 m cells (edges);
  208 cover >= 90% but are sparse (mostly open water, a real signal), so flagged cookies are not dropped automatically.
  Empty discs give no ForPT / lidR features (`n_no_embedding` in the probe).
- **OFO trees (review 2026-11-28; fixed 2026-11-29 by the rebuild, `data_cleaning/ofo/`):** FOCAL2020's 10 plots have no DBH, so `basal_area_m2ha` = 0 (a
  placeholder scored as a true zero) and `total_trees` is NaN. `total_trees` and `trees_s1..s7` are raw counts:
  Spearman 0.83 between `total_trees` and plot area (0.02-4 ha), and the minimum DBH ranges 0-25.4 cm by project, so
  small size classes are missing, not zero, for most plots. The 14 Cambria2021 hyperplots are two rows per centre
  (nested plots for small and large trees) with the same cookie and different labels. Test = provider flag: 24 of 51
  test plots are Eshom2020 (0.04 ha plots), Cambria2021 has none. Location RFF matches AEF on OFO (R2 0.291 vs 0.295).
- **BLM AIM GapCover zeros (fixed 2026-11-28):** 2,115 of 24,024 plot visits have no canopy-gap records but GapCover
  = 0 in `I_Indicators` (some with 0% foliar cover). Set to NaN, flag `canopy_gap_records`. GapCover uses the NRI
  `canopy` gap type (any plant, trees and annuals included, gaps >= 1 ft), verified against the raw intervals.
- Open water and some urban cookies have no ground points: terrain metrics NaN, lidR `zentropy` NA on flat cookies;
  the probe fills NaNs with the train median.

## Log

### 2026-12-22 (NCSA Delta): BBS ingestion scripted from the raw release, eval table rebuilt

- `data_cleaning/bbs/00_download.py` ... `03_export.py` replace the notebooks and `01_route_table.py` (README there). Source: 2026 release,
  doi 10.5066/P144YU3S; the converted parquets equal the previous ones. CRS verified (NAD 83, release metadata).
- New table: 2,813 routes (1,400 train / 1,413 test), 445 species; 2,766 routes in common with the old one (+47, -22), no route
  changed side. Reason: the old table used 3DEP collection years from before their correction; 697 of its 12,934 surveys (503 routes) were
  > 3 years from the lidar. Checks: the new export code on the old route-years gives the old labels exactly; the new labels equal an
  independent recount from the raw CSVs.
- 63 usable cookies added to the shared cache (110 further sites are empty). **Next (user):** no BBS
  probes yet. First redo the lidar matching of all datasets on the refreshed 3DEP registry, then features and probes. Until then the
  `bbs_occurrence` scores are from the old table.
- Decision (user): filter only on weather, and only at the start of the run, since only stop 1 is used (BBS's weather table on `StartWind` /
  `StartSky`). 33 surveys dropped (13,295 left), no route lost, 22 labels changed from 1 to 0. Other BBS criteria are not applied.
- Metadata pass over the other datasets: new `data_cleaning/nlcd/README.md` and `datasets/NEON_vst_eval/README.md`; LFRDB eval README counts
  corrected (it described an older table: 6,742 rows, now 8,027); CRS of lfrdb and snapshot_usa set to verified; VegBench source, version
  and hash; NPS and SnapShot run orders. Remaining work: "Dataset cleanup" above. `datasets/raw/{LFRDB,vegbench}` linked on Delta.

### 2026-12-21 (NCSA Delta): nearest-neighbour location baseline

- User: add a location baseline without training (k-NN or k=1; lat, lon, elevation standardized) to see whether the spatial hold-outs
  remove the spatial information.
- `eagle_bench.knn` (used through `probes.evaluate(knn=k)`, same rows, classes and metrics), `eagle_bench.elevation`,
  `17_extract_elevation_ee.py` (137,664 locations, all from 3DEP 10 m, `features/elevation/`), `06_location_baseline.py --knn`.
  Light and full results for k = 1 and 10 on all 21 tasks; both task sbatch scripts run them too. Summaries now give the split's scale
  (`nn_km_median`, `nn_km_p90`) for the location baselines.
- Write-up `scripts/baseline_eval/SPATIAL_HOLDOUT.md`, made with `18_spatial_holdout_check.py`.
- Checks: predictions equal scikit-learn's k-NN; every other model's column in both summary tables unchanged.

### 2026-12-21 (NCSA Delta): square plot footprints

- User: allow square as well as circular plots; record the angle; labels and footprint must match; migrate for correctness; plan
  the removal of superseded disc features.
- `eagle_als.footprint`; `Task.df["footprint"]` replaces `radius_m`; `04` / `05` take `--footprint task` and `--only s20,s30` (were
  `--radius-m`, `--radii`); shards and NAIP tables have a `footprint` column (older ones are read as discs).
- `rotation_deg` added to the neon_vst and nlcd tables; all other columns unchanged.
- Checks: feature matrices of pnw_cms, ofo_trees and nps_vmi_group (lidR, ForPT, NAIP) identical to the previous code; nlcd
  squares agree with the true Albers pixel on 99.4% of random points (worst site 97.8%); stored r50 QC reproduced on 40
  cookies; the < 20 points rule of the NEON 3DEP fallback flags the same pairs in the square as in the disc (1,792 pairs).

### 2026-12-21 (NCSA Delta): SatBird summer light probes

- User: the summer task is ready for the benchmark; how much lidar cache would it need? Checked: no fetch needed, the cookies
  and all 5 feature sets were already done (2026-12-02). Summer sites with lidar: 103,063 of 107,863 (4,637 empty, 161 too
  few points, 2 errors, 2 with a cookie but no features), about 840 GB of cookies (8.1 MB each, from 1,500 sampled);
  45,293 of the 47,631 winter sites are shared, the 59,827 summer-only cookies are about 490 GB. Whole cache 146,420 ok
  cookies, about 1.2 TB; `/work/hdd/bjud` 1.68 of 2.93 TB used.
- Light probes `light_task_delta.sbatch satbird_summer_occupancy` (job 25546717, 32 CPUs, 43 min), all models, spliced;
  21 light tasks now. Mean AUROC (614 species): AEF 0.937 (+loc 0.943), NAIP 0.928 (0.944), ForPT 0.814 (0.924),
  lidR std+terrain 0.830 (0.926), lidR std 0.745 (0.920), location 0.904, SatCLIP L10 0.904, L40 0.911. Same order as winter.

### 2026-12-21 (NCSA Delta): NEON VST docs consolidated, small-stem density log only

- `data_cleaning/neon_vst/PLANNING.md` merged into its README ("Completed steps and decisions", product table, site
  lidar-coverage table) and removed; stale parts dropped (cloud-session notes, proposed sheet rows, early laspy probe).
- Open NEON decisions consolidated in next step 00.
- 3DEP fallback for empty discs measured (98 of 102 recoverable at 11.3 m) and adopted (user): `footprint_candidates` in
  `eagle_als.match` (opt-in, other tasks unchanged), `03b_disc_check.py`, fallback in 03. 100 eval units moved (64 to another
  survey; event restricted to ones with a target), 1,582 units. Cookie / feature jobs 25548403-10, AEF extracted directly;
  03b: no new empty disc. Light probes 25548450: lidR 0.50, ForPT 0.46, NAIP 0.34, AEF 0.31, location 0.13 (mean R2).
- User: small-stem density on a log scale only. `targets.yaml` edited, `04_export.py` rerun (1,580 units, 11 targets, split
  unchanged); light probes job 25546499 (`light_task_delta.sbatch neon_vst`).

### 2026-12-21 (NCSA Delta): SatCLIP light probes

- User: SatCLIP was missing from the light probes. No reason, `08_satclip_probe.py` had no `--light`: added (same l2 and class set as the
  other light probes), and both models added to `light_task_delta.sbatch` (without +location: SatCLIP is a function of the coordinates).
- Ran L10 and L40 on the 20 light tasks (interactive job 25541234, 5 min); tables and `results.html` rebuilt. Test run of the updated job
  on `pnw_cms_species`: same scores, all other light results unchanged. `satbird_summer_occupancy` has no light probes for any model.
- `data_cleaning/pnw_cms/README.md` brought up to date (ingestion complete, counts for the final 1,578 plots).

### 2026-12-21 (NCSA Delta): OFO rebuilt, PNW CMS registered, features and light probes

- OFO: one inscribed disc per plot (11-30 m), trees and metrics recomputed; 109 -> 166 plots. PNW CMS: 1,578 plots, 11 targets,
  measured heights only, no StJoe, no species count. All sites were already in the cookie cache; site table updated (old one:
  `als_cache/sites_before_pnw_cms_20261221.parquet`).
- Features for both: ForPT job 25543934; lidR, NAIP and probes in interactive job 25541234; AEF from Earth Engine (pnw_cms; ofo_trees
  points were already there).
- Light l2 tuned on train rows: ofo_trees 10 (unchanged), pnw_cms 1. Light probes (+loc) of all sets spliced; the other 17 tasks'
  scores are unchanged. Full probes not run.
- New task `pnw_cms_species` (dominant species, >= 60% of live basal area; 1,175 plots, 16 species, 3 with >= 20 in both splits):
  light and full probes done in interactive job 25541234 (Results); lidR light only, as for every task.
- `15_datasets_html.py` failed on per-plot radii (column dropped before use): fixed, `datasets/overview.html` rebuilt.

### 2026-12-21 (NCSA Delta): radius per plot

- `registry.row_radii`, `tasks.lidar_radii`, `feature_sets.cookie_matrix` / `naip_matrix` (shared by `02` and `14`); `04`, `05`,
  `09` take the radii per row. Storage unchanged (`r<R>/` dirs; NAIP tables have one row per point and radius).
- Checked: feature matrices of 6 existing tasks x 4 sets and the site / radius pairs identical before and after; PNW CMS
  trial (59 cookies lidR, 30 points NAIP, light probe) with a test registry entry. ForPT: only its crop was checked, no GPU run.
- Found: the `blm_aim` NAIP table is still pooled at 50 m, not the registry's 22.9 m (next step 0); the probe now warns.

### 2026-12-21 (NCSA Delta): coarser NLCD tasks

- User: the benchmark needs easier tasks. Added `nlcd_level1` (8 Level I classes, chance 0.125) and `nlcd_forest` (forest = codes
  41-43 vs the rest, chance 0.5) on the `nlcd` points, split and features. Woody wetlands (37 points, forest or shrubland by
  definition) are left out of `nlcd_forest` (confirmed by the user, 2026-12-21).
- Light probes (all feature sets, with and without location, l2 = 1e-2) run inside the interactive allocation 25541234 (2.5 min; queued job
  25543353 cancelled) and spliced. Forest: lidR metrics (0.909) level with AEF (0.911), ForPT 0.840, NAIP 0.788, location 0.653.
  Every feature set gains over location on both tasks (all intervals above zero).
- Old `nlcd` scores reproduced exactly except ForPT + location (0.283 -> 0.286; run on 4 instead of 8 threads, cause not checked).
- Full (CV) probes of the two new tasks run the same day for every model with full results (AEF, NAIP, ForPT, each with and without
  location; location; SatCLIP L10 / L40) with the new `scripts/baseline_eval/full_task_delta.sbatch` (user: results missing from
  `results/summary.md`); other tasks' full rows unchanged. No full lidR results exist for any task. `07_unified_summary.py` now
  orders rows by benchmark task order. In-training evaluation (pre-training) still uses `nlcd` only.

### 2026-12-18 (NCSA Delta): AOP retry, PNW CMS feature preparation

- AOP retry: 17 of 20 cookies recovered, 3 stay empty. BLAN / ABBY cookies checked: full disc coverage.
- `results.html` rebuilt: identical to the committed file, which already had neon_vst (light and gain views). SatBird
  summer is missing because it was never probed.
- PNW CMS: `targets.yaml` (draft), `06_export.py`, `07_check_cookies.py`; cookie job 25482921 and check 25482928 submitted.

### 2026-12-18 (NCSA Delta): status check, no new runs

- NEON VST jobs all COMPLETED: cookies 25435787, NAIP 25435791 (1,447/1,580 units; 133 in no NAIP cell), ForPT 25435790
  (1,478/1,492), lidR 25435789 (1,492/1,492), AOP fetch 25436493 (2,028/2,048 ok; failures in next step 00).
  First-return density of the AOP cookies (100 m disc): median 5.8 pts/m2, 5-95% 3.0-37.8.
- Found: the SatBird summer features finished 2026-12-02 but were never probed (next step 3b).
- Doc refreshed: next steps 000-3b, the NEON summary means (they were the 12-target ones), OFO / BLM AIM stale notes.

### 2026-12-17 (NCSA Delta): PNW CMS field plots (RDS-2020-0026) profiled and matched to 3DEP

- `data_cleaning/pnw_cms/01-03`: FVS tables converted to metric (DBH cm, heights m, trees per ha, plot areas from the FVS
  expansion fields), tree QC, 6 plots dropped for coordinate precision, 91 zero-tree plots kept; 16 candidate plot targets
  (trees >= 12.7 cm; the provider removed smaller trees).
- 3DEP match: 1,045 of 2,674 plots covered (39%), **297 within 3 y** (8 projects, northern Idaho; 272 on the provider's own
  2003/2006 acquisitions). CoosBay (890 plots) and most Oregon plots have no 3DEP footprint. Not exported or registered:
  decisions listed in the README. Datum not stated by the provider (crs unverified).
- **NOAA Digital Coast added to the pipeline** (user, 2026-12-17): registry `datasets/NOAA_digital_coast/`
  (`src/streaming/noaa/fetch_noaa_metadata.py`, 845 EPTs), opt-in pairing `match_3dep(..., sources=("AWS", "NOAA"))`
  with a `lidar_source` column, `eagle_als.fetch` resolves `NOAA_DC_*` names in their own CRS and drops classes 40-45.
  Defaults unchanged: 3DEP-only matching reproduces the old PNW table exactly, and a cached 3DEP cookie refetched
  identically. pnw_cms now pairs 1,659 plots (297 3DEP + 1,362 NOAA); 368 plots with lidar only as plain LAZ tiles are
  dropped and listed (`catalog/dropped_laz_only_plots.csv`, README).
- Lidar beyond the AWS 3DEP index (`04_lidar_sources.py`, `05_probe_lidar_sources.py`): OpenTopography catalog (incl.
  NOAA Digital Coast), USGS WESM (`$WORK/datasets_raw/usgs_wesm/WESM.gpkg`), DOGAMI. 2,027 plots within 3 y (1,963 on
  the provider's flight; 1,659 on EPT/COPC). Source notes for future datasets: `data_cleaning/LIDAR_SOURCES.md`. Found on
  the way: our AWS registry lags the bucket by 25 products; `USGS_LPC_ID_SaintJoe_2003` has NumberOfReturns = 0 and
  0.56 pts/m2; `eagle_als.fetch` assumes EPSG:3857 EPT storage (NOAA EPTs use per-dataset UTM).

### 2026-12-17 (NCSA Delta): NEON vegetation structure (`neon_vst`) ingested and registered

- Branch `neon-vst`. Raw data on the data partition: `datasets/raw/neon_vst` -> `$WORK/datasets_raw/neon_vst`. Details,
  numbers and decisions: `data_cleaning/neon_vst/README.md` (PLANNING.md merged into it 2026-12-21).
- `01_download.py`: per site (all-site request hit HTTP 429), token from `$NEON_API_KEY`, `--provisional`: 42 sites,
  6,858 plot events (702 provisional 2024-2026). Provisional data do not carry the issue 117604 fixes for old records
  (presence / sampled-area fields identical): rerun 01-04 with RELEASE-2027.
- User decisions applied: 0 (not NaN) without stems >= 10 cm, from NEON's explicit absence records (targetTaxaPresent,
  treesPresent); height outlier rejection (per-site robust allometry, |z| > 5); near-identical repeated stems collapsed;
  legacyData kept (paper era 2014-2017, user guide Table 4); targets added: Lorey height, height SD, basal-area Gini,
  large-tree density, dead basal-area share, small-stem density (AGB deferred); survey unit = 20 x 20 m (plots and the
  measured subplots of 40 x 40 m tower plots); one event per unit, the closest to 3DEP; split by NEON site.
- Eval table `datasets/NEON_vst_eval/`: 1,580 units (1,163 train / 417 test, 8 of 32 sites test), 12 targets in 4 groups,
  radius 11.3 m; registry table + task `neon_vst`; `validate_datasets.py neon_vst` ok. Its exclusion list (2,286 points)
  joins the pre-training eval-site exclusion (noted in the training doc).
- Features: global site table rebuilt (old copy `als_cache/sites_before_neon_vst_20261217.parquet`); 1,692 3DEP cookie
  sites (866 already cached). Jobs: cache 25435787, lidR r11.3 25435789 and ForPT r11.3 25435790 (`afterany` on the
  cache), NAIP 25435791. AEF was blocked by rejected Earth Engine
  credentials at first, extracted later the same day (all 1,580 units).
- The earlier plot-centroid cookie table is kept as `als_cache/sites_neon_vst_plotcentroids_20261217.parquet`.

### 2026-12-01 (NCSA Delta)

- **Dataset overview page** (user request; an earlier one was never built): `scripts/baseline_eval/15_datasets_html.py`
  -> `datasets/overview.html` (0.5 MB, self-contained; 11 tables, 16 tasks). Per table: site map by split, years,
  radius, split, CRS, notes, README and figure links; per task the class / species counts or regression target
  histograms, from `load_task`. Rerun after any dataset change. Observations: every task row has an `als_site_id`
  (100% lidar matched by construction), SatBird years are all 2022 (reference year), LFRDB has 350 rows outside CONUS.

### 2026-12-01 (Mac laptop)

- **BBS switched from route-years to one row per route** (user request; an agent had reported the task as per site-year).
  `data_cleaning/bbs/01_route_table.py` pools survey years (stop-1 occurrence in any year) -> `datasets/BBS_eval/bbs_eval.parquet`
  (2,788 routes, 1,386 train / 1,402 test, 444 species; 24 hybrid / form taxa dropped). `year` = rounded mean survey year;
  `year_mean`, `first_year`, `last_year`, `n_years`, `collection_year_AWS`, `year_diff_AWS(_max)` kept separately. Registry `bbs`
  and `tasks.py::_bbs` updated (`occ__<species>`); `route_presence.py` and `BBS_route_presence.parquet` removed.
- Features: ForPT / lidR / location need nothing new (cookie / coordinate keyed). AEF: 464 points at the new mean-year keys
  (COG route, `01_extract_aef.py`, 10 min, then stored as `part_bbs_occurrence_route.parquet`); NAIP: all 2,788 route discs at 150 m
  re-fetched (3,032 files, 23 GB streamed, 10 min; 22 points in no NAIP cell). Both on the Mac in `~/EAGLE_features`.
- Light probes (with and without `--with-location`) for all 5 feature sets, `--tasks bbs_occurrence` only, spliced into the existing
  result files (the other 14 tasks untouched; the probe overwrites a summary with only the tasks it ran): AEF 0.897, NAIP 0.838,
  ForPT 0.698, lidR+terrain 0.762, lidR 0.718, location 0.857 (mean AUROC, 346 species). Gains beyond location: AEF +0.039,
  NAIP +0.029, ForPT -0.005 (n.s.), lidR+terrain +0.011, lidR +0.012. Old route-year light numbers were AEF 0.899, location 0.858:
  the task is easier to read, not much different in score.
- Not rerun: the full (CV) probes for BBS, SatCLIP L10/L40 (light run added 2026-12-21), Delta features directory (copy the new
  `alphaearth/part_bbs_occurrence_route.parquet` and `naip_clay/bbs_occurrence.parquet` there to probe on Delta).

### 2026-11-30 (NCSA Delta)

- **OFO in the light gain table explained** (user question): 23 test plots in 7 bootstrap cells, so replicates with
  2-3 distinct cells have a tiny target variance and R2 explodes (intervals -22..+2.6); and at l2 = 1e-2 location
  alone overfits (R2 -0.38/-0.45), so the gains are measured against a broken baseline. User: tune OFO's l2 and use
  it in the light probe. Added `14_tune_light_l2.py` (train rows only; writes `light_l2.yaml`), `probes.light_l2`
  (used by `02 --light` and `06 --light` unless `--l2` is given) and `light_retune_delta.sbatch`. Tuning started in
  the GPU job, which ended after AEF (best l2 1) and NAIP (10); full tuning + light reruns: job 24806293.
  Not done: fixing the bootstrap R2 denominator (proposed, not asked for).

- **Light gain beyond location** (user request; interactive GPU job 24805434, A100, 16 CPUs): `--light` and
  `--with-location` now combine (`probes.evaluate_gain(l2=...)`). All 5 feature sets x 15 tasks, 2-3 min per feature set
  (env `envs/litept-gpu`; logs `$WORK/benchmarking/logs/light_loc_<model>_i.log`). Fix found on the first try: with a
  fixed l2 the 1/sqrt(d) block weights are not absorbed by CV and multiply each block's penalty by its width (64x for
  AEF, 192x for location), so "both" scored below "features alone" (nlcd 0.509 vs 0.591). For a fixed l2 the weights are
  now rescaled by sqrt(D/2) (total variance = number of columns, half per block): nlcd both 0.544, gain +0.356. The
  full (CV) probe is unchanged. Results table above.
- **results.html: "Gain over location" mode** (user request): toggle next to the Light / Full selector; per task and
  feature set the gain with its 95% interval (shaded green / red, left bar when the interval excludes zero, hover for
  the three scores); a click shows an interval plot (gain over location, and what location adds beyond the features)
  and a table of location / features / both, P(gain <= 0), rows and test cells. Reads `<model>+loc/gains.csv` in each
  view (Full view: AEF, NAIP, ForPT so far). Checked by rendering the page in jsdom (gain and scores modes, expanded task).

- **SatBird summer registered; cookie and feature jobs submitted** (user: benchmark only, not an in-training eval task).
  `datasets/registry.yaml` `satbird_summer` (radius 300 m like winter; this also adds its 108k hotspots to the
  pre-training exclusion, `squares.EVAL_SITES`), task `satbird_summer_occupancy` (train + test, 92,421 hotspots, 614
  species), `03_lidar_sites.py` priority last. `validate_datasets.py satbird_summer`: 108,298 rows, test share 0.153.
  Site table rebuilt (old copy `als_cache/sites_before_satbird_summer_20261130.parquet`): 149,279 unique sites
  (satbird_summer 107,863, 48,227 shared between tables); 63,203 to fetch = 62,568 SatBird summer + 635 BLM AIM sites
  of the 2026-11-28 rebuild that had never been fetched. New sbatch wrappers `lidar_cache_delta.sbatch` (32 CPUs, 64
  workers, 4 h, `--max-hours 3.7`; ~1.75 h expected at 10 cookies/s) and `naip_clay_delta.sbatch`. Jobs: cache
  24805576; NAIP 24805578 (`--tasks satbird_summer_occupancy`, radius 300 m); ForPT 24805579 (`-p gpuA100x4 -t 12:00:00
  --radius-m task`, ~8 GPU-h at the r100 rate of 2.25 cookies/s; also does the new blm_aim r22.9 cookies) and lidR
  24805580 (task radii), both `afterany` on the cache. Balances before: CPU 18,081 / 20,000 h, GPU 941 / 1,000 h.
  AEF: the user authenticated Earth Engine on Delta (login node; `~/.config/earthengine/credentials`), then
  `01_extract_aef_ee.py --project eagle-lidar --tasks satbird_summer_occupancy` in the interactive job: 36,257 new
  points in 72 s (the rest were shared with winter), 0 with no valid pixel; all 92,185 unique (lat, lon, year) points
  of the task have a row (92,127 keys: 58 points coincide at 6 decimals).
- **SatBird USA summer ingested** (user request). `00_build_hf_season.py` repackaged the 2026-11-29 Drive extract
  into the HF layout (same columns, order and dtypes as USA_winter; 122,593 hotspots, 85,553 / 18,511 / 18,529;
  the 50,781 hotspots shared with winter have the same split) and uploaded it to `sammlapp/SatBird-labels` (commit
  9e670b6; README counts 2056fd3). `01_download.py` re-fetched both seasons from HF (winter hashes unchanged; winter
  raw is now on Delta too). Stage 2: 108,298 hotspots kept (13,895 no footprint with a year, 400 only products
  outside 2010-2023), 1,360 products, 107,863 unique `als_site_id`. Stage 3: `datasets/SATBIRD_USA_summer_eval/`
  (614 of 670 species published, 540 with >= 20 in train and test; test 15%). Not registered yet.
- **VegBench README** written (`datasets/VegBench_eval/README.md`); raw-file provenance is still not recorded.
- **One features directory** (user request: copy one dir, pass one argument). All derived features moved (`mv`,
  same filesystem) to `$WORK/benchmarking/features/` (1.6 GB, ~230 files; repo symlink `datasets/raw/features`):
  `alphaearth/` (was `aef/points_ee`), `naip_clay/<task>.parquet` (was `naip_clay/pooled`), `forpt/r<R>_z/` (was
  `embeddings/forpt`), `lidr_stdmetrics/r<R>/`, `satclip/*.ckpt` (was `satclip_weights`). Working files (cookies, NAIP
  partials and index, AEF COG index, ForPT weights) stay where they were. `src/eagle_bench/feature_sets.py` maps model
  name -> path, pooling and excluded columns; probe with `02_linear_probe.py --features <name> [--features-dir DIR]`
  (or `$EAGLE_FEATURES`), SatCLIP with `08_satclip_probe.py --model satclip_l10`. Producers (`01_extract_aef_ee`, `04`,
  `05`, `09` with new `--pooled-out`) write there by default. Smoke test on ofo_trees + nlcd (light) for all five
  sets: nlcd scores identical to the committed light results. How to copy and run elsewhere:
  `scripts/baseline_eval/README.md`, "Feature storage".
- **Data audit** (user request). `scripts/validate_datasets.py`: all 10 registry tables load, warnings only
  (unverified CRS: lfrdb, snapshot_usa, satbird_winter, bbs, butterflies; test share far from 0.5: vegbench 0.32,
  satbird_winter 0.13, ofo_trees 0.21, all from published / unit splits; bbs has no `year_diff_AWS`).
  - *SatBird USA summer*: downloaded 2026-11-29 18:08-19:44 UTC by `$WORK/datasets_raw/satbird/fetch_summer.sh`
    (Google Drive tarball streamed, images / environmental skipped; sha256 of the stream saved). tar exited 2 on
    "trailing garbage", but the extract looks complete: 122,593 hotspots = 122,593 target JSONs = 85,553 train +
    18,529 valid + 18,511 test. **Not ingested**: no `hotspots.parquet` (the format `01_download.py` expects from HF,
    which has no summer), no download_log / SOURCE.md, the fetch script is not in the repo, no eval table, registry
    entry, cookies or features. Also, the SatBird winter raw files are not on Delta: `datasets/raw/satbird` points to
    a dir that holds only `USA_summer`.
  - *BBS* (`bbs_to_parquet.ipynb`, `match_bbs_als_and_split.ipynb`): raw CSVs came from the user's OneDrive (no
    source, version or date recorded; `Routes.csv`, `SpeciesList.csv` not in the repo). The notebooks don't run as
    they are (relative paths assume another folder; cell 10 uses an undefined `test_routes`), and they write
    `BBS_train_test.parquet`; the registered `_als_available` table came from `scripts/litePT/check_lidar_sources.py`.
    Labels are stop-1 counts only. Matching uses the product nearest 2026, then keeps surveys within 3 years of it,
    instead of `match_3dep` per survey year. **Since 2026-12-01** the task is one row per route (`data_cleaning/bbs/01_route_table.py`
    -> `datasets/BBS_eval/`, README there): 2,788 routes pooled over 12,934 route-years, 444 species, 24 hybrid / form
    columns dropped, `year` = rounded mean survey year, `collection_year_AWS` and `year_diff_AWS` kept separately. Before, the task
    used the 12,934 route-years (each cookie 4.6 times). Split = `unit_split` by route (not spatial blocks); 1 pair of routes sharing
    a cookie straddles train/test (FL_Peninsular_FDEM_Desoto_2018).
  - *Butterflies* (`subset_and_split_butterfly.ipynb`): raw `butterfly-data-paper-slim` is not on Delta. The paths
    are mixed (`../` and `../../`) and the notebook writes CSVs; the registered parquet also comes from
    `check_lidar_sources.py`. `EAGLE_site_index` comes from `arange` over a polars `unique()` with no fixed order, so
    rebuilding could renumber sites. 265 sites have 282 `als_site_id`s (surveys in different years matched different
    products); the task keeps the first id per site and pools labels across them. Split = `spatial_split` on sites.
  - Minor: `datasets/VegBench_eval/` has no README (it is in `data_cleaning/vegbench/README.md`); `datasets/OFO_trees/`
    is the old 1-file dir.
- **lidR feature shards compacted** (next step 3): `13_compact_shards.py` merged each
  `features/lidr_stdmetrics/r<R>` into one file (r15 90 files -> 875 rows, r22.9 4,458 -> 8,888, r30 612 -> 6,061,
  r50 2,426 -> 24,171, r100 25,240 -> 51,533; site ids unique, read-back identical; row counts match the status table).
  Old shards in `$WORK/benchmarking/trash/lidr_stdmetrics_r*_shards_20261130`. Loading r100 went from ~15 min to < 1 s.
  `05_lidr_metrics.py` now buffers batch results and writes parts of ~5,000 rows (`--part-rows`); tested on 7 r15
  cookies in a scratch dir (parts of 4 and 3 rows with `--part-rows 3`).
- **Interactive results page** (user request): `scripts/baseline_eval/results/results.html`, built by
  `12_results_html.py` (also run by `07_unified_summary.py`). One 2.5 MB file, no external resources: light / full
  views, class-set toggle (full), model toggles, one row per task (blm_aim / ofo_trees group R² underneath); a click
  expands the per-target table (sortable, target filter, min n_test, metric selector, mean / median / q10-q90 footer).
  The full view's blm_aim / ofo_trees mix old and new targets until the full probes are rerun.
  Each expanded task also has a distribution chart (per-target dots, IQR box + median, mean diamond; one panel per
  target group; follows the metric / filters; hover for target names).

- Docstrings and comments (user request): every function in `src/eagle_bench`, `src/eagle_als` (incl. `coreg`) and
  `scripts/` (baseline_eval, litePT, naip, 3dep) now has a docstring, and calls into other modules carry a comment on what
  they return. No behaviour change (checked: ASTs identical apart from docstrings, except one split line in
  `04_embed_forpt.py`). The `naip_clay.py` module docstring named two functions that do not exist; fixed. Rule added to AGENTS.md.
- lidR light probes with blm_aim r22.9 (24782604/05) finished 03:26; results committed by the user (afe3162). No rerun
  needed. Filled the blm_aim lidR cells (mean r2 over the 8 targets: lidR 0.114, +terrain 0.210). Also in afe3162: `forpt+loc` is
  partial (13 classification/occurrence tasks, no blm_aim / ofo_trees; the 24782442 rerun was cancelled 2026-11-29).

### 2026-11-29 (NCSA Delta)

- **Light probes done in interactive job 24782747** (1 h, 8 CPUs): AEF, NAIP, ForPT (all tasks, ~2-5 min each),
  location RFF (new `06_location_baseline.py --light`), lidR with/without terrain (all but blm_aim; ~25 min each, almost
  all of it reading the 25,240 r100 shards). Per-target report `11_per_target_report.py` -> `per_target.md` (user
  request). Results section updated. Batch copies 24782601-03 ran anyway (same results); lidR r22.9 24782437 done, 24782604/05 pending.

- `--light` probe added (user decision above): `eagle_bench.probes.evaluate(l2=...)` does one `linear_probe.fit`
  instead of `fit_select`; `07_unified_summary.py --light` writes `results/light/summary.md`. Full probes queued
  earlier (24782438-42) cancelled by the user; light probes submitted as 8-CPU / 1 h batch jobs (interactive jobs are
  hard to get): alphaearth_center 24782601, naip_clay 24782602, forpt 24782603, lidr_std_terrain 24782604 and
  lidr_std 24782605 (both after lidR r22.9 24782437).

- Job check (evening): alphaearth_center+loc and naip_clay+loc done and committed; forpt+loc failed at blm_aim (no ForPT
  r22.9 dir; partial csv left uncommitted); lidR r22.9 timed out (submitted with -t 00:30:00), so its 4 dependent probes
  could never start (DependencyNeverSatisfied) and were cancelled. Resubmitted: ForPT r22.9 24782376, lidR 24782437,
  lidR probes 24782438-41, forpt+loc 24782442. User asked why probes are slow (expected seconds per task). Cost per --with-location run: ~28 task x
  class-set scenarios x 3 probes x (3 folds x 8 l2 + refit) = ~2,100 full-batch L-BFGS fits (up to 500 iterations,
  tol 1e-6), and the tasks are larger than a few hundred rows: satbird 34k train x 1.2k features x 587 species, bbs
  6.4k x 353, vegbench 6.2k x 73 classes. Not profiled yet (needs a compute node); options in the reply of this date.

- Old OFO table `datasets/OFO_trees/plots_w_als.*` deleted by the user; OFO source recorded (Zenodo 22731179, 2026-09-14).

- OFO rebuilt with one 30 m disc per plot (user decision): `data_cleaning/ofo/01_build_plots.py`, `02_export.py`,
  `targets.yaml` -> `datasets/OFO_trees_eval/` (109 plots, train 86 / test 23; 22 test plots per target). Filters:
  287 -> 279 stem-mapped -> 142 disc fits -> 134 3DEP -> 116 gap <= 3 -> 109 with a target (WADNR2023 has no live/dead).
  Fixes: PIRA (Monterey pine) was matched to the FIA "bayrumtree"; tanoak and other non-FIA codes classed by hand;
  3 DBH and 3 height errors. Registry `exclude_path` (new, `eagle_als.registry.eval_sites`) keeps all 287 plots out of
  pre-training. Check run (not kept): AEF centre mean R2 0.389 (basal_area 0.46, size_density 0.25, height 0.52);
  lidR r30 0.359 (0.27, 0.32, top height 0.81).

- **Jobs resubmitted smaller** (11:40): the first set (32-180 GB) sat for 4 h with reason None; free memory, not CPUs,
  is the bottleneck on the CPU partition (mixed nodes have 5-23 GB free). Now lidR 16 cores / 16 GB / 30 min; lidR and
  AEF probes 8 cores / 8 GB / 2-3 h; NAIP and ForPT 16 cores / 16 GB / 6 h. Still pending (None) after 10 min.
- **Gain beyond location implemented** (user request): `--with-location` in `02_linear_probe.py` fits location alone
  (the same 192 RFF features as `location_rff`), the features alone and both, on the rows that have the features;
  the concatenation scales each block by 1/sqrt(width) after standardization (equivalent to an l2 of l2 x width per
  block; reasoning in the script's docstring); 95% intervals from a paired cluster bootstrap over 0.25-degree test
  cells (500 replicates, probes not refitted). `eagle_als.linear_probe` got an optional `col_weight` (default off,
  so the pre-training probes are unchanged). Checked on synthetic data: bootstrap metrics with unit weights equal
  sklearn's; a 0.5 column weight at l2 = 1 equals l2 = 4. SatCLIP is not run with location (it is itself a function
  of location). Jobs: see next steps 1 / 1b. Also fixed: the lidR sbatch had lost its `#SBATCH` lines in the
  header rewrite earlier today.
- **lidR stdmetrics complete** at the task radii: job 24526193 finished 2026-11-25 14:08 (r100: 50,215 cookies in
  1 h 20 min, 11 cookies/s, 64 workers x batch 2), no failed batches. Rows: r15 875, r30 6,061, r50 24,171, r100
  51,533 (the same r15/r30/r100 cookies as ForPT). Every task has a row for each cached cookie except blm_aim (r22.9,
  not run).
- **Unintended run 24730284 (2026-11-28, ~30 CPU-h):** the sbatch was submitted without arguments, and the script's
  default was then a fixed 50 m disc for every site, so it wrote 50 m metrics for 57,553 sites of the 15/30/100 m tasks
  into `r50/` (shards `part_02426`-`part_08224`). They were moved to `$WORK/benchmarking/trash/lidr_r50_fixed50_job24730284`
  (deleting was blocked for the agent; the user can `rm -r` it). Checked: none of those sites is in a 50 m table.
  `r50/` still has ~8,900 rows of BLM AIM sites from when its radius was 50 m; the probe does not read them.
- **`scripts/baseline_eval/README.md` rewritten:** benchmark design, task table with links to each dataset's README,
  one description per baseline feature set, the run table, results; the Bridges-2 hand-off, the receiving-agent
  checks and other completed or stale sections removed. Butterflies has no dataset README yet (BBS: `datasets/BBS_eval/README.md`).
- **To stop this recurring:** `--radius-m` now defaults to `task` in `05_lidr_metrics.py` and `04_embed_forpt.py`;
  `lidr_metrics_delta.sbatch` has the full-run settings as defaults (`--radius-m task --workers 64 --batch 2`) and its
  header says where completion is reported; `scripts/baseline_eval/README.md` has a table of each step's normal command,
  output and "finished when" check.

### 2026-11-29 (NCSA Delta)

- Proposal: OFO features on the whole plot footprint (superseded 2026-12-21 by one inscribed disc per plot).

### 2026-11-28 (NCSA Delta)

- User's OFO target list: live, snag, conifer and hardwood basal area; mean tree size (QMD); large-tree density
  (DBH > 75 cm); top height; live tree density. Disc packing (non-overlapping discs fully inside the plot polygon,
  1 m tolerance, centre disc first; scratchpad `ofo_pack.py`), lidar-matched stem-mapped plots with DBH:
  r25 113 plots / 189 discs (test 24 / 31), r30 108 plots / 152 discs (test 24 / 30). Eshom2020, Cambria2021 and
  NEON2023 (0.04-0.08 ha) fit no disc; VP2022/TNC2023 (0.29 ha, 30.4 m radius) give one each; STEF2018 8 plots give
  53 (r25) / 30 (r30). Top height: 96 plots / 113 discs at r30 (no heights in Cambria, WADNR, STEF, CRBLDG, MNPK, SJGEO).

- OFO raw GeoPackages copied by the user to `datasets/raw/OFO_trees` (v5: 287 plots, 64,295 trees; plot polygons, tree
  points). Trees are stem-mapped in 278 of 287 plots (>= 90% unique coordinates); OHDS2024 is not (~29% unique).
  A 50 m disc at the plot centre is >= 95% inside the plot polygon for 41 of 287 plots, 24 of the 197 lidar-matched ones,
  of which 7 are FOCAL2020 (no DBH): 17 matched plots usable for DBH metrics at 50 m. Most plots are 0.04-0.3 ha
  (11-31 m radius), so 50 m does not fit them.

- **BLM AIM ingestion rebuilt** as numbered scripts (`data_cleaning/blm_aim/01_download.py` ... `04_export.py`, README
  with terms and decisions). Raw geodatabase re-downloaded from the BLM hub to `$WORK/datasets_raw/blm_aim`
  (symlink `datasets/raw/blm_aim`): it now has 24,024 visits incl. 2025; the 9,233 old rows are identical (values,
  coordinates, product, als_site_id, split). New table `datasets/BLM_AIM_eval/blm_aim_eval.parquet` (9,911 rows, 4,962
  train / 4,949 test, 5,046 PSUs), registry gets id `PrimaryKey`, radius 22.9, `targets` CSV. `tasks.py` lost the
  BLM special cases (target list, on-the-fly `als_site_id`); regression tasks take targets (and optional groups) from
  the registry; `probes`, `02_linear_probe.py` and `07_unified_summary.py` report per-group mean R2 and per-target R2.
  The old `datasets/BLM_AIM/BLM_AIM_plots.gpkg` is removed. Feature extraction and probes for blm_aim not rerun yet.

- Reviewed the OFO trees ingestion (`data_cleaning/ofo/create_ofo_eval_task.ipynb`, `datasets/OFO_trees/plots_w_als.parquet`);
  problems listed under Known data issues, target options in the open question. No data changed.

### 2026-11-25 (NCSA Delta)

- **lidR terrain fix:** `terra::terrain` errors on very small DTMs (`too few values for writing: 16 < 64`) and the error
  was outside the `tryCatch`, killing the batch and with it the whole run. Now any terrain error gives NA terrain
  columns, and `05_lidr_metrics.py` logs and skips a failed batch instead of aborting (retried on the next run). The
  remaining 58 r30 cookies, including the failing batch, ran on the interactive node. Two more bugs found on the way:
  batches whose cookies all had empty discs wrote 0-column parquet files that broke the resume scan (resubmission
  24522566 died in 31 s; now no file is written), and the next shard index was the file count, which after an
  interrupted run (gaps) overwrote two existing r30 shards; their cookies were recomputed, now max index + 1. r30 has
  6,061 rows, the same cookies as ForPT r30. r50 + r100 running in Slurm 24522657.
- **ForPT probe done** (all 15 tasks, both class scenarios); results in the comparison table. It crashed at the end
  writing `summary.md` (`tabulate` is missing in `envs/litept-gpu`); the CSVs were complete, `summary.md` and the
  unified summary were written afterwards with `envs/eagle-bench`.
- **lidR r50 done** (24,255 cookies in ~6 min); **r100 OOM-killed** after 1,320 cookies (job 24522657, 92 workers x
  batches of 10 cookies of up to ~1M points in 180 GB). Resubmitted as 24526193 with `--workers 64 --batch 2`
  (~1.5-2 h expected).

### 2026-11-24 (NCSA Delta, status check)

- **Torch-probe reruns done** (2026-11-12, 07:45-08:37): AlphaEarth centre, location RFF, SatCLIP L10/L40; results
  table above (results files committed 2026-11-24). Logs `$WORK/benchmarking/logs/probe_*.log`.
- **ForPT embeddings done** at all task radii: job 23829140 (r15/30/50, 58 min, ~7.7 cookies/s) and 23829141 (r100,
  6.4 h, ~2.25 cookies/s). 131 cookies failed with an empty disc (`zero-size array`; 7 r15, 38 r30, 84 r50, 2 r100),
  as expected from the edge-site QC; they count as `n_no_embedding`.
- **lidR job 23829139 failed** after 2 min (it waited ~a day in the queue, ran 2026-11-13 13:35): r15 done, r30 stopped
  on `[terrain] too few values for writing` in `lidr_metrics.R`; one failed batch kills the whole run.

### 2026-11-12 (NCSA Delta)

- **ForPT and lidR full runs submitted at the task radii (capped at 100 m).** lidR on 100 m discs costs ~7 core-s per
  cookie vs ~1.2 at 50 m (smoke test of 40 cookies per radius), so ~125 core-h in all: one 96-core job, 3 h limit.
  ForPT on two A100s: r15/30/50 (~32k cookies, 4 h limit) and r100 (~54k cookies, 16 h limit); at most 20 GPU-h.

- **Torch-probe reruns** of AlphaEarth centre, location RFF and SatCLIP L10/L40 started (AEF points copied from
  CyVerse by the user; SatCLIP in its own pixi env `envs/satclip`, checkpoints in `$WORK/benchmarking/satclip_weights`).
- **Speed tests:** ForPT on one A100 ~5.5 cookies/s, GPU busy ~47% (CPU preprocessing limits it) -> ~4-5 GPU-h for
  82k cookies. lidR stdmetrics ~1.4 s/cookie in R single-threaded; batches in parallel (`05_lidr_metrics.py
  --workers 28`) give 14 cookies/s, ~1.6 h for all cookies.
- **Cookie coverage QC** (`10_cookie_qc.py`), see Known data issues. Found because 9 of the first 1,500 ForPT cookies
  had no point in the disc (points only 87-100 m to the north of the site).
- **Clay NAIP fetch and probe**, all tasks: 32,593 files (253 GB streamed, nothing stored) in 14 min at ~40 files/s,
  0 failed; probe 40 min on 32 CPUs (torch). NLCD 0.606 vs 0.631 with the old sklearn probe and 0.636 in the Mac trial.
- **Lidar eval cache done** in `$WORK/benchmarking/als_cache`: 86,150 sites -> 82,160 cookies, 3,892 empty, 98 too
  few points, 0 errors (the 46 sites rejected for a 3-4 km elevation range were noise; all fetched after the filter
  fix). ~11 cookies/s with 64 workers on 32 CPUs (1.1/s on CyVerse), ~650 GB.
- **PDAL thread oversubscription:** `readers.ept` sizes its thread pool from the node's 128 hardware threads (load 517,
  rate 11 -> 7 cookies/s). `EAGLE_PDAL_THREADS` (set to 4 by `run_lidar_cache.sh`) fixes it.

### 2026-11-11

- Clay NAIP chosen; code written and validated (radius 0 = containing chip; 40 random points at 100/250 m: coverage
  1.00). NLCD-only trial on the Mac: bal. acc. 0.636 (AlphaEarth 0.751). Download from the Mac was network-capped
  (~1.3 files/s), so the full run moved to a cluster.

### 2026-11-10

- AlphaEarth centre pixel extracted through Earth Engine for all tasks (~7 min for 95k points; the COG route would read  
~1 TB) and probed with the old sklearn probe. Re-extracted after SatBird changed to the USA winter task.
- ForPT embedder written and smoke-tested; lidR stdmetrics pipeline trialled on 20 cookies (56 stdmetrics + 7 terrain  
columns; heights < 0 clamped to 0).
- Lidar cache started on CyVerse (~1.1 cookies/s); moved to Delta on 2026-11-12.
