"""How much location information do the spatial hold-outs leave? Nearest neighbours on the real and on a random split.

    python scripts/baseline_eval/18_spatial_holdout_check.py --workers 4      # all tasks, under a minute

For k = 1 and 10, each task is scored three times with the k-NN location baseline (eagle_bench.knn), all classes:
    real        the dataset's split; latitude, longitude, elevation (= results/light/location_knn<k>)
    real_noelev the dataset's split; latitude, longitude
    random      the is_test flags shuffled once over the rows (same train and test sizes); latitude, longitude, elevation
Writes results/spatial_holdout_check.csv, one row per task. Write-up: SPATIAL_HOLDOUT.md. Needs <features>/elevation.
"""

import argparse
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from eagle_bench import elevation, probes  # noqa: E402
from eagle_bench.feature_sets import features_dir  # noqa: E402
from eagle_bench.location import nearest_train_km  # noqa: E402
from eagle_bench.tasks import TASKS, load_task  # noqa: E402

METRIC = dict(multiclass="bal_acc", multilabel="mean_auroc", regression="mean_r2")


def check(name, seed=0):
    """Row of the output table for one task: split scale, chance level and the score of every variant."""
    task = load_task(name)
    df, metric = task.df, METRIC[task.kind]
    latlon = df[["lat", "lon"]].to_numpy()
    full = np.c_[latlon, elevation.matrix_for(df, elevation.load(features_dir() / "elevation"))]
    if np.isnan(full).any():
        raise SystemExit(f"{name}: locations without elevation, run 17_extract_elevation_ee.py")
    real = df["is_test"].to_numpy()
    shuffled = np.random.default_rng(seed).permutation(real)
    row = dict(task=name, metric=metric, n_train=int((~real).sum()), n_test=int(real.sum()))
    for split, is_test in (("real", real), ("random", shuffled)):
        km = nearest_train_km(df["lat"], df["lon"], is_test)
        row.update({f"nn_km_median_{split}": np.median(km), f"nn_km_p90_{split}": np.quantile(km, 0.9)})
    for k in (1, 10):
        for variant, X, is_test in (("real", full, real), ("real_noelev", latlon, real), ("random", full, shuffled)):
            task.df = df.assign(is_test=is_test)
            s, _ = probes.evaluate(task, X, min_count=1, knn=k)  # summary dict, per-target table
            row[f"{variant}_k{k}"] = s[metric]
            if variant == "real":
                row["chance"] = s.get("chance", dict(multilabel=0.5, regression=0.0).get(task.kind))
            if task.kind == "regression":
                row[f"{variant}_k{k}_spearman"] = s["mean_spearman"]
    return row


def main():
    """Check the requested tasks in parallel and write the table."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", nargs="*", default=list(TASKS))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=str(ROOT / "scripts/baseline_eval/results/spatial_holdout_check.csv"))
    a = ap.parse_args()
    with ProcessPoolExecutor(a.workers) as ex:
        table = pd.DataFrame(list(ex.map(check, a.tasks)))
    table.round(6).to_csv(a.out, index=False)
    print(table.round(3).to_string())


if __name__ == "__main__":
    main()
