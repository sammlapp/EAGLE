#!/bin/bash
# What has run lately on this cluster? Prints (1) running / queued jobs, (2) batch jobs of the last DAYS days from sacct,
# marking those with no end-of-job entry in SLURM_JOB_LOG.md (killed, or submitted without job_log.sh), and (3) the
# newest N entries of SLURM_JOB_LOG.md.
#   bash scripts/slurm/recent_jobs.sh [DAYS=7] [N=5]
set -uo pipefail
cd "$(dirname "$0")/../.."
DAYS=${1:-7}; N=${2:-5}
LOG=${EAGLE_JOB_LOG:-SLURM_JOB_LOG.md}
echo "=== Running / queued"
squeue -u "$USER" -o '%.12i %.20j %.10T %.11M of %.11l  %R'
echo
echo "=== Finished in the last $DAYS days (interactive sessions left out)"
sacct -u "$USER" -X -n -P -S "now-${DAYS}days" -o JobID,JobName,State,End,Elapsed \
  | while IFS='|' read -r id name state end elapsed; do
      case "$name" in vscode|bash|*--pty*|interactive) continue ;; esac
      case "$state" in RUNNING|PENDING) continue ;; esac
      [ "$elapsed" = 00:00:00 ] && continue   # cancelled before it started
      note=""
      grep -q "^\*\*Job:\*\* $id " "$LOG" 2>/dev/null || note="  <- no entry in the log"
      printf '%-14s %-22s %-20s %s  %s%s\n' "$id" "$name" "$state" "$end" "$elapsed" "$note"
    done
echo
echo "=== Newest $N entries of $LOG"
[ -f "$LOG" ] || { echo "(no log yet)"; exit 0; }
start=$(grep -n '^## ' "$LOG" | tail -n "$N" | head -1 | cut -d: -f1)
if [ -n "$start" ]; then tail -n "+$start" "$LOG"; else echo "(no finished jobs yet)"; fi
