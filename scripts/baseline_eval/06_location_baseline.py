"""Location-only baselines: a linear probe on random Fourier features of lat/lon, or nearest neighbours (--knn).

    python scripts/baseline_eval/06_location_baseline.py                 # all tasks
    python scripts/baseline_eval/06_location_baseline.py --tasks nlcd --n-jobs 4
    python scripts/baseline_eval/06_location_baseline.py --light        # quick probe -> results/light/location_rff
    python scripts/baseline_eval/06_location_baseline.py --knn 1        # nearest neighbour -> results/location_knn1
    python scripts/baseline_eval/06_location_baseline.py --knn 10 --light

Shows how much of each task is geography (the same spatial hold-out as every other model). Points are mapped to
the unit sphere and projected on random directions at several length scales (km; eagle_bench.location), so the linear probe sees
multi-scale position. AEF minus this baseline = what the embedding adds beyond position. Needs no lidar or imagery.

--knn K has no training: a test row gets the labels of its K nearest train rows (eagle_bench.knn: class votes, share of
neighbours with the species, mean value) in latitude, longitude and elevation, each standardized to unit variance on the
train rows. Elevation comes from <features>/elevation (17_extract_elevation_ee.py; --no-elevation leaves it out). It
shows how much label information is left in the neighbourhood of a test row after the spatial hold-out; the summary
records the split's scale as nn_km_median and nn_km_p90 (test row to nearest train row). --light only drops the
min_count 20 class set, because there is no penalty to fix.

Writes scripts/baseline_eval/results/<model>/{summary.csv,per_target.csv,summary.md}.
"""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts/baseline_eval"))
from eagle_bench import elevation, probes  # noqa: E402
from eagle_bench.feature_sets import features_dir  # noqa: E402
from eagle_bench.location import N_PER_SCALE, SCALES_KM, nearest_train_km, rff  # noqa: E402
from eagle_bench.tasks import TASKS, load_task  # noqa: E402

HEADLINE = dict(multiclass=["bal_acc", "macro_f1", "acc", "chance", "n_classes"],
                multilabel=["mean_auroc", "mean_ap", "mean_prevalence", "n_species"],
                regression=["mean_r2", "mean_spearman", "n_targets"])


def knn_features(df, elevation_table):
    """(n_rows, 3) latitude, longitude, elevation of a Task.df; without the elevation column if the table is None."""
    cols = [df["lat"].to_numpy(float), df["lon"].to_numpy(float)]
    if elevation_table is not None:
        cols.append(elevation.matrix_for(df, elevation_table))
        n = int(np.isnan(cols[-1]).sum())
        if n:
            raise SystemExit(f"{n} locations have no elevation: run 17_extract_elevation_ee.py (or pass --no-elevation)")
    return np.stack(cols, 1)


def main():
    """Score every task from its locations alone (RFF linear probe, or nearest neighbours with --knn) and write the results like 02_linear_probe.py."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", nargs="*", default=list(TASKS))
    ap.add_argument("--min-counts", nargs="*", type=int, default=[20, 1])
    ap.add_argument("--scales-km", nargs="*", type=float, default=list(SCALES_KM))
    ap.add_argument("--n-per-scale", type=int, default=N_PER_SCALE)
    ap.add_argument("--knn", type=int, default=None, metavar="K", help="K nearest train rows instead of the linear probe")
    ap.add_argument("--no-elevation", action="store_true", help="--knn on latitude and longitude only")
    ap.add_argument("--features-dir", default=None, help="holds elevation/ (default: eagle_bench.feature_sets)")
    ap.add_argument("--model", default=None, help="results name (default location_rff, or location_knn<K>[_noelev])")
    ap.add_argument("--n-jobs", type=int, default=-1)
    ap.add_argument("--light", action="store_true", help="as 02_linear_probe.py --light: one fit at --l2, min_count 1, "
                                                          "writes results/light/<model>/")
    ap.add_argument("--l2", type=float, default=None)
    a = ap.parse_args()
    if a.light:
        a.min_counts = [1]
    a.model = a.model or (f"location_knn{a.knn}" + "_noelev" * a.no_elevation if a.knn else "location_rff")
    # key, elevation of every benchmark location
    dem = elevation.load(features_dir(a.features_dir) / "elevation") if a.knn and not a.no_elevation else None
    out = ROOT / "scripts/baseline_eval/results" / ("light" if a.light else "") / a.model
    out.mkdir(parents=True, exist_ok=True)
    from importlib import import_module
    write_markdown = import_module("02_linear_probe").write_markdown  # module name starts with a digit

    summaries, per_target = [], []
    for name in a.tasks:
        task = load_task(name)
        if a.knn:
            X = knn_features(task.df, dem)
        else:  # (n_rows, n_scales * n_per_scale) random Fourier features of the unit-sphere position
            X = rff(task.df["lat"].to_numpy(), task.df["lon"].to_numpy(), a.scales_km, a.n_per_scale)
        nn_km = nearest_train_km(task.df["lat"], task.df["lon"], task.df["is_test"])  # one distance per test row
        X[~np.isfinite(task.df[["lat", "lon"]].to_numpy()).all(1)] = np.nan
        for min_count in ([None] if task.kind == "regression" else a.min_counts):
            # -> summary dict (headline metrics, row counts) and per-target DataFrame
            l2 = a.l2 if a.l2 is not None else (probes.light_l2(name) if a.light else None)
            s, per = probes.evaluate(task, X, n_jobs=a.n_jobs, min_count=min_count, l2=l2, knn=a.knn)
            s.update(nn_km_median=float(np.median(nn_km)), nn_km_p90=float(np.quantile(nn_km, 0.9)))
            s.update(pooling="location", frac_year_clipped=task.meta["frac_year_clipped"], description=task.description)
            per.insert(1, "pooling", "location")
            per.insert(2, "min_count", min_count)
            summaries.append(s)
            per_target.append(per)
            print(f"[loc] {name} (min_count={min_count}): " + ", ".join(
                f"{k}={s[k]:.3f}" for k in HEADLINE[task.kind] if k in s), flush=True)
            pd.DataFrame(summaries).to_csv(out / "summary.csv", index=False)
            pd.concat(per_target, ignore_index=True).to_csv(out / "per_target.csv", index=False)
    write_markdown(pd.DataFrame(summaries), out / "summary.md", a.model)
    import_module("07_unified_summary").main(light=a.light)  # rebuilds results/[light/]summary.md over all models


if __name__ == "__main__":
    main()
