#!/bin/bash
# Full probes (l2 by CV, class sets >= 20 and all) of one or a few small tasks for every model that has full results, spliced
# into results/ (16_splice_task_results.py); other tasks stay untouched. The full-probe version of light_task_delta.sbatch.
#   sbatch scripts/baseline_eval/full_task_delta.sbatch nlcd_level1 nlcd_forest
# The lidR sets are not included: they have no full results yet. PARALLEL probes run at once (default 3), one thread each.
# Then check and commit scripts/baseline_eval/results/. Budget: 4 cores x 2 h = 8 CPU-hours at most.
#SBATCH --job-name=full-task
#SBATCH --account=bjud-delta-cpu
#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=02:00:00
#SBATCH --output=/work/hdd/bjud/sammlapp/benchmarking/logs/%x-%j.out
set -euo pipefail
[ $# -gt 0 ] || { echo "usage: full_task_delta.sbatch <task> [<task> ...]"; exit 1; }
cd "${SLURM_SUBMIT_DIR:-$PWD}"
source scripts/slurm/job_log.sh "Run the full (CV) probes of the given tasks for every model with full results and splice them into results/" "$@"
job_log_keep '^\[(probe|loc|satclip)\] .*(mean_|bal_acc=)' 60
job_log_output "scripts/baseline_eval/results/ (check and commit)"
E=scripts/baseline_eval
F=$PWD/datasets/raw/features/satclip
export OMP_NUM_THREADS=1 PYTHONPATH=src
run() {   # python in the benchmark env; the SatCLIP script needs the env with the satclip package
  local env=eagle-bench; case $1 in *satclip*) env=satclip ;; esac
  ~/.pixi/bin/pixi run --manifest-path envs/$env/pixi.toml python "$@"
}
export -f run
echo "[full_task] $(date) $(hostname) job ${SLURM_JOB_ID:-}: $*"
{
  for m in alphaearth_center naip_clay forpt; do
    echo "$E/02_linear_probe.py --features $m --model ${m}__tmp"
    echo "$E/02_linear_probe.py --features $m --model ${m}__tmp --with-location"
  done
  echo "$E/06_location_baseline.py --model location_rff__tmp"
  for k in 1 10; do echo "$E/06_location_baseline.py --knn $k --model location_knn${k}__tmp"; done   # needs elevation (17_)
  for l in l10 l40; do echo "$E/08_satclip_probe.py --model satclip_${l}__tmp --ckpt $F/satclip-vit16-$l.ckpt"; done
} | xargs -P "${PARALLEL:-3}" -I{} bash -c "run {} --n-jobs 1 --tasks $*"   # xargs fails if any probe fails
# splice only after every probe succeeded
for m in alphaearth_center naip_clay forpt; do
  run $E/16_splice_task_results.py --no-summary --src ${m}__tmp --dst $m
  run $E/16_splice_task_results.py --no-summary --src ${m}__tmp+loc --dst ${m}+loc
done
run $E/16_splice_task_results.py --no-summary --src satclip_l10__tmp --dst satclip_l10
run $E/16_splice_task_results.py --no-summary --src satclip_l40__tmp --dst satclip_l40
for k in 1 10; do run $E/16_splice_task_results.py --no-summary --src location_knn${k}__tmp --dst location_knn$k; done
run $E/16_splice_task_results.py --src location_rff__tmp --dst location_rff
echo "[full_task] $(date) done"
