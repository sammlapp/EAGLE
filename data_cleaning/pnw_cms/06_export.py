"""Write the PNW CMS evaluation table, target list and split (decisions: README).

    PYTHONPATH=src pixi run python data_cleaning/pnw_cms/06_export.py [--out <dir>]

Reads datasets/raw/PNW_CMS/derived/plots_matched.parquet (02) and targets.yaml. Rows: plots with a lidar year gap <= 3 y,
without the `suspect_tally` plots and the DROP_PROJECTS. The split is the one made in 02 (eagle_als.splits,
0.25 degree blocks). `radius_m` is each plot's own radius (plots are 11.3-17.9 m; user 2026-12-21), rounded to 0.1 m as in
eagle_als.registry; the registry entry names it with `radius_col: radius_m`.

Writes <out> (default datasets/PNW_CMS_eval/):
  pnw_cms_eval.parquet       one row per plot: plot_id, lat, lon, year, radius_m, targets, test_split, plot and lidar metadata
  targets.csv                targets with unit, group, train / test counts, share of zeros (registry `targets`)
  dominant_species_counts.csv  plots per dominant species and split (label of the task `pnw_cms_species`)
  split_projects.csv         plots per project and split
  imagery_year_gap.csv       plots per gap (years) between the survey and the AlphaEarth year used (2017-2025), and split
  pnw_cms_all_plots.parquet  lat, lon of every downloaded plot with usable coordinates (registry `exclude_path`)
"""
import argparse
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
DERIVED = ROOT / "datasets/raw/PNW_CMS/derived"
UNITS = {"_m2ha": "m2/ha", "_per_ha": "trees/ha", "_cm": "cm", "_m": "m", "_fraction": "fraction", "_gini": "index",
         "_pct": "%"}
META = ["project", "plot_type", "fvs_variant", "plot_area_m2", "footprint_radius_m", "n_subplots",
        "no_tree_records", "n_live_records", "ht_measured_frac", "dominant_species", "top_species", "top_species_ba_fraction", "split_block"]
LIDAR = ["lidar_source", "product_name_AWS", "collection_year_AWS", "year_diff_AWS", "signed_year_diff", "als_site_id",
         "source_lidar_year", "same_acquisition_year"]
MAX_GAP = 3
DROP_PROJECTS = ["StJoe"]  # lidar of 0.56 pts/m2 without return numbers (user, 2026-12-21)

MIN_DOMINANT = 0.6  # share of live basal area that makes one species dominant: USFS Region 1 dominance types (user, 2026-12-21)


def dominant_species(d):
    """Label of `pnw_cms_species`, aligned to the plots `d`: the species (binomial) with >= MIN_DOMINANT of the live basal
    area, else None (mixed plots, no live trees, unidentified "other" codes). Labels found in only one of train / test are
    also None (DATASET_INGESTION.md: publish classes with at least 1 row in each)."""
    names = pd.read_parquet(DERIVED / "trees_metric.parquet", columns=["SPECIES", "scientific_name"]).drop_duplicates()
    names = names[~names.scientific_name.str.startswith("Other")].set_index("SPECIES").scientific_name
    lab = d.top_species.map(names.str.split().str[:2].str.join(" ")).where(d.top_species_ba_fraction >= MIN_DOMINANT)
    n = pd.crosstab(lab, d.test_split)
    one_split = n.index[(n == 0).any(axis=1)]
    print(f"[06] dominant_species: {int(lab.notna().sum())} plots with a species >= {MIN_DOMINANT:.0%}; in one split only, "
          f"label removed: {n.loc[one_split].sum(axis=1).to_dict()}")
    return lab.mask(lab.isin(one_split)).astype(object).where(lambda x: x.notna(), None)


def unit(col):
    """Unit of a target column, from its name."""
    return next(v for k, v in UNITS.items() if col.endswith(k))


def main(out):
    """Filter the paired plots, write the eval table, target list, split counts and exclusion points."""
    out.mkdir(parents=True, exist_ok=True)
    spec = yaml.safe_load((HERE / "targets.yaml").read_text())["targets"]
    targets = [t["column"] for t in spec]
    d = pd.read_parquet(DERIVED / "plots_matched.parquet")
    # as ofo_trees: conifer share of the live basal area of known species, NaN if > 10% of live basal area is unknown
    known = d.conifer_ba_m2ha + d.hardwood_ba_m2ha
    frac = (d.conifer_ba_m2ha / known).where(known >= 0.9 * d.live_ba_m2ha)
    print(f"[06] conifer_ba_fraction: {int((d.live_ba_m2ha > 0).sum() - frac.notna().sum())} of the covered plots set to NaN "
          "(> 10% of live basal area of unknown species)")
    d["conifer_ba_fraction"] = frac
    missing = [t for t in targets if t not in d]
    assert not missing, f"targets.yaml names columns not in plots_matched: {missing}"
    unknown = set(DROP_PROJECTS) - set(d.project)
    assert not unknown, f"DROP_PROJECTS: no such project {unknown}"
    steps = [("paired with lidar", d)]
    for label, keep in [(f"lidar gap <= {MAX_GAP} y", lambda x: x.year_diff_AWS <= MAX_GAP),
                        ("no suspect tally", lambda x: ~x.suspect_tally.astype(bool)),
                        (f"not in {DROP_PROJECTS}", lambda x: ~x.project.isin(DROP_PROJECTS)),
                        ("at least one target", lambda x: x[targets].notna().any(axis=1))]:
        steps.append((label, steps[-1][1][keep(steps[-1][1])]))
    for label, x in steps:
        print(f"[06] {label}: {len(x)}")
    d = steps[-1][1].sort_values("plot_id").reset_index(drop=True)
    assert not d.plot_id.duplicated().any() and not d.als_site_id.duplicated().any()
    assert (d.n_subplots == 1).all(), "multi-subplot plots: one disc of the subplot radius does not cover them"
    d["radius_m"] = d.plot_radius_m.round(1)
    d = d.rename(columns={"dominant_species": "top_species", "dominant_species_ba_fraction": "top_species_ba_fraction"})
    d["dominant_species"] = dominant_species(d)
    cols = ["plot_id", "lat", "lon", "year", "radius_m"] + targets + ["test_split"]
    d = d[cols + [c for c in META + LIDAR if c not in cols]]
    d.to_parquet(out / "pnw_cms_eval.parquet", index=False)

    ex = pd.read_parquet(DERIVED / "plots_metric.parquet")[["lat", "lon"]].drop_duplicates()
    ex.to_parquet(out / "pnw_cms_all_plots.parquet", index=False)

    tr, te = ~d.test_split, d.test_split
    t = pd.DataFrame(spec)
    t.insert(1, "unit", t.column.map(unit))
    t["n_train"] = [int(d.loc[tr, c].notna().sum()) for c in targets]
    t["n_test"] = [int(d.loc[te, c].notna().sum()) for c in targets]
    t["frac_zero"] = [round(float((d[c].dropna() == 0).mean()), 3) for c in targets]
    t.to_csv(out / "targets.csv", index=False)
    ds = pd.crosstab(d.dominant_species, d.test_split).rename(columns={False: "train", True: "test"})
    ds = ds.assign(total=ds.sum(axis=1)).sort_values("total", ascending=False)
    ds.to_csv(out / "dominant_species_counts.csv")
    print(ds.to_string())
    sp = d.groupby(["project", "test_split"]).size().unstack(fill_value=0).rename(columns={False: "train", True: "test"})
    sp.to_csv(out / "split_projects.csv")
    gap = d.year.clip(2017, 2025) - d.year  # as eagle_bench.tasks.load_task sets emb_year
    gc = pd.crosstab(gap.rename("gap_years"), d.test_split).rename(columns={False: "train", True: "test"})
    gc.to_csv(out / "imagery_year_gap.csv")
    print(f"[06] AlphaEarth year minus survey year: median {gap.median():.0f}, range {gap.min()}-{gap.max()}")
    print(f"[06] {len(d)} plots (train {int(tr.sum())}, test {int(te.sum())}, test share {te.mean():.2f}); "
          f"{len(ex)} exclusion points -> {out}")
    print(t[["column", "unit", "group", "n_train", "n_test", "frac_zero"]].to_string(index=False))
    print(sp.to_string())
    print("[06] plots per radius_m:", d.radius_m.value_counts().sort_index().to_dict())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "datasets/PNW_CMS_eval")
    main(ap.parse_args().out)
