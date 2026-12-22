"""Registry of evaluation tables (datasets/registry.yaml): paths and column names in one place.

    from eagle_als import registry
    spec = registry.get("lfrdb")             # dict: path, lat, lon, year, id, split, ...
    df = registry.read("lfrdb")              # the table
    is_test = registry.is_test(df, spec)     # bool Series, whatever the table's split column looks like
    registry.eval_sites()                    # [(path, lat_col, lon_col), ...] for pre-training exclusion
    registry.row_footprints(df, "pnw_cms")   # footprint of each row, e.g. "r11.3" or "s20" (eagle_als.footprint)
    registry.targets("blm_aim")              # regression target columns (from the CSV the entry's `targets` names)
"""

from pathlib import Path

import pandas as pd
import yaml

from eagle_als import footprint
from eagle_als.sites import read_table

REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = REPO_ROOT / "datasets/registry.yaml"
DEFAULT_RADIUS = 50.0  # metres, for tables without a `radius` (documented in registry.yaml)


def load_registry():
    """The whole registry: {table name: spec dict}, in file order."""
    return yaml.safe_load(REGISTRY_PATH.read_text())


def get(name):
    """Spec dict of table `name` (path, lat, lon, year, split, radius / side, ...); `als_id` defaults to "als_site_id"."""
    reg = load_registry()
    if name not in reg:
        raise KeyError(f"{name!r} is not in datasets/registry.yaml (known: {', '.join(reg)})")
    return {"als_id": "als_site_id", **reg[name]}


def read(name, columns=None):
    """Table `name` as a plain DataFrame (parquet, CSV or vector file; a geometry column is dropped)."""
    path = REPO_ROOT / get(name)["path"]
    if path.suffix == ".parquet":
        return pd.read_parquet(path, columns=columns)
    df = pd.DataFrame(read_table(path).drop(columns="geometry", errors="ignore"))
    return df if columns is None else df[columns]


def is_test(df, spec):
    """Bool Series: the test rows of `df` by the spec's `split` rule (col + test value: a bool, a value or a list)."""
    col, test = spec["split"]["col"], spec["split"]["test"]
    if isinstance(test, bool):
        return df[col].astype(bool)
    return df[col].isin(test if isinstance(test, list) else [test])


def eval_sites():
    """(path, lat_col, lon_col) for every registered table; the format squares.SquareSampler takes. A table with an
    `exclude_path` (all of the dataset's sites, same column names) contributes that file instead of the eval table."""
    return [(s.get("exclude_path", s["path"]), s["lat"], s["lon"]) for s in load_registry().values()]


def targets(name):
    """Regression target columns of table `name`: the `column` column of the CSV its registry entry names (`targets`)."""
    spec = get(name)
    if "targets" not in spec:
        raise KeyError(f"{name!r} has no `targets` in datasets/registry.yaml")
    return pd.read_csv(REPO_ROOT / spec["targets"])["column"].tolist()


def target_groups(name):
    """{target column: reporting group} from the targets CSV's optional `group` column ({} if it has none)."""
    t = pd.read_csv(REPO_ROOT / get(name)["targets"])
    return dict(zip(t["column"], t["group"])) if "group" in t else {}


def table_of_task(task):
    """Registry table of a benchmark task (longest table name that prefixes the task: lfrdb_ecosys -> lfrdb)."""
    reg = load_registry()
    table = max((k for k in reg if task.startswith(k)), key=len, default=None)
    if table is None:
        raise KeyError(f"task {task!r} matches no table in datasets/registry.yaml")
    return table


def has_footprint(spec):
    """Whether a registry entry gives its plot size (else its rows fall back to a disc of DEFAULT_RADIUS)."""
    return any(k in spec for k in ("radius", "radius_col", "side", "side_col"))


def row_footprints(df, table, default=DEFAULT_RADIUS):
    """Footprint string (eagle_als.footprint) of every row of `df` (rows of registry table `table`), as a Series.

    `shape: circle` (default) reads `radius` / `radius_col`, `shape: square` reads `side` / `side_col` and `rotation_col`.
    A size column is used per row, with the table's one size where it is null. Raises on keys that do not belong to the
    shape, a missing column, a size <= 0, a null rotation, a square without a size, or null sizes without a table size to
    fall back on (a plot survey's missing plot size should not silently become the 50 m default).
    """
    spec = load_registry()[table]
    shape = spec.get("shape", "circle")
    if shape not in ("circle", "square"):
        raise ValueError(f"{table}: shape must be circle or square, got {shape!r}")
    key = {"circle": "radius", "square": "side"}[shape]
    wrong = {"circle": ("side", "side_col", "rotation_col"), "square": ("radius", "radius_col")}[shape]
    if any(k in spec for k in wrong):
        raise ValueError(f"{table}: {[k for k in wrong if k in spec]} do not apply to shape {shape}")
    for c in (spec.get(f"{key}_col"), spec.get("rotation_col")):
        if c is not None and c not in df:
            raise KeyError(f"{table}: {c!r} is not a column of the table")
    one = spec.get(key)
    if one is None and shape == "circle" and "radius_col" not in spec:
        one = default
    if f"{key}_col" in spec:
        size = df[spec[f"{key}_col"]].astype(float)
        if one is not None:
            size = size.fillna(float(one))
    elif one is not None:
        size = pd.Series(float(one), index=df.index)
    else:
        raise ValueError(f"{table}: shape square needs `side` or `side_col`")
    if size.isna().any():
        raise ValueError(f"{table}: {int(size.isna().sum())} rows without a {key} and no table {key} to use for them")
    if (size.round(footprint.DECIMALS) <= 0).any():
        raise ValueError(f"{table}: rows with {key} <= 0")
    rotation = df[spec["rotation_col"]].astype(float) if "rotation_col" in spec else pd.Series(0.0, index=df.index)
    if rotation.isna().any():
        raise ValueError(f"{table}: {int(rotation.isna().sum())} rows without {spec['rotation_col']!r}")
    return pd.Series([footprint.make(shape, s, a) for s, a in zip(size, rotation)], index=df.index, dtype=object)
