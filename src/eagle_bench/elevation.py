"""Ground elevation (m) at the benchmark locations, from public elevation models through Google Earth Engine.

Used by the nearest-neighbour location baseline (06_location_baseline.py --knn). A location's elevation comes from the
USGS 3DEP 10 m model; where that has no value (outside its coverage), from the global Copernicus GLO-30 model; where neither
has one (open water), it is 0. `source` records which. Table: <features>/elevation/part_<n>.parquet with
key ("lat_lon", 6 decimals), lat, lon, elevation, source; written by 17_extract_elevation_ee.py.
"""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

DEM_3DEP, DEM_GLOBAL = "USGS/3DEP/10m_collection", "COPERNICUS/DEM/GLO30_2024_1"
NODATA = -9999.0


def point_key(df):
    """Key of a location: latitude and longitude with 6 decimals (~0.1 m)."""
    return df["lat"].map("{:.6f}".format) + "_" + df["lon"].map("{:.6f}".format)


def sample(points, batch_size=1000, workers=8):
    """DataFrame key, lat, lon, elevation, source for `points` (needs key, lat, lon). Needs an initialized `ee`."""
    import ee

    from eagle_bench.aef_ee import sample_regions

    def band(collection, name, out):
        """Mosaic of one elevation band, NODATA where it has no value (sampleRegions drops rows with masked pixels)."""
        return ee.ImageCollection(collection).select(name).mosaic().unmask(NODATA).toFloat().rename(out)

    img = ee.Image.cat(band(DEM_3DEP, "elevation", "dem3dep"), band(DEM_GLOBAL, "DEM", "glo30"))
    batches = [points.iloc[s : s + batch_size] for s in range(0, len(points), batch_size)]
    with ThreadPoolExecutor(workers) as ex:  # each -> DataFrame key, dem3dep, glo30
        res = pd.concat(list(ex.map(lambda b: sample_regions(b, img, ["dem3dep", "glo30"], "elevation"), batches)))
    out = points[["key", "lat", "lon"]].merge(res, on="key", how="left", validate="one_to_one")
    if out["glo30"].isna().any():
        raise RuntimeError(f"Earth Engine returned no row for {int(out['glo30'].isna().sum())} points")
    has_3dep, has_global = out["dem3dep"] > NODATA + 1, out["glo30"] > NODATA + 1
    out["elevation"] = np.where(has_3dep, out["dem3dep"], np.where(has_global, out["glo30"], 0.0))
    out["source"] = np.where(has_3dep, "3dep_10m", np.where(has_global, "glo30", "none"))
    return out[["key", "lat", "lon", "elevation", "source"]]


def load(directory):
    """All sampled locations in `directory` (empty DataFrame if there are none)."""
    files = sorted(Path(directory).glob("part_*.parquet"))
    return pd.concat([pd.read_parquet(f) for f in files], ignore_index=True) if files else pd.DataFrame()


def matrix_for(task_df, table):
    """(n,) elevation of each row of `task_df` from the table of `load`; NaN where the location was not sampled."""
    if table.empty:
        return np.full(len(task_df), np.nan)
    return table.drop_duplicates("key").set_index("key")["elevation"].reindex(point_key(task_df)).to_numpy(float)
