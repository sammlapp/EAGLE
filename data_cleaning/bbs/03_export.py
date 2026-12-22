"""Stage 3: BBS evaluation table, one row per route (= one lidar cookie), species occurrence pooled over survey years.

Input: datasets/raw/BBS/derived/route_years_als_available.parquet (stage 2, then the lidar check: one row per survey with
acceptable start weather within +/-3 years of the route's 3DEP product, routes with usable lidar only) and the stop-1
counts and species list of stage 1.
Every route has one location, one 3DEP product and one split (asserted).

Output, datasets/BBS_eval/:
  bbs_eval.parquet           one row per route:
    RouteID, lat, lon          route start point
    year                       survey year, the rounded MEAN of the route's survey years (reference year for imagery)
    year_mean, first_year, last_year, n_years   the survey years pooled into the labels
    product_name_AWS, collection_year_AWS       the route's 3DEP product and its collection year (kept separate from `year`)
    year_diff_AWS              |year - collection_year_AWS|;  year_diff_AWS_max = largest gap over the pooled surveys (<= 3)
    als_site_id, als_n_points  cookie id and point count
    test_split                 True = test (unit split by route)
    occ__<species>             1 if the species was counted at stop 1 in any pooled survey year, else 0
  species_summary.csv        routes with each species, and prevalence, per split
  figures/                   map, years and gaps, species prevalence
and the last rows of catalog/filter_counts.csv.

Taxa not identified to species ("unid."), hybrids, subspecies forms ("(Oregon Junco) Dark-eyed Junco") and forms of hybrids
are dropped, as are species absent from every route. Stricter species sets (>= N routes per split) are an evaluation setting.

    pixi run python data_cleaning/bbs/03_export.py
"""
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets/BBS_eval/data"
DERIVED = ROOT / "datasets/raw/BBS/derived"
OUT = ROOT / "datasets/BBS_eval"
CAT = Path(__file__).parent / "catalog"
MAX_YEAR_DIFF = 3
ROUTE_KEYS = ["lat", "lon", "product_name_AWS", "collection_year_AWS", "test_split", "als_site_id", "als_n_points"]


def is_non_species(name):
    """Unidentified, hybrid, subspecies form or hybrid-form taxon: 'unid. X', 'hybrid A x B', '(Form) Species',
    "Brewster's Warbler (A x B)"."""
    return "unid" in name.lower() or name.startswith(("hybrid ", "(")) or " x " in name


def occurrence(surveys):
    """0/1 table (index RouteID, one column per species in AOU order): counted at stop 1 in any of `surveys`."""
    c = pd.read_parquet(DATA / "50-StopData_Stop1.parquet", columns=["RouteDataID", "AOU", "Stop1"])
    c = c[(c.Stop1 > 0) & c.RouteDataID.isin(surveys.RouteDataID)].merge(surveys[["RouteDataID", "RouteID"]], on="RouteDataID")
    names = pd.read_parquet(DATA / "SpeciesList.parquet").set_index("AOU").English_Common_Name.str.strip()
    assert c.AOU.isin(names.index).all() and names.is_unique
    keep = names[~names.map(is_non_species)]
    seen = c.AOU.nunique()
    c = c[c.AOU.isin(keep.index)]
    occ = pd.crosstab(c.RouteID, c.AOU).gt(0).astype(np.int8)
    occ = occ.reindex(sorted(surveys.RouteID.unique()), fill_value=0)  # routes where nothing was counted: all 0
    print(f"{seen} taxa counted at stop 1, {seen - occ.shape[1]} dropped (unidentified, hybrid, form)")
    return occ.rename(columns=lambda a: f"occ__{names[a]}").rename_axis(columns=None)


def figures(out, s):
    """Write the split map, the year / gap histograms and the species prevalence figure."""
    fig_dir = OUT / "figures"
    fig_dir.mkdir(exist_ok=True)
    sides = [("train", ~out.test_split, "tab:blue"), ("test", out.test_split, "tab:orange")]
    fig, ax = plt.subplots(figsize=(10, 6))
    for name, m, color in sides:
        ax.scatter(out.lon[m], out.lat[m], s=5, alpha=0.6, color=color, label=f"{name} ({int(m.sum())})")
    ax.set(xlabel="longitude", ylabel="latitude", title="BBS routes (start points) by split")
    ax.set_aspect(1.3)
    ax.legend()
    fig.savefig(fig_dir / "01_map_split.png", dpi=150, bbox_inches="tight")

    fig, axes = plt.subplots(1, 3, figsize=(14, 3.8))
    for ax, col, title in zip(axes, ["collection_year_AWS", "n_years", "year_diff_AWS"],
                              ["3DEP collection year", "survey years pooled per route", "|mean survey year - lidar year|"]):
        pd.crosstab(out[col], out.test_split.map({False: "train", True: "test"}))[["train", "test"]].plot.bar(
            ax=ax, stacked=True, color=["tab:blue", "tab:orange"])
        ax.set(title=title, xlabel="", ylabel="routes")
    fig.tight_layout()
    fig.savefig(fig_dir / "02_years_and_year_gap.png", dpi=150)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    for name, color in (("train", "tab:blue"), ("test", "tab:orange")):
        v = np.sort(s[f"n_{name}"].to_numpy())[::-1]
        ax.plot(np.arange(1, len(v) + 1), np.maximum(v, 0.5), color=color, label=name)
    ax.axhline(20, color="grey", ls="--", lw=1, label="20 routes")
    ax.set(yscale="log", xlabel="species rank", ylabel="routes with the species (0 drawn at 0.5)", title="BBS species prevalence")
    ax.legend()
    fig.savefig(fig_dir / "03_species_prevalence.png", dpi=150, bbox_inches="tight")


def main():
    """Pool surveys to routes, write the table, species summary, counts and figures."""
    d = pd.read_parquet(DERIVED / "route_years_als_available.parquet")
    g = d.groupby("RouteID")
    assert (g[ROUTE_KEYS].nunique() == 1).all().all(), "a route has more than one location, product, cookie or split"
    r = g[ROUTE_KEYS].first()
    r["year_mean"] = g.year.mean()
    r["year"] = r.year_mean.round().astype(int)
    r["first_year"], r["last_year"], r["n_years"] = g.year.min(), g.year.max(), g.year.nunique()
    r["year_diff_AWS_max"] = g.year_diff_AWS.max().astype(float)
    r["year_diff_AWS"] = (r.year - r.collection_year_AWS).abs()
    assert r.year_diff_AWS_max.max() <= MAX_YEAR_DIFF

    occ = occurrence(d)
    cols = ["lat", "lon", "year", "year_mean", "first_year", "last_year", "n_years", "product_name_AWS",
            "collection_year_AWS", "year_diff_AWS", "year_diff_AWS_max", "als_site_id", "als_n_points", "test_split"]
    out = r[cols].join(occ).reset_index()
    out.to_parquet(OUT / "bbs_eval.parquet", index=False)

    te = out.test_split.to_numpy()
    s = pd.DataFrame({"species": [c[5:] for c in occ.columns], "n_train": occ[~te].sum().to_numpy(),
                      "n_test": occ[te].sum().to_numpy()})
    s["prevalence_train"] = (s.n_train / (~te).sum()).round(4)
    s["prevalence_test"] = (s.n_test / te.sum()).round(4)
    s.to_csv(OUT / "species_summary.csv", index=False)

    fc = pd.read_csv(CAT / "filter_counts.csv")
    fc = fc[~fc.step.str.startswith("5.")]  # rerun: replace this script's row
    last = fc.iloc[-1]
    fc.loc[len(fc)] = ["5. usable lidar (cookie with >= 1000 points)", len(out), len(d), last.n_routes - len(out),
                       last.n_surveys - len(d)]
    fc.to_csv(CAT / "filter_counts.csv", index=False)
    figures(out, s)

    ok = ((s.n_train >= 20) & (s.n_test >= 20) & ((~te).sum() - s.n_train >= 20) & (te.sum() - s.n_test >= 20)).sum()
    print(f"{len(d)} route-years -> {len(out)} routes ({(~te).sum()} train / {te.sum()} test); {occ.shape[1]} species, "
          f"{ok} with >= 20 presences and absences in both splits; years per route median {int(r.n_years.median())}")


if __name__ == "__main__":
    main()
