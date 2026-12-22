#!/bin/bash
# Rerun the light probes of one or a few tasks for every feature set (features only, +location), SatCLIP and location alone, and
# splice them into results/light/ (16_splice_task_results.py); other tasks stay untouched. For a changed table or targets.yaml.
#   sbatch scripts/baseline_eval/light_task_delta.sbatch neon_vst
# Then check and commit scripts/baseline_eval/results/. Budget: 8 cores x 1 h = 8 CPU-hours at most.
#SBATCH --job-name=light-task
#SBATCH --account=bjud-delta-cpu
#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=01:00:00
#SBATCH --output=/work/hdd/bjud/sammlapp/benchmarking/logs/%x-%j.out
set -euo pipefail
[ $# -gt 0 ] || { echo "usage: light_task_delta.sbatch <task> [<task> ...]"; exit 1; }
cd "${SLURM_SUBMIT_DIR:-$PWD}"
source scripts/slurm/job_log.sh "Rerun the light probes of the given tasks for every feature set and splice them into results/light/" "$@"
job_log_keep '^\[light_task\] ==|^\[(probe|loc|satclip)\] .*(mean_|bal_acc=)' 60
job_log_output "scripts/baseline_eval/results/light/ (check and commit)"
E=scripts/baseline_eval
F=$PWD/datasets/raw/features/satclip
run() {   # python in the benchmark env; the SatCLIP script needs the env with the satclip package
  local env=eagle-bench; case $1 in *satclip*) env=satclip ;; esac
  ~/.pixi/bin/pixi run --manifest-path envs/$env/pixi.toml env PYTHONPATH=src python "$@"
}
echo "[light_task] $(date) $(hostname) job $SLURM_JOB_ID: $*"
for m in alphaearth_center naip_clay forpt lidr_std_terrain lidr_std; do
  echo "[light_task] == $m (features only, then +location)"
  run $E/02_linear_probe.py --features $m --light --tasks "$@" --model ${m}__tmp --n-jobs "$SLURM_CPUS_PER_TASK"
  run $E/02_linear_probe.py --features $m --light --with-location --tasks "$@" --model ${m}__tmp --n-jobs "$SLURM_CPUS_PER_TASK"
done
for l in l10 l40; do   # no +location: SatCLIP is itself a function of the coordinates
  echo "[light_task] == satclip_$l"
  run $E/08_satclip_probe.py --light --tasks "$@" --model satclip_${l}__tmp --ckpt $F/satclip-vit16-$l.ckpt --n-jobs "$SLURM_CPUS_PER_TASK"
done
echo "[light_task] == location alone"
run $E/06_location_baseline.py --light --tasks "$@" --model location_rff__tmp --n-jobs "$SLURM_CPUS_PER_TASK"
for k in 1 10; do   # nearest neighbours in lat, lon, elevation (new locations: 17_extract_elevation_ee.py first)
  run $E/06_location_baseline.py --light --tasks "$@" --knn $k --model location_knn${k}__tmp
done
# splice only after every probe succeeded
for m in alphaearth_center naip_clay forpt lidr_std_terrain lidr_std; do
  run $E/16_splice_task_results.py --light --no-summary --src ${m}__tmp --dst $m
  run $E/16_splice_task_results.py --light --no-summary --src ${m}__tmp+loc --dst ${m}+loc
done
for l in l10 l40; do run $E/16_splice_task_results.py --light --no-summary --src satclip_${l}__tmp --dst satclip_$l; done
for k in 1 10; do run $E/16_splice_task_results.py --light --no-summary --src location_knn${k}__tmp --dst location_knn$k; done
run $E/16_splice_task_results.py --light --src location_rff__tmp --dst location_rff
echo "[light_task] $(date) done"
