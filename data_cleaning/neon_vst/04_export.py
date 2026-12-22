"""Stage 4: write the NEON vegetation structure evaluation table (3DEP rows), target list, split and exclusion list.

Reads datasets/raw/neon_vst/derived/units_selected.parquet (03) and data_cleaning/neon_vst/targets.yaml. Rows: the
"3dep" units (one event per 20 x 20 m unit, the one closest to a 3DEP collection, |gap| <= 3 y) with at least one
target. Split (user decision 6): whole NEON sites go to test; sites are drawn in a fixed random order (seed 0) until
the test share reaches --test-share of the rows. (A within-site plot-level split is a planned second task.)

Writes datasets/NEON_vst_eval/:
  neon_vst_eval.parquet    one row per unit: unit_id, lat, lon, year, targets (targets.yaml order), test_split, unit and
                           event metadata, lidar match columns (3DEP and the NEON AOP flight of the same survey)
  targets.csv              targets with unit, group, train/test counts and share of zeros (registry `targets`)
  split_sites.csv          sites with rows and split
  neon_vst_all_units.parquet  every unit centre and plot centroid of the download (lat, lon): pre-training excludes
                           them all, not only the eval rows (registry `exclude_path`)
  figures/                 01 map of the split, 02 target distributions
"""
import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from eagle_als.footprint import grid_rotation  # noqa: E402

HERE = Path(__file__).parent
DERIVED = ROOT / "datasets/raw/neon_vst/derived"
OUT = ROOT / "datasets/NEON_vst_eval"
UNITS = {"_m2ha": "m2/ha", "_per_ha": "trees/ha", "_cm": "cm", "_m": "m", "_fraction": "fraction", "_gini": "index",
         "_log": "ln(1 + stems/ha)"}
META = ["plotID", "subplot", "eventID", "siteID", "domainID", "plotType", "nlcdClass", "eventType", "date",
        "coordinateUncertainty", "sampled_area_trees_m2", "sampled_area_small_m2", "targetTaxaPresent", "treesPresent",
        "shrubsPresent"]
LIDAR = ["lidar_fallback", "product_name_AWS", "collection_year_AWS", "year_diff_AWS", "als_site_id", "neon_aop_year", "neon_aop_month",
         "year_diff_NEON", "neon_aop_product"]


def unit(col):
    return next(v for k, v in UNITS.items() if col.endswith(k))


def plot_rotation(d):
    """Angle (degrees) of each unit's sides against the UTM grid of its cookie. Plots are taken to follow the grid of NEON's
    recorded utmZone; the cookie uses the zone of its longitude, which differs only near a zone edge (site BLAN)."""
    out = pd.Series(0.0, index=d.index)
    for z, g in d.groupby("utmZone"):
        zone, north = int(str(z)[:-1]), str(z).endswith("N")
        out[g.index] = grid_rotation(g.lat, g.lon, f"EPSG:{(32600 if north else 32700) + zone}").round(3)
    return out + 0.0


def site_split(d, share, seed=0):
    """Set of test sites: a fixed random order of sites, taken until `share` of the rows are test."""
    n = d.siteID.value_counts()
    order = np.random.default_rng(seed).permutation(sorted(n.index))
    test, k = set(), 0
    for s in order:
        if k >= share * len(d):
            break
        test.add(s)
        k += n[s]
    return test


def main(test_share=0.25):
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    spec = yaml.safe_load((HERE / "targets.yaml").read_text())["targets"]
    targets = [t["column"] for t in spec]
    sel = pd.read_parquet(DERIVED / "units_selected.parquet")
    # log-scale small-stem density (heavy right tail: 0 to ~80,000/ha)
    sel["small_stem_density_log"] = np.log1p(sel.small_stem_density_per_ha)
    missing = [t for t in targets if t not in sel]
    assert not missing, f"targets.yaml names columns not in units_selected: {missing}"
    d = sel[(sel.lidar_set == "3dep") & sel[targets].notna().any(axis=1)].copy()
    assert not d.unit_id.duplicated().any()
    test = site_split(d, test_share)
    d["test_split"] = d.siteID.isin(test)
    d = d.sort_values("unit_id").reset_index(drop=True)
    d["rotation_deg"] = plot_rotation(d)
    d = d[["unit_id", "lat", "lon", "year"] + targets + ["test_split"] + META + LIDAR + ["rotation_deg"]]
    d.to_parquet(OUT / "neon_vst_eval.parquet", index=False)

    ue = pd.read_parquet(DERIVED / "unit_event_paired.parquet", columns=["lat", "lon", "easting"])
    ex = ue[["lat", "lon"]].drop_duplicates().reset_index(drop=True)
    ex.to_parquet(OUT / "neon_vst_all_units.parquet", index=False)

    tr, te = ~d.test_split, d.test_split
    t = pd.DataFrame(spec)
    t.insert(1, "unit", t.column.map(unit))
    t["n_train"] = [int(d.loc[tr, c].notna().sum()) for c in targets]
    t["n_test"] = [int(d.loc[te, c].notna().sum()) for c in targets]
    t["frac_zero"] = [round(float((d[c].dropna() == 0).mean()), 3) for c in targets]
    t.to_csv(OUT / "targets.csv", index=False)
    ss = d.groupby(["siteID", "test_split"]).agg(n_units=("unit_id", "size"), n_plots=("plotID", "nunique"))
    ss.reset_index().to_csv(OUT / "split_sites.csv", index=False)
    print(f"{len(d)} units (train {int(tr.sum())}, test {int(te.sum())}), {d.siteID.nunique()} sites "
          f"({len(test)} test: {' '.join(sorted(test))}); {d.plotID.nunique()} plots; exclusion list {len(ex)} points")
    print(t[["column", "unit", "group", "n_train", "n_test", "frac_zero"]].to_string(index=False))

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.scatter(ex.lon, ex.lat, s=4, color="lightgrey", label="all NEON units / plots")
    for flag, c, lab in [(False, "tab:blue", "train"), (True, "tab:orange", "test")]:
        g = d[d.test_split == flag]
        ax.scatter(g.lon, g.lat, s=10, color=c, label=f"{lab} ({len(g)} units, {g.siteID.nunique()} sites)")
    ax.set_title("NEON vegetation structure units with 3DEP within 3 years (split by NEON site)", fontsize=9)
    ax.legend(fontsize=8)
    fig.savefig(OUT / "figures/01_map_split.png", dpi=130, bbox_inches="tight")
    plt.close(fig)

    n = len(targets)
    fig, axes = plt.subplots(int(np.ceil(n / 4)), 4, figsize=(14, 2.8 * np.ceil(n / 4)))
    for ax, c in zip(axes.flat, targets):
        ax.hist([d.loc[tr, c].dropna(), d.loc[te, c].dropna()], bins=25, label=["train", "test"], stacked=True)
        ax.set_title(f"{c} ({unit(c)})", fontsize=8)
    for ax in list(axes.flat)[n:]:
        ax.axis("off")
    axes.flat[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / "figures/02_target_distributions.png", dpi=110, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test-share", type=float, default=0.25)
    main(ap.parse_args().test_share)
