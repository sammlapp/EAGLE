"""Splice the results of a probe run on a few tasks into a model's existing result files.

02_linear_probe.py / 06_location_baseline.py rewrite a model's summary with only the tasks they ran. To add or refresh
one task without rerunning the others, run the probe under a temporary model name and splice:

    python scripts/baseline_eval/02_linear_probe.py --features forpt --light --tasks neon_vst --model forpt__tmp
    python scripts/baseline_eval/16_splice_task_results.py --light --src forpt__tmp --dst forpt

For every CSV in results[/light]/<src>/ (summary.csv, per_target.csv, gains.csv) the rows of the tasks found there
replace those tasks' rows in results[/light]/<dst>/ (other tasks untouched; columns are unioned; rows are kept in the
task order of eagle_bench.tasks). summary.md and
gains.md are rewritten from the merged CSVs, the source dir is removed (--keep-src to keep it) and the unified
summary (07_unified_summary.py, also results.html and the per-target report) is rebuilt.
A "+loc" run is spliced the same way: --src forpt__tmp+loc --dst forpt+loc.
"""
import argparse
import shutil
import sys
from importlib import import_module
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))
from eagle_bench.tasks import TASKS  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, help="temporary model dir name (the probe's --model)")
    ap.add_argument("--dst", required=True, help="model dir name to splice into")
    ap.add_argument("--light", action="store_true", help="results/light/ instead of results/")
    ap.add_argument("--keep-src", action="store_true")
    ap.add_argument("--no-summary", action="store_true", help="skip the unified summary rebuild (splicing several)")
    a = ap.parse_args()
    root = HERE / "results" / ("light" if a.light else "")
    src, dst = root / a.src, root / a.dst
    assert src.is_dir() and dst.is_dir(), f"missing {src} or {dst}"
    probe = import_module("02_linear_probe")
    for f in sorted(src.glob("*.csv")):
        new = pd.read_csv(f)
        old = pd.read_csv(dst / f.name) if (dst / f.name).exists() else new.iloc[:0]
        tasks = set(new.task)
        merged = pd.concat([old[~old.task.isin(tasks)], new], ignore_index=True)
        order = {t: i for i, t in enumerate(TASKS)}  # rows in benchmark task order, whichever task was spliced last
        merged = merged.sort_values("task", key=lambda s: s.map(order).fillna(len(order)), kind="stable")
        merged.to_csv(dst / f.name, index=False)
        print(f"[splice] {a.dst}/{f.name}: {sorted(tasks)} -> {len(merged)} rows")
    model = a.dst.removesuffix("+loc")
    probe.write_markdown(pd.read_csv(dst / "summary.csv"), dst / "summary.md", model)
    if (dst / "gains.csv").exists():
        probe.write_gains_markdown(pd.read_csv(dst / "gains.csv"), dst / "gains.md", model)
    if not a.keep_src:
        shutil.rmtree(src)
    if not a.no_summary:
        import_module("07_unified_summary").main(light=a.light)


if __name__ == "__main__":
    main()
