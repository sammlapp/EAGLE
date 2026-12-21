# Human-readable log of our Slurm jobs. Source this at the top of every batch script, after the cd to the repo root:
#
#   source scripts/slurm/job_log.sh "What this job does, in one sentence" "$@"
#   job_log_keep '^\[probe\] .*mean_' 20     # copy matching lines of the job's stdout (last 20) into the entry
#   job_log_output "$W/features/forpt"       # where the results are written (call before the work starts)
#   job_note "Embedded $n cookies"           # anything else worth knowing, whenever it is known
#
# Without a batch script (bash or sh):
#   sbatch ... --wrap='source scripts/slurm/job_log.sh "Check the PNW cookies" && job_log_keep "^\[07\]" && python ...'
#
# It appends to SLURM_JOB_LOG.md in the repo root (one file per cluster, not in git; newest entry last): one line when
# the job starts and one entry when it ends, whatever the outcome (exit trap). A failed job's entry has the last lines
# of its output. A job killed outright (out of memory, node failure) may leave only its start line:
# scripts/slurm/recent_jobs.sh compares with sacct and shows those.
#
# A script that needs its own EXIT trap must end it with job_log_finish:
#   trap 'rc=$?; <cleanup>; job_log_finish $rc' EXIT
# Logging never changes the job's exit status. Does nothing outside a Slurm job. $EAGLE_JOB_LOG overrides the log file.

_jl_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
EAGLE_JOB_LOG="${EAGLE_JOB_LOG:-$_jl_root/SLURM_JOB_LOG.md}"
_jl_purpose="${1:-(no description)}"
[ $# -gt 0 ] && shift
_jl_args="$*"
_jl_id="${SLURM_ARRAY_JOB_ID:+${SLURM_ARRAY_JOB_ID}_${SLURM_ARRAY_TASK_ID:-}}"
_jl_id="${_jl_id:-${SLURM_JOB_ID:-}}"
_jl_t0=$(date +%s)
_jl_notes=()
_jl_outputs=()
_jl_keep=()
_jl_stopped=0
_jl_done=0

# Append stdin to the log as one block (locked, so jobs ending together do not interleave).
_jl_append() {
  local text; text="$(cat)"
  [ -s "$EAGLE_JOB_LOG" ] || printf '# Slurm job log (%s)\n\nWritten by the jobs themselves (`scripts/slurm/job_log.sh`), newest last. Overview incl. running and killed jobs:\n`bash scripts/slurm/recent_jobs.sh`\n' "${SLURM_CLUSTER_NAME:-local}" > "$EAGLE_JOB_LOG"
  { flock -w 30 9; printf '\n%s\n' "$text" >&9; } 9>> "$EAGLE_JOB_LOG"
}

# Add a bullet to "What it did".
job_note() { _jl_notes+=("$*"); }

# Record a path under "Outputs".
job_log_output() { _jl_outputs+=("$*"); }

# Copy the last $2 (default 10) stdout lines matching the extended regex $1 into the entry when the job ends.
job_log_keep() { _jl_keep+=("${2:-10} $1"); }

# Write the end-of-job entry (once). $1 = the job's exit status. Runs from the EXIT trap.
job_log_finish() {
  local rc="${1:-0}" had_e=0 had_u=0
  [ "$_jl_done" = 1 ] && return 0
  _jl_done=1
  case $- in *e*) had_e=1 ;; esac
  case $- in *u*) had_u=1 ;; esac
  set +eu
  local s=$(( $(date +%s) - _jl_t0 )) status out k n re lines
  if [ "$_jl_stopped" = 1 ]; then status="STOPPED (time limit or cancelled)"
  elif [ "$rc" = 0 ]; then status="DONE"
  else status="FAILED (exit $rc)"; fi
  out="$(readlink -f "/proc/$$/fd/1" 2>/dev/null)"; [ -f "$out" ] || out=""   # the file the job prints to
  sleep 1   # let the last lines of the job's processes reach the file
  {
    echo "## $(date '+%Y-%m-%d %H:%M') | ${SLURM_JOB_NAME:-job} | $status"
    echo
    echo "**Purpose:** $_jl_purpose"
    [ -n "$_jl_args" ] && echo "**Arguments:** \`$_jl_args\`"
    echo "**Job:** $_jl_id on $(hostname -s), ran $(printf '%dh %02dm %02ds' $((s / 3600)) $((s % 3600 / 60)) $((s % 60)))"
    echo
    echo "**What it did:**"
    for n in "${_jl_notes[@]}"; do echo "- $n"; done
    lines=""
    if [ -f "$out" ]; then
      for k in "${_jl_keep[@]}"; do
        n="${k%% *}"; re="${k#* }"
        lines+="$(grep -aE -- "$re" "$out" | tail -n "$n" | cut -c1-300 | sed 's/^/    /')"$'\n'
      done
      lines="$(printf '%s' "$lines" | sed '/^ *$/d')"
    fi
    if [ -n "$lines" ]; then echo; echo "$lines"
    elif [ "${#_jl_notes[@]}" = 0 ]; then echo "- (nothing reported; see the full output)"; fi
    if [ "$rc" != 0 ] && [ -f "$out" ]; then
      echo; echo "**Last output before it ended:**"; echo
      grep -avE '^#gpu|^ *WARN|^[[:space:]]*$' "$out" | tail -n 15 | cut -c1-300 | sed 's/^/    /'
    fi
    echo
    for n in "${_jl_outputs[@]}"; do echo "**Outputs:** \`$n\`"; done
    echo "**Full output:** \`${out:-unknown}\`"
  } | sed 's/^\(\*\*.*\)$/\1  /' | _jl_append   # two trailing spaces: markdown line break
  [ "$had_e" = 1 ] && set -e
  [ "$had_u" = 1 ] && set -u
  return 0
}

if [ -n "${SLURM_JOB_ID:-}" ]; then
  echo "- $(date '+%Y-%m-%d %H:%M') started: ${SLURM_JOB_NAME:-job} $_jl_id, $_jl_purpose${_jl_args:+ (\`$_jl_args\`)}" | _jl_append || true
  trap 'job_log_finish $?' EXIT
  # Slurm sends TERM at the time limit / scancel, then KILL after a grace period
  trap '_jl_stopped=1; exit 143' TERM
else
  _jl_done=1
fi
