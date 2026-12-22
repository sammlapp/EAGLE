"""Benchmark task definitions: one loader per task, all returning the same `Task` structure.

A task is a table of labeled locations with a fixed train/test split and one or more targets:

    kind="multiclass"   one label column ("label"); strings
    kind="multilabel"   one 0/1 column per class (species occurrence)
    kind="regression"   one numeric column per target (NaN = not measured)

`Task.df` has one row per labeled location with `lat`, `lon`, `year` (survey year), `emb_year` (year of
annual imagery to use: `year` clipped to the range given by `clip_years`, default 2017-2025 for
AlphaEarth), `is_test`, `footprint` (shape, size and angle of the row's plot as a string, e.g. "r11.3" or "s20":
`eagle_als.footprint`, from the registry) and, where the lidar match exists, `als_site_id`. `Task.y` is aligned to `df`.

Every split is the one stored with the dataset (spatial hold-out); nothing here re-splits.
Paths, column names and the split rule come from datasets/registry.yaml (`eagle_als.registry`); a loader only
says which label columns make the task. Add a task by writing a loader and decorating it with `@task("<name>")`.
"""

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from eagle_als import footprint, registry

REPO_ROOT = Path(__file__).resolve().parents[2]
DATASETS = REPO_ROOT / "datasets"

# Datasets ship every class; how many rows a class needs in each of train and test to be scored is a
# parameter of the evaluation (eagle_bench.probes.evaluate(min_count=...)), not of the dataset.

TASKS = {}


@dataclass
class Task:
    """A benchmark task: labeled locations (`df`) and their targets (`y`, same row order as `df`)."""

    name: str
    kind: str  # multiclass | multilabel | regression
    df: pd.DataFrame  # lat, lon, year, emb_year, is_test, footprint, als_site_id (if known)
    y: pd.DataFrame
    description: str = ""
    meta: dict = field(default_factory=dict)

    @property
    def n_train(self):
        """Number of training rows."""
        return int((~self.df["is_test"]).sum())

    @property
    def n_test(self):
        """Number of test rows."""
        return int(self.df["is_test"].sum())


def task(name):
    """Decorator: register a zero-argument loader returning a `Task` under `name` in `TASKS`."""

    def deco(fn):
        TASKS[name] = fn
        return fn

    return deco


def load_task(name, clip_years=(2017, 2025)):
    """Build task `name` and add `emb_year` (survey year rounded and clipped to `clip_years`).

    Returns the `Task` with a 0..n-1 index on `df` and `y`; `meta["frac_year_clipped"]` is the share of rows whose
    imagery year differs from the survey year because of the clipping.
    """
    t = TASKS[name]()
    lo, hi = clip_years
    t.df["emb_year"] = t.df["year"].round().clip(lo, hi).astype(int)
    t.meta["frac_year_clipped"] = float((t.df["year"].round() != t.df["emb_year"]).mean())
    t.df = t.df.reset_index(drop=True)
    t.y = t.y.reset_index(drop=True)
    return t


def _frame(df, lat, lon, year, is_test, als="als_site_id", extra=()):
    """Standard location frame (lat, lon, year, is_test, footprint[, als_site_id, extra...]) from the named columns of `df`
    (`footprint` is added by `_table`)."""
    out = pd.DataFrame({
        "lat": df[lat].to_numpy(float),
        "lon": df[lon].to_numpy(float),
        "year": df[year].to_numpy(float),
        "is_test": np.asarray(is_test, dtype=bool),
        "footprint": df["footprint"].to_numpy(object),
    })
    if als in df:
        out["als_site_id"] = df[als].to_numpy()
    for c in extra:
        out[c] = df[c].to_numpy()
    return out


def _table(name, query=None):
    """Registry table `name` with its row filter applied: (df, spec, is_test aligned to df). `df` gets a
    `footprint` column, the plot footprint of each row (registry.row_footprints)."""
    spec = registry.get(name)
    df = registry.read(name)
    df = df.assign(footprint=registry.row_footprints(df, name))
    if query is not None:
        df = df.query(query)
    return df, spec, registry.is_test(df, spec)


def _std(df, spec, is_test, year=None):
    """`_frame` with the column names from the registry spec; `year` overrides the spec's year column."""
    return _frame(df, spec["lat"], spec["lon"], year or spec["year"], is_test, als=spec["als_id"])


def _multiclass(name, table, label_col, description, query=None):
    """Build a multiclass Task from the rows of registry table `table` that have a label."""
    df, spec, is_test = _table(table, query)
    keep = df[label_col].notna()
    df, is_test = df[keep], is_test[keep]
    return Task(name, "multiclass", _std(df, spec, is_test.to_numpy()),
                pd.DataFrame({"label": df[label_col].astype(str).to_numpy()}), description)


# --- multiclass tasks: one label column of a registry table ---

@task("nlcd")
def _nlcd():
    return _multiclass("nlcd", "nlcd", "nlcd_class", "NLCD 2021 reference land cover (Level II), class-balanced subset",
                       query="balanced_subset")


# Two coarser, easier versions of `nlcd` on the same points. meta["features_of"]: per-task feature files (NAIP Clay)
# are looked up under that task's name, so no features need to be recomputed.
@task("nlcd_level1")
def _nlcd_level1():
    """NLCD Level I classes (8) of the `nlcd` points."""
    t = _multiclass("nlcd_level1", "nlcd", "nlcd_L1_class", "NLCD 2021 reference land cover, coarse Level I classes "
                    "(same points as nlcd)", query="balanced_subset")
    t.meta["features_of"] = "nlcd"
    return t


@task("nlcd_forest")
def _nlcd_forest():
    """Forest vs non-forest for the `nlcd` points; woody wetlands have no label (ambiguous) and are left out."""
    t = _multiclass("nlcd_forest", "nlcd", "forest_class", "NLCD 2021 reference land cover, forest vs non-forest "
                    "(nlcd points without woody wetlands)", query="balanced_subset")
    t.meta["features_of"] = "nlcd"
    return t


@task("pnw_cms_species")
def _pnw_cms_species():
    """Dominant tree species of the `pnw_cms` plots: the one with >= 60% of the live basal area (USFS Region 1 dominance
    type); plots without one are left out. Label made in data_cleaning/pnw_cms/06_export.py."""
    t = _multiclass("pnw_cms_species", "pnw_cms", "dominant_species", "PNW CMS forest inventory plots (WA, OR, ID): dominant "
                    "tree species (>= 60% of live basal area)")
    t.meta["features_of"] = "pnw_cms"
    return t


@task("lfrdb_ecosys")
def _lfrdb_ecosys():
    return _multiclass("lfrdb_ecosys", "lfrdb", "ecosys", "LANDFIRE reference database: ecological system")


@task("lfrdb_nvc_group")
def _lfrdb_group():
    return _multiclass("lfrdb_nvc_group", "lfrdb", "nvc_group", "LANDFIRE reference database: NVC group")


def _nps(level):
    """NPS VMI plots labelled at NVC `level`; only plots whose vegetation map is on AWS (lidar-matched)."""
    return _multiclass(f"nps_vmi_{level}", "nps_vmi", f"nvc_{level}", f"NPS Vegetation Mapping Inventory plots: NVC {level}",
                       query="product_name_AWS.notna()")


task("nps_vmi_macrogroup")(lambda: _nps("macrogroup"))
task("nps_vmi_group")(lambda: _nps("group"))


def _vegbench(level):
    """VegBench plots labelled at USNVC `level`."""
    return _multiclass(f"vegbench_{level}", "vegbench", f"survey_{level}",
                       f"VegBench survey plots: USNVC {level} (published train/test split; val unused)",
                       query="split in ['train', 'test']")  # the validation split is not used


for _lvl in ("formation", "division", "macrogroup", "group"):
    task(f"vegbench_{_lvl}")(lambda _lvl=_lvl: _vegbench(_lvl))


# --- multilabel tasks: species occurrence, one 0/1 column per species ---

@task("bbs_occurrence")
def _bbs():
    """BBS routes (one row each, one lidar cookie); `occ__<species>` = counted at stop 1 in any survey year."""
    df, spec, is_test = _table("bbs")
    cols = [c for c in df.columns if c.startswith("occ__")]
    return Task("bbs_occurrence", "multilabel", _std(df, spec, is_test), df[cols].astype(np.int8).rename(columns=lambda c: c[5:]),
                "Breeding Bird Survey routes: species occurrence pooled over survey years (year = mean survey year)")


@task("butterflies_occurrence")
def _butterflies():
    """Butterfly count sites. The table has one row per (survey, species), so it is aggregated to one row per site
    (presence over all surveys) before the task is built."""
    df, spec, _ = _table("butterflies")
    df = df[df["count"] > 0]
    sites = df.groupby("EAGLE_site_index").agg(
        lat=(spec["lat"], "first"), lon=(spec["lon"], "first"), year=(spec["year"], "mean"),
        test_split=("test_split", "first"), als_site_id=(spec["als_id"], "first"), footprint=("footprint", "first"))
    y = pd.crosstab(df["EAGLE_site_index"], df["Reported species name"]).reindex(sites.index).gt(0).astype(int)
    sites = sites.reset_index(drop=True)
    return Task("butterflies_occurrence", "multilabel", _frame(sites, "lat", "lon", "year", sites["test_split"]),
                y.reset_index(drop=True),
                "Butterfly count sites: species occurrence over all surveys (site-level; year = mean survey year)")


@task("snapshot_usa_occurrence")
def _snapshot():
    """SnapShot USA camera locations; `occ__<species>` columns, year = midpoint of the deployment years."""
    df, spec, is_test = _table("snapshot_usa")
    df["year"] = (df["first_year"] + df["last_year"]) / 2
    cols = [c for c in df.columns if c.startswith("occ__")]
    return Task("snapshot_usa_occurrence", "multilabel", _std(df, spec, is_test, year="year"),
                df[cols].astype(int).rename(columns=lambda c: c[5:]),
                "SnapShot USA camera-trap locations: species occupancy")


# year = 2022 (the Sentinel-2 year of SatBird); the labels pool 2010-2023 checklists, so the year is a reference only
@task("satbird_winter_occupancy")
def _satbird_winter():
    """SatBird winter hotspots; `occ__<species>` columns hold occupancy (0/1)."""
    df, spec, is_test = _table("satbird_winter", query="split in ['train', 'test']")  # SatBird's validation split is not used
    cols = [c for c in df.columns if c.startswith("occ__")]
    return Task("satbird_winter_occupancy", "multilabel", _std(df, spec, is_test), df[cols].astype(np.int8).rename(columns=lambda c: c[5:]),
                f"SatBird eBird hotspots (USA winter): species occupancy, {len(cols)} species")


@task("satbird_summer_occupancy")
def _satbird_summer():
    """SatBird summer hotspots; `occ__<species>` columns hold occupancy (0/1)."""
    df, spec, is_test = _table("satbird_summer", query="split in ['train', 'test']")  # SatBird's validation split is not used
    cols = [c for c in df.columns if c.startswith("occ__")]
    return Task("satbird_summer_occupancy", "multilabel", _std(df, spec, is_test), df[cols].astype(np.int8).rename(columns=lambda c: c[5:]),
                f"SatBird eBird hotspots (USA summer): species occupancy, {len(cols)} species")


# --- regression tasks: numeric targets listed in the table's targets CSV ---

def _regression(name, table, description, query=None):
    """Regression Task on registry table `table`; targets = the columns listed by its registry `targets` CSV. If that CSV
    has a `group` column, meta["target_groups"] = {target: group} and the probe reports mean R2 per group."""
    df, spec, is_test = _table(table, query)
    return Task(name, "regression", _std(df, spec, is_test), df[registry.targets(table)], description,
                meta={"target_groups": registry.target_groups(table)})


# targets are chosen in data_cleaning/blm_aim/targets.yaml (-> datasets/BLM_AIM_eval/targets.csv)
task("blm_aim")(lambda: _regression("blm_aim", "blm_aim", "BLM AIM LMF rangeland plots: cover (%), heights (cm), species richness"))


# targets are chosen in data_cleaning/ofo/targets.yaml (-> datasets/OFO_trees_eval/targets.csv); one disc of 11-30 m per plot
task("ofo_trees")(lambda: _regression("ofo_trees", "ofo_trees", "Open Forest Observatory plots, 11-30 m discs: basal area by "
                                      "status and group (m2/ha), tree size and density, top height (m)"))


# targets are chosen in data_cleaning/neon_vst/targets.yaml (-> datasets/NEON_vst_eval/targets.csv); one 20 x 20 m unit
# (square footprint) per row, split by NEON site
task("neon_vst")(lambda: _regression("neon_vst", "neon_vst", "NEON vegetation structure, 20 x 20 m units: basal area, "
                                     "tree size, density and inequality, small stems, heights"))


# targets are chosen in data_cleaning/pnw_cms/targets.yaml (-> datasets/PNW_CMS_eval/targets.csv); each plot's own disc
# (11.3-17.9 m)
task("pnw_cms")(lambda: _regression("pnw_cms", "pnw_cms", "PNW CMS forest inventory plots (WA, OR, ID), 11-18 m discs: "
                                    "basal area, conifer share, tree size and density, measured heights"))


# Lidar features use each row's footprint, shrunk to fit the cached cookie (decision 2026-11-12: 100 m for this evaluation
# run; BBS 150 m and SatBird 300 m are capped, see benchmarking_working_doc.md).


def lidar_footprints(df):
    """Footprint of the lidar features of each row of `df` (a Task.df or a `_table` frame): `footprint`, capped to the
    cookie (discs at r100, squares at s141.4)."""
    return df["footprint"].map({k: footprint.cap(k) for k in df["footprint"].unique()})


def lidar_site_footprints():
    """DataFrame (als_site_id, footprint, folder): every (cookie, footprint) pair the benchmark needs. A site used with
    different footprints (by several tables, or by plots of different size) appears once per footprint; two angles of the
    same square size on one cookie would overwrite each other in the feature directory, so they raise."""
    parts = []
    for name in registry.load_registry():
        df, spec, _ = _table(name)
        if spec["als_id"] not in df:
            continue
        d = pd.DataFrame({"als_site_id": df[spec["als_id"]], "footprint": lidar_footprints(df)}).dropna(subset="als_site_id")
        parts.append(d.astype({"als_site_id": str}).drop_duplicates())
    pairs = pd.concat(parts, ignore_index=True).drop_duplicates()
    pairs["folder"] = pairs["footprint"].map(footprint.folder)
    clash = pairs.duplicated(["als_site_id", "folder"])
    if clash.any():
        raise ValueError(f"{int(clash.sum())} cookies need two angles of the same square, e.g. {pairs[clash].iloc[0].to_dict()}")
    return pairs
