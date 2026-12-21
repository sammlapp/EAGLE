#!/bin/bash
# NEON AOP lidar cookies (05_fetch_aop.py) for the selected NEON VST units on an NCSA Delta CPU node. Network-bound
# (~110 GB of 1 km tiles streamed for 2,048 discs, planned 2026-12-17); tiles are deleted after cropping. Resumable:
# --max-hours stops before the time limit, flights with a manifest record are skipped; just resubmit.
#   sbatch data_cleaning/neon_vst/fetch_aop_delta.sbatch
# Needs $NEON_API_KEY in the submitting environment (sbatch exports it). Log: $W/logs/aop-fetch-<job>.out.
# Result: eagle_als.cache.read_manifest($W/aop_cache).status.value_counts(). Cost: 16 CPUs x <= 8 h = 128 CPU-h.
#SBATCH --job-name=aop-fetch
#SBATCH --account=bjud-delta-cpu
#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=08:00:00
#SBATCH --output=/work/hdd/bjud/sammlapp/benchmarking/logs/%x-%j.out
set -euo pipefail
W=/work/hdd/bjud/sammlapp/benchmarking
cd "${SLURM_SUBMIT_DIR:-$HOME/EAGLE}"
source scripts/slurm/job_log.sh "Fetch NEON AOP lidar cookies for the NEON VST plots" "$@"
job_log_keep '^\[aop\] ([0-9]+ units|processed|--max-hours)'
job_log_output "$W/aop_cache"
echo "[aop_delta] $(date) start on $(hostname)"
~/.pixi/bin/pixi run --manifest-path envs/eagle-bench/pixi.toml env PYTHONPATH=src \
    python data_cleaning/neon_vst/05_fetch_aop.py --out "$W/aop_cache" --tmp "$W/aop_cache/tmp" --workers 8 \
    --max-hours 7.5 "$@" 2>&1 | grep --line-buffered -v "PDAL Error"
echo "[aop_delta] $(date) done"
