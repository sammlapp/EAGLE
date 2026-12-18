# NEON vegetation structure (in progress)

Ingestion of NEON DP1.10098.001 (vegetation structure) paired with 3DEP (AWS EPT) and NEON AOP lidar (DP1.30003.001).
See `PLANNING.md` for the product inventory, lidar coverage, probe results and the decision points (with the user's
answers).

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
4. `04_export.py` -> `datasets/NEON_vst_eval/` (eval table of the "3dep" rows, `targets.csv` from `targets.yaml`, site
   split, exclusion list, figures). Registry table / task `neon_vst` (radius 11.3 m = 400 m2).
5. 3DEP cookies into the shared eval cache (100 m discs around each unit centre):
   `cp $WORK/datasets_raw/neon_vst/derived/als_sites.parquet $WORK/benchmarking/als_cache/sites_neon_vst.parquet`
   `sbatch scripts/baseline_eval/lidar_cache_delta.sbatch --sites $WORK/benchmarking/als_cache/sites_neon_vst.parquet`
   (the later `--sites` overrides the global table; cached sites are skipped). Also rebuild the global table:
   `03_lidar_sites.py --out $WORK/benchmarking/als_cache/sites.parquet`.
6. Features: `lidr_metrics_delta.sbatch --radii 11.3`, `embed_forpt_delta.sbatch --radius-m task --radii 11.3`,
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
- Stem key: eventID x individualID x tempStemID. Cleaning rules (repeats, height outliers, zeros) are in the 02 docstring
  and `PLANNING.md`.
- A plotID has one fixed centroid across events, so 3DEP cookies are per plot (and product), not per event.
