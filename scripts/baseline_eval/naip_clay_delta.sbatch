#!/bin/bash
# Clay v1.5 NAIP embeddings pooled per eval point (09_fetch_naip_clay.py) on an NCSA Delta CPU node. Network-bound
# (~40 files/s on Delta, 2026-11-12); only (point, radius) pairs not yet in $W/naip_clay/partial are read, so a rerun
# resumes. Extra args go to the script, e.g. --tasks satbird_summer_occupancy. Pooled tables -> features/naip_clay/.
#SBATCH --job-name=naip-clay
#SBATCH --account=bjud-delta-cpu
#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=48G
#SBATCH --time=03:00:00
#SBATCH --output=/work/hdd/bjud/sammlapp/benchmarking/logs/%x-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"
source scripts/slurm/job_log.sh "Pool Clay v1.5 NAIP embeddings per eval point" "$@"
job_log_keep '^\[naip\] pooled' 20
job_log_keep '^\[naip\] [0-9]+/[0-9]+ files' 1
W=/work/hdd/bjud/sammlapp/benchmarking
job_log_output "$W/features/naip_clay"
echo "[naip_delta] $(date) $(hostname) job $SLURM_JOB_ID: $*"
~/.pixi/bin/pixi run --manifest-path envs/eagle-bench/pixi.toml env PYTHONPATH=src \
    python scripts/baseline_eval/09_fetch_naip_clay.py --out "$W/naip_clay" --workers 32 "$@" 2>&1 | tee -a "$W/naip_clay/fetch.log"
echo "[naip_delta] $(date) done"
