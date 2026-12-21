"""SatCLIP location embeddings (lat, lon -> 256-d) linear-probed on every benchmark task.

    python scripts/baseline_eval/08_satclip_probe.py --model satclip_l10     # or satclip_l40
    python scripts/baseline_eval/08_satclip_probe.py --model satclip_l10 --features-dir ~/eagle_features
    python scripts/baseline_eval/08_satclip_probe.py --ckpt <path>.ckpt --model <name>
    python scripts/baseline_eval/08_satclip_probe.py --model satclip_l10 --light   # quick probe -> results/light/satclip_l10

The checkpoint of satclip_l10 / satclip_l40 is read from <features dir>/satclip/ (eagle_bench.feature_sets).

Same probes, splits and result layout as 02_linear_probe.py / 06_location_baseline.py; no imagery or lidar needed.
Uses the official SatCLIP package (github.com/microsoft/satclip, cloned at ~/external/satclip and pip-installed
editable into the venv this runs in; checkpoints from Hugging Face microsoft/SatCLIP-ViT16-L10 / -L40).
Embedding = `get_satclip(ckpt, device)` (the location tower) applied to (lon, lat) in degrees.
"""

import argparse
import sys
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from satclip import get_satclip

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts/baseline_eval"))
from eagle_bench import feature_sets, probes  # noqa: E402
from eagle_bench.tasks import TASKS, load_task  # noqa: E402

HEADLINE = import_module("02_linear_probe").HEADLINE


def main():
    """Embed every task's locations with the SatCLIP location tower and probe them like 02_linear_probe.py."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default=None, help="default: <features dir>/satclip/ for satclip_l10 / satclip_l40")
    ap.add_argument("--model", required=True)
    ap.add_argument("--features-dir", default=None, help="default $EAGLE_FEATURES, else datasets/raw/features")
    ap.add_argument("--tasks", nargs="*", default=list(TASKS))
    ap.add_argument("--min-counts", nargs="*", type=int, default=[20, 1])
    ap.add_argument("--n-jobs", type=int, default=-1)
    ap.add_argument("--light", action="store_true", help="as 02_linear_probe.py --light: one fit at --l2, min_count 1, "
                                                          "writes results/light/<model>/")
    ap.add_argument("--l2", type=float, default=None, help="fixed l2; default with --light: probes.light_l2(task)")
    a = ap.parse_args()
    if a.light:
        a.min_counts = [1]
    if a.ckpt is None:
        if a.model not in feature_sets.SATCLIP_CKPT:
            ap.error(f"--ckpt is required for a model other than {', '.join(feature_sets.SATCLIP_CKPT)}")
        a.ckpt = str(feature_sets.features_dir(a.features_dir) / feature_sets.SATCLIP_CKPT[a.model])
    out = ROOT / "scripts/baseline_eval/results" / ("light" if a.light else "") / a.model
    out.mkdir(parents=True, exist_ok=True)
    enc = get_satclip(a.ckpt, "cpu")  # location encoder: (n, 2) tensor of (lon, lat) degrees -> (n, 256)
    write_markdown = import_module("02_linear_probe").write_markdown

    summaries, per_target = [], []
    for name in a.tasks:
        task = load_task(name)
        ll = task.df[["lon", "lat"]].to_numpy(float)
        good = np.isfinite(ll).all(1)
        X = np.full((len(ll), 256), np.nan, np.float32)
        with torch.no_grad():
            X[good] = enc(torch.from_numpy(ll[good])).float().numpy()
        l2 = a.l2 if a.l2 is not None else (probes.light_l2(name) if a.light else None)
        for min_count in ([None] if task.kind == "regression" else a.min_counts):
            # -> summary dict (headline metrics, row counts) and per-target DataFrame
            s, per = probes.evaluate(task, X, n_jobs=a.n_jobs, min_count=min_count, l2=l2)
            s.update(pooling="location", frac_year_clipped=task.meta["frac_year_clipped"], description=task.description)
            per.insert(1, "pooling", "location")
            per.insert(2, "min_count", min_count)
            summaries.append(s)
            per_target.append(per)
            print(f"[satclip] {name} (min_count={min_count}): " + ", ".join(
                f"{k}={s[k]:.3f}" for k in HEADLINE[task.kind] if k in s), flush=True)
            pd.DataFrame(summaries).to_csv(out / "summary.csv", index=False)
            pd.concat(per_target, ignore_index=True).to_csv(out / "per_target.csv", index=False)
    write_markdown(pd.DataFrame(summaries), out / "summary.md", a.model)
    import_module("07_unified_summary").main(light=a.light)


if __name__ == "__main__":
    main()
