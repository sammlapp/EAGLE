# CLAUDE.md: session handoff

Read `AGENTS.md` (repo rules) and `README.md` (project) first. The project has two workstreams, each with a
local working doc that holds its status, decisions, results, next steps and the user's feedback. **Read the
doc for the workstream you are on at the start (check it for new user feedback), and update it before you
finish**: status table, results, ticked/removed next steps, a dated log line. Stale notes are worse than none.

| workstream | machine | working doc | operational notes |
|---|---|---|---|
| **Pre-training** the LitePT-S encoder (SSL on streamed 3DEP) | PSC Bridges-2 (H100) | `training_working_doc.md` | "Pre-training (Bridges-2)" below; `README.md` (running, monitoring) |
| **Baseline benchmark** (frozen features + linear probe on 15 tasks) | NCSA Delta (was CyVerse) | `benchmarking_working_doc.md` | the rest of this file |

Both share the evaluation datasets (`datasets/registry.yaml`), the eval-site exclusion, the cookie code
(`eagle_als.fetch`/`cache`) and the linear probe (`eagle_als.linear_probe`). A change to any of these affects
both: note it in both docs. (The claude.ai working-notes artifact is retired as of 2026-11-12.)

## Conventions

- Commit regularly with descriptive messages (user's git identity is set in the repo config); pull before
  starting (`git pull --rebase`): the user pushes dataset changes in parallel.
- **Slurm job log (user, 2026-12-21):** every Slurm job must write a human-interpretable entry to `SLURM_JOB_LOG.md` (repo
  root; one per cluster, not in git): what it was for, how it ended, what it accomplished (counts, scores), where the
  outputs are. Batch scripts do this with `source scripts/slurm/job_log.sh "<purpose>" "$@"` right after the `cd` to the
  repo, plus `job_log_keep '<regex>' [n]` (stdout lines to copy), `job_note "<text>"` and `job_log_output <path>`; do
  the same in new scripts and in `sbatch --wrap` jobs (usage in the header of `job_log.sh`). Write entries for someone who
  has not seen the job: plain sentences and totals, not raw logs.
  At the start of a session run `bash scripts/slurm/recent_jobs.sh [days] [entries]`: running and finished jobs, jobs that
  left no entry (e.g. killed), newest entries.
- Append a `PROMPT_ACTION_LOG.md` entry after meaningful changes; keep the working doc and this file up to date.

## Pre-training (Bridges-2)

- `$EAGLE_SCRATCH = /ocean/projects/bio260075p/sammlapp/eagle` (runs, logs, eval cookie caches). /ocean is not
  mounted on Delta, so run state can only be checked on Bridges-2.
- Env: `source scripts/litePT/env.sh` (pixi env `envs/litept-gpu`, installed on /ocean; see the working doc).
- Submit / resume: `sbatch scripts/litePT/slurm/pretrain.sbatch run_name=<name> [key=value ...]`; resubmitting the
  same `run_name` resumes. Settings go as arguments, not environment variables. Config:
  `scripts/litePT/configs/ssl_litept_s.py`.
- Monitor: TensorBoard on `$EAGLE_SCRATCH/runs`, `scripts/litePT/TENSORBOARD.md`; judge runs on the `eval/*`
  probes and `eval/embed/*`, not the loss. Score old checkpoints with `scripts/litePT/eval_checkpoints.py`.
- Eval caches for in-training tasks: `scripts/litePT/build_eval_caches.py` (rerun when an eval table changes).
- GPU runs over 30 GPU-h need the user's go-ahead (AGENTS.md); the user usually submits the full runs.

## Benchmark conventions

- User notes and feedback: `benchmarking_working_doc.md`.
- Large data never goes in git. Persistent cache: `$BENCH = /home/jovyan/data-store/data/iplant/home/shared/esiil/als/benchmarking`
  (iRODS FUSE mount: fine for large sequential files, slow for many small reads).
- Downloaded weights: always `torch.load(..., weights_only=True)`.
- Prefer the established open-source implementation (e.g. the official ForPT / SatCLIP code, installed or cloned
  outside the repo, e.g. `/home/jovyan/external/`) over custom re-implementations: it is more reproducible and
  scientifically defensible. Re-implement only when the package cannot be used, and say why. (User policy,
  2026-11-11; this replaces an earlier "downloaded code is read only, never executed" rule.)

## Machine: NCSA Delta (from 2026-11-12)

- Interactive Slurm jobs (e.g. 8 h, 32 CPUs, CPU partition, ~250 GB RAM). Everything dies at the job's end time
  (`scontrol show job $SLURM_JOB_ID | grep EndTime`), so long runs use `--max-hours` and are resumed in the next job.
- Probes and other batch CPU work: in the interactive job when it is free (user, 2026-11-12), else
  `sbatch scripts/baseline_eval/probe_delta.sbatch <02_linear_probe.py args>` (account `bjud-delta-cpu`, partition `cpu`,
  16 cores x 4 h = 64 CPU-h max by default). AGENTS.md compute policy:
  ask the user before a job over 300 CPU-h or 30 GPU-h, or when a partition's credits are 80% used (`accounts`).
- `$WORK = /work/hdd/bjud/sammlapp` (1.5 TB project quota) holds the cache: `$WORK/benchmarking` plays the role of `$BENCH`.
- pixi: `~/.pixi/bin/pixi` (installed by the user). Envs `envs/eagle-bench`, `envs/lidr`, `envs/litept-gpu` (13 GB; GPU env needs
  `CONDA_OVERRIDE_CUDA=12.6` for `pixi install`/`pixi run` on CPU nodes). Older fallback, no longer used: a conda prefix built from the `miniforge3-python` module (`module load` does not set PATH in agent shells; use
  `/sw/rh9.4/python/miniforge3/bin/mamba` directly):
  `CONDA_PKGS_DIRS=$WORK/conda_pkgs mamba create -p $WORK/envs/eagle-bench -c conda-forge --override-channels python=3.12 "python-pdal>=3.5,<4" pdal gdal rasterio pyproj shapely geopandas pandas pyarrow numpy scipy scikit-learn joblib tabulate pyyaml`.
  Unactivated use needs `PROJ_DATA=$WORK/envs/eagle-bench/share/proj` (the run script sets it). The PDAL HDF-plugin load
  errors at import are harmless.

## Machine (CyVerse JupyterHub)

- **4 CPUs** (cgroup quota; `nproc` misleadingly says 128): pass `--n-jobs 4` / `--workers` accordingly.
- GPU: NVIDIA A16, 15 GB. No flash-attn (LitePT falls back to SDPA; memory-hungry, keep ~200k points per pass).
- Environments (uv venvs, outside the repo; `$HOME` is not on the data store, so they may need rebuilding):
  - `/home/jovyan/envs/eagle-bench` (CPU): rasterio, pyproj, geopandas, scikit-learn, tabulate, earthengine-api.
    Rebuild: `uv venv -p 3.12 <dir> && uv pip install rasterio pyproj geopandas pandas pyarrow scikit-learn scipy joblib tabulate pyyaml earthengine-api`
  - `/home/jovyan/envs/eagle-gpu` (GPU): torch 2.8.0+cu126, torch-scatter (PyG wheel for torch 2.8.0+cu126),
    spconv-cu126, timm, addict + the CPU stack. Install torch **from the cu126 index last**, other packages can
    silently upgrade it (torch-scatter then segfaults). Pinned list: `/home/jovyan/envs/eagle-gpu.freeze.txt`.
  - pixi (installed by the user at `~/.pixi/bin/pixi`): `envs/eagle-bench` (CPU + PDAL, used for cookie fetching and
    lidar metrics) and `envs/lidr` (R 4.4 + lidR 4.3.3, arrow, terra; linux-64 only). Always go through
    `pixi run --manifest-path ...` (activation sets PROJ_DATA/GDAL_DATA).
- Run everything from the repo root with `PYTHONPATH=src`.
- Earth Engine: project `eagle-lidar`, credentials in `~/.config/earthengine/credentials` (on Delta too, since 2026-11-30)
  (re-auth: `earthengine authenticate --auth_mode=notebook`, user does it in a terminal).

## Status (update this table)

| step | state | how to resume / next |
|---|---|---|
| AlphaEarth, centre pixel, all tasks | **done** 2026-11-10 (torch probe rerun 2026-11-12) | `results/alphaearth_center/`; embeddings `$WORK/benchmarking/features/alphaearth` (features dir, below) |
| AlphaEarth after SatBird → `satbird_winter_occupancy` | re-extracted (18,379 new points); probes rerun | check `results/alphaearth_center/summary.md` has `satbird_winter_occupancy` |
| Lidar site table | **done**: 86,150 unique sites in `$BENCH/als_cache/sites.parquet` | rerun `scripts/baseline_eval/03_lidar_sites.py` when a dataset changes |
| Lidar cookie cache (Delta) | **done** 2026-11-12 04:43 CST in `$WORK/benchmarking/als_cache`: 82,160 ok, 3,892 empty, 98 too few points, 0 errors (the 46 noise-rejected sites were refetched with the fixed noise filter) | rerun `run_lidar_cache.sh` (BENCH=$WORK/benchmarking) only when the site table changes |
| Lidar cookie cache (CyVerse) | started 2026-11-10 in tmux `als_cache` on CyVerse (~1.1 cookies/s); state unknown from Delta | separate copy under the CyVerse `$BENCH`; large-data work now on Delta/Bridges-2 (AGENTS.md) |
| ForPT embedder | **done** 2026-11-12 at the task radii capped at 100 m: jobs 23829140 (r15/30/50, 58 min) and 23829141 (r100, 6.4 h); rows r15 875, r30 6,061, r50 25,227, r100 51,533; 131 empty-disc cookies failed (expected, edge sites) | output `$WORK/benchmarking/features/forpt/r<R>_z`; logs `$WORK/benchmarking/logs/forpt-embed-<job>.out`; rerun `sbatch -p gpuA100x4 -t 16:00:00 scripts/baseline_eval/embed_forpt_delta.sbatch` (task radii by default) only if the cache changes |
| ForPT probes | **done** 2026-11-25 (torch probe on the interactive A100, env `envs/litept-gpu`, which now has `tabulate` (user, 2026-11-29), so probes can run on a GPU node) | `scripts/baseline_eval/results/forpt/`; log `$WORK/benchmarking/logs/probe_forpt.log`; comparison in the working doc |
| lidR stdmetrics (+terrain) | **done** 2026-11-25 at the task radii (job 24526193; r15 875, r30 6,061, r50 24,171, r100 51,533 rows); blm_aim r22.9 done 2026-11-29 (24782437). Shards merged to one file per radius 2026-11-30 (`13_compact_shards.py`; new runs write ~5,000-row parts). Accidental argument-less job 24730284 (fixed 50 m for every site) quarantined in `$WORK/benchmarking/trash/`; `--footprint task` (then `--radius-m task`) is the default | probe: `02_linear_probe.py --features lidr_std_terrain` (leaves out intensity `^i`, `^n$`, `^area$`: decision 2026-11-29) and `--features lidr_std` (also without terrain); blm_aim: `sbatch scripts/baseline_eval/lidr_metrics_delta.sbatch --only r22.9`. Usage and completion checks per step: `scripts/baseline_eval/README.md` |
| Clay v1.5 NAIP embeddings | **done** 2026-11-12 on Delta: fetch (32,593 files / 253 GB streamed, 0 failed; 87,298/87,749 points with an embedding; pooled tables `$WORK/benchmarking/features/naip_clay/`) and probe with the torch linear probe (all 15 tasks, 40 min on 32 CPUs) | `results/naip_clay/summary.md`; results table in the working doc |
| Linear probe = torch (2026-11-12) | **all probes use `eagle_als.linear_probe`** (one `nn.Linear`, full-batch L-BFGS, class-balanced, l2 from 1e2..1e-5 by 3-fold CV). Reruns **done** 2026-11-12 on Delta for alphaearth_center, location_rff, satclip_l10/l40 (logs `$WORK/benchmarking/logs/probe_*.log`) and naip_clay; comparison table in the working doc | lidR still to probe |
| Coarser NLCD tasks (`nlcd_level1`, `nlcd_forest`) | **light- and full-probed** 2026-12-21 (light: all feature sets, +loc; full: all but lidR): same points and features as `nlcd` (NAIP table via `meta["features_of"]`) | full probes of a few tasks for all models: `sbatch scripts/baseline_eval/full_task_delta.sbatch <task> ...`; results in the working doc |
| BLM AIM eval table | **rebuilt** 2026-11-28: `data_cleaning/blm_aim/01..04`, 9,911 rows (+678 from 2025), radius 22.9 m, 8 targets in 3 groups (`targets.yaml`), raw gdb at `$WORK/datasets_raw/blm_aim` | features for the new rows / new radius and the blm_aim probes not rerun (working doc, next step 0) |
| Gain beyond location (`--with-location`) | alphaearth_center, naip_clay **done** 2026-11-29 (committed); forpt and lidR full probes cancelled (user: light probes until data are final). ForPT r22.9 embeddings done (24782376) | logs `$WORK/benchmarking/logs/eagle-probe-<job>.out`; results `scripts/baseline_eval/results/<model>[+loc]/` (`gains.md`); commit them and add the gains table to the working doc |
| OFO trees eval table | **rebuilt** 2026-12-21: 166 plots, one disc per plot of 11-30 m (`radius_col`), 7 targets in 4 groups; features and light probes (+loc) **done** | full probes not rerun |
| Light probes (`--light`) | **done** 2026-11-29 in interactive job 24782747 for alphaearth_center, naip_clay, forpt, lidr_std(_terrain) (all tasks but blm_aim) and location_rff (`06_location_baseline.py --light`); logs `$WORK/benchmarking/logs/light_<model>_i.log` | `results/light/summary.md`, `results/light/per_target.md` (per-target spread, `11_per_target_report.py`, also run by `07_unified_summary.py`); lidR light incl. blm_aim r22.9 done (24782604/05, committed afe3162): light table complete |
| SatBird summer (`satbird_summer`) | registered 2026-11-30 (benchmark only, no in-training eval task); features **done** for all 5 sets (last job 2026-12-02); light probes (+loc, SatCLIP) **done** 2026-12-21 (job 25546717) | full probes not run |
| SatCLIP light probes | **done** 2026-12-21: `08_satclip_probe.py --light`, L10 and L40 on the 20 light tasks; part of `light_task_delta.sbatch` | `results/light/satclip_l10`, `satclip_l40`; no +loc (it is a function of the coordinates) |
| k-NN location baseline (`location_knn1`, `location_knn10`) | **done** 2026-12-21, light and full, all 21 tasks: `06_location_baseline.py --knn K` (lat, lon, elevation; no training) | new or moved locations: run `17_extract_elevation_ee.py --project eagle-lidar` before the probes (also before `light_task_delta.sbatch` / `full_task_delta.sbatch`) |
| Light gain beyond location (`--light --with-location`) | **done** 2026-11-30 (interactive GPU job 24805434) for all 5 feature sets, all 15 tasks; results.html "Gain over location" mode | `results/light/<model>+loc/gains.md`; logs `$WORK/benchmarking/logs/light_loc_<model>_i.log`; ~2-3 min per feature set on the A100 |
| Light l2 per task | **done** 2026-12-17: `scripts/baseline_eval/light_l2.yaml` (ofo_trees 10, neon_vst 1, pnw_cms 1; tuned by `14_tune_light_l2.py`); ofo_trees light probes rerun | one task: probe under `--model <m>__tmp --tasks <task>`, then `16_splice_task_results.py --light --src <m>__tmp --dst <m>` |

| BBS eval table | **rebuilt** 2026-12-22 from the raw 2026 release with scripts `data_cleaning/bbs/00..03` and the corrected 3DEP years: 2,813 routes (1,400 / 1,413), 445 species; one row per route since 2026-12-01 | features not updated (47 new routes, changed products and survey years), so all `bbs_occurrence` scores, light and full, are from the old table. No probes until the lidar matching of all datasets is redone on the refreshed 3DEP registry (user, 2026-12-22) |
| NEON vegetation structure (`neon_vst`) | **registered + light-probed** 2026-12-17 (branch `neon-vst`): 1,582 units of 20 x 20 m, 11 targets (small-stem density log only since 2026-12-21; light probes 8970483), 3DEP fallback past empty discs (2026-12-21: 100 units moved, lidar features for 1,578 of 1,582; light probes 25548450 committed), split by site, 20 m square footprint (r11.3 disc before 2026-12-21); all 5 feature sets + location; light l2 = 1. AOP cookies fetched (job 25436493 + retry 2026-12-18: 2,045/2,048 ok, 3 empty) -> `$WORK/benchmarking/aop_cache`; no AOP features or probes yet | `data_cleaning/neon_vst/README.md` (run order, completed steps and decisions); open decisions and next steps in the working doc (00) |
| PNW CMS plots (`pnw_cms`, RDS-2020-0026) | **registered** 2026-12-21: 1,578 plots (3DEP + NOAA lidar), own radius (11.3-17.9 m), 11 measured targets, StJoe dropped; features and light probes (+loc) **done** | second task `pnw_cms_species` (dominant species, >= 60% of live basal area; 1,175 plots): light and full probes 2026-12-21. `pnw_cms` full probes not run |
| Plot footprints (`eagle_als.footprint`) | **code done** 2026-12-21: shape, size and angle per row from the registry (`radius` / `radius_col`, or `shape: square` with `side` / `side_col`, `rotation_col`); strings `r11.3`, `s20`, `s30a-8.9`, feature folders `r11.3/`, `s20/`. `neon_vst` = s20, `nlcd` = s30 (Albers pixel); features 25554751, 25554752, 25554834, light probes 25554835, full nlcd probes 25554836 | check the jobs, commit results, then remove the superseded disc rows (working doc, first next step) |
| NOAA Digital Coast lidar source | **added** 2026-12-17: registry `datasets/NOAA_digital_coast/` (845 EPTs; `src/streaming/noaa/fetch_noaa_metadata.py`), opt-in `match_3dep(..., sources=("AWS", "NOAA"))`, `eagle_als.fetch` reads `NOAA_DC_*` (own CRS, drops 40-45); 3DEP behaviour unchanged | source differences: `data_cleaning/LIDAR_SOURCES.md` |
| 3DEP registry refresh | **to do** (noted 2026-12-17): lags the bucket by 25 products | benchmarking working doc next step 0000 |
| Random forest / gradient boosting probe | not started (user wants linear + RF for the lidR metrics) | add to `eagle_bench/probes.py` |
| AlphaEarth geography / leakage diagnostics | **deferred** (user, 2026-11-29); plan in working doc | - |

## Pipeline (scripts/baseline_eval/)

1. `01_extract_aef_ee.py --project eagle-lidar` → `<features>/alphaearth/part_<task>_<n>.parquet` (resumable).
   (`01_extract_aef.py` = COG route, ~1 TB; only used for NLCD validation.)
2. `02_linear_probe.py` → `results/<model>/{summary.csv,per_target.csv,summary.md}`. It rewrites the summary with
   only the tasks it runs: always run all tasks for a model. AEF: `--points ... --pooling center`; cookie-keyed
   features: `--embeddings <dir>`. While data change use `--light` (one fit, l2 = 1e-2, min_count 1, no location;
   writes `results/light/`; combines with `--with-location` -> `results/light/<model>+loc/`); the full probe is for final numbers (user, 2026-11-29). Every run also writes `per_target.md`
   (per-target metrics; distribution + best/worst classes for many-class tasks; user requirement 2026-11-29).
   Dataset overview page (maps, splits, class / species / target distributions per task): `15_datasets_html.py` ->
   `datasets/overview.html`; rerun and commit it when a dataset changes.
   `07_unified_summary.py` also rebuilds `results/results.html` (`12_results_html.py`): interactive, self-contained
   page, task scores expandable into per-target results (user request 2026-11-30). Commit it with the results.
3. `03_lidar_sites.py` → site table for the shared cookie cache (priority order: small tasks first, SatBird last).
4. `04_embed_forpt.py` → `<features>/forpt/r<radius>_<z|hag>/part_*.parquet` (1008-d, resumable).

**Feature storage (2026-11-30):** every derived feature set is in one directory, `<features>` = `$WORK/benchmarking/features`
on Delta (repo symlink `datasets/raw/features`): `alphaearth/`, `naip_clay/<task>.parquet`, `forpt/<footprint>_z/`,
`lidr_stdmetrics/<footprint>/`, `satclip/*.ckpt`. Probe by name: `02_linear_probe.py --features <alphaearth_center|naip_clay|forpt|
lidr_std_terrain|lidr_std>`, `08_satclip_probe.py --model satclip_l10`; the directory comes from `--features-dir`, else
`$EAGLE_FEATURES`, else `datasets/raw/features` (`src/eagle_bench/feature_sets.py`). Copying that one directory (1.6 GB)
is enough to run the probes elsewhere (`scripts/baseline_eval/README.md`, "Feature storage").

## Runbook: Clay NAIP embeddings (run on a machine with a fast link to AWS us-west-2, e.g. CyVerse)

What it does: for each eval point, averages the Clay v1.5 NAIP chip embeddings (1024-d; chips are 256 m, or ~154 m for 60 cm NAIP) over a disc of the task's radius, using the NAIP year nearest to the survey year. Each 3.6 MB source file
is downloaded, pooled and dropped: **no tiles or chips are stored** (user requirement), only the pooled embedding per point. Code: `src/eagle_bench/naip_clay.py`, `scripts/baseline_eval/09_fetch_naip_clay.py`; background and checks in the working doc.

1. `git pull --rebase`. Check the user's feedback in `benchmarking_working_doc.md`.
2. Radii: set `radius:` (metres) for every table in `datasets/registry.yaml`. (`side:` for square plots). Blank ones fall back to 50 m with a printed notice: ask the user for the real values before the full run rather than inventing them. Radii below ~150 m return the chip under the point. Optional override: `--radii file.yaml` with `{task or table: metres}`.
3. Env: the CPU env `/home/jovyan/envs/eagle-bench` is enough (needs pandas, pyarrow, shapely (comes with geopandas), scipy, pyyaml). No GPU, no PDAL, no Earth Engine. Do not run it inside the tmux session that fills the lidar cache if the CPUs are saturated; the work is network-bound, but the parsing needs a core or two.
4. Dry run (about 5 min incl. the index build, ~100 files): `PYTHONPATH=src python scripts/baseline_eval/09_fetch_naip_clay.py --out $BENCH/naip_clay_test --max-points 100 --workers 16`. Expect `0 points touch no cell`, median coverage 1.00 and `|NAIP year - target|` median 0-1 for every task. Then `rm -r $BENCH/naip_clay_test`.
5. Measure the rate from the dry run (files/s). From the user's Mac it was ~1.3 files/s regardless of threads (network cap). The full run is 30-45k files (230-350 GB, depends on the radii; the plan line prints the exact count and GB), so decide whether it is acceptable and tell the user the estimate.
6. Full run in tmux (resumable, rerun the same command after any interruption; failed files are listed and retried on the next run):
   `tmux new -d -s naip_clay 'cd <repo> && PYTHONPATH=src python scripts/baseline_eval/09_fetch_naip_clay.py --out $BENCH/naip_clay --workers 16 2>&1 | tee -a $BENCH/naip_clay/fetch.log'`
   Progress: the log line `n/N files ... files/s` after every 400 files. First run builds `naip_index.parquet` (3 min, lists the bucket anonymously over HTTPS; no credentials needed). Increase `--workers` (32-64) if throughput scales.
7. When it finishes it writes `<features>/naip_clay/<task>.parquet` (`--pooled-out`; `<out>/pooled` with `--max-points`) for each task and prints points with an embedding, median coverage and year gap per task. Points in no NAIP-embedded cell (about 0.5%, e.g. outside CONUS) have NaN and count as `n_no_embedding` in the probe.
8. Probe (4 CPUs): `PYTHONPATH=src python scripts/baseline_eval/02_linear_probe.py --features naip_clay --n-jobs 4` (all tasks; writes `results/naip_clay/`).
9. Record: results table + the per-task radii and timings in the working doc, a `PROMPT_ACTION_LOG.md` entry, update the status table, commit (pooled tables are large data: do not commit them).
Changing a radius or adding points later only reads the files whose (point, radius) pairs are not in `partial/` yet; changing a radius of an already pooled task re-reads that task's files, because only sums for the old radius were kept.

## Known data issues

- **Noise points (classes 7/18) in cookies fetched before 2026-11-12.** The old PDAL filter
  `Classification![7:7],Classification![18:18]` dropped nothing (PDAL ORs ranges on the same dimension). Fixed 2026-11-12:
  `eagle_als.fetch.NOISE_FILTER` (`filters.expression`, also used by `eagle_als.coreg.data`). The Delta eval cache was
  fetched with the old filter except the 46 sites retried after the fix, so `05_lidr_metrics.py` and `eagle_bench/forpt.py`
  must keep dropping 7/18 downstream. `scripts/3dep/dataset.py` uses the same filter.
- **Sites at collection edges (accepted, documented; user 2026-11-12).** Matching (`eagle_als.match`) uses footprint
  polygons, which are coarser than the point clouds, so a site can get a cookie with points on one side only or none in
  the disc. `scripts/baseline_eval/10_cookie_qc.py` -> `$WORK/benchmarking/als_cache/qc_r50.parquet` (`low_points` =
  fewer than 50% of the 3DEP minimum: QL0/1 8, QL2 2, QL3/unknown 0.5 pulses/m2 x disc area; `cell_coverage` = share
  of 5 m cells with a point). 1,702 of 82,160 flagged (SatBird 3.2%, others <= 1.5%), 436 with an empty disc.
  Empty discs give no ForPT / lidR row (missing embedding in the probe, `n_no_embedding`); partly covered ones are
  kept. Open water is also flagged (few returns), so do not drop flagged cookies blindly.
- Open-water and some urban cookies have no ground points: terrain metrics are NaN there, and lidR `zentropy` is NA on
  flat cookies; the probe fills NaNs with the train median.
- Stat-ing many files on the iRODS mount is very slow: list cached cookies from the cache manifest, not `Path.exists()`.

## ForPT facts (from github.com/prs-eth/ForPT, cloned at /home/jovyan/external/ForPT)

- Teacher backbone loads into the vendored `litept.model.LitePT(in_channels=3, enc_mode=True, norm="ln",
  embedding="linear", mask_token=True)` with all 169 keys matching (prefix `module.teacher.backbone.`).
- Inputs: xyz only; CenterShift(apply_z=True); GridSample 0.05 m. Pooling as their `DefaultClassifierLinearProbeCat`:
  up-cast all stages, concat (1008-d), mean over points. Set `shuffle_orders=False` for reproducible embeddings.
- Speed (synthetic, A16, CPU busy): ~4-5 s per forward pass, mostly fixed CPU overhead, so cookies are packed
  into passes of ≤200k points. Re-measure on real cookies before estimating the full run.
- Domain gap to keep in mind: ForPT was pretrained on dense forest ALS/ULS/MLS at 5 cm; 3DEP is 2-30 pts/m².
