"""Match labeled locations to the 3DEP lidar product closest in time (the one place this logic lives).

    from eagle_als.match import match_3dep, apply_year_gap
    matched, gaps = match_3dep(df, "lat", "lon", "year")      # every covered row, with its gap
    eval_df = apply_year_gap(matched, 3)                       # the evaluation table: |gap| <= N

Adds `product_name_AWS`, `collection_year_AWS`, `year_diff_AWS` (absolute gap, years), `signed_year_diff`
(collection year minus survey year; negative = lidar flown before the survey) and `als_site_id`. One 3DEP lookup
per unique (lat, lon, year). A lookup that raises (a footprint without a collection year) counts as no match.
`gaps` is the table to save as catalog/year_gap_counts.csv: rows surviving for N = 0..5.

Coverage edge case (accepted, user 2026-11-12): a site is matched to a product whose footprint polygon contains it, and
footprints are coarser than the point clouds, so at collection edges the cookie can hold few or no points around the site
(benchmark eval cache: 436 of 82,160 cookies have no point within 50 m, 1,702 have < 50% of the 3DEP minimum density).
Such sites are not rematched; eagle_als.cookie_qc flags them (scripts/baseline_eval/10_cookie_qc.py).

Other EPT sources (opt-in, `sources=("AWS", "NOAA")`): NOAA Digital Coast EPTs (datasets/NOAA_digital_coast/,
names NOAA_DC_<id>; many older state / USFS / BLM flights that never reached 3DEP; also on AWS S3, so the column names
stay `*_AWS`). The nearest year over all sources wins; on a tie the earlier source in `sources` wins (3DEP first).
`lidar_source` records which ("usgs_3dep" or "noaa_dc"); eagle_als.fetch reads both. Source differences (noise classes,
density, returns): data_cleaning/LIDAR_SOURCES.md. Default stays 3DEP only, so existing tables do not change.

Pooled labels (eBird encounter rates, long-term counts) have no single survey year; compute the gap to the pooled
period yourself, as in data_cleaning/satbird/02_filter_and_match_als.py, and document the rule.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

from eagle_als.sites import add_site_ids

_3DEP = str(Path(__file__).resolve().parents[1] / "streaming/3dep")
GAP_RANGE = range(0, 6)


def _lookup():
    """get_als.get_nearest_year_product from src/streaming/3dep (not a package, so it is imported by path)."""
    if _3DEP not in sys.path:
        sys.path.insert(0, _3DEP)
    from get_als import get_nearest_year_product

    return get_nearest_year_product


def _noaa_nearest(keys, lat_col, lon_col, year_col, source="AWS"):
    """Nearest-year NOAA Digital Coast EPT per (lat, lon, year) key. Returns a DataFrame aligned to `keys`
    (product_name_<source>, collection_year_<source>, year_diff_<source>; NaN where no NOAA footprint has a year)."""
    import geopandas as gpd

    from eagle_als.fetch import noaa_index

    idx = noaa_index().reset_index()
    idx = idx[idx.collection_year.notna()]  # topobathy collections stay: they cover land too (fetch drops classes 40-45)
    k = keys.reset_index(drop=True)
    g = gpd.GeoDataFrame(k, geometry=gpd.points_from_xy(k[lon_col], k[lat_col]), crs=4326)
    j = gpd.sjoin(g, idx[["name", "collection_year", "geometry"]], predicate="within")
    j["gap"] = (j.collection_year - j[year_col].round()).abs()
    j = j.sort_values(["gap", "collection_year"]).loc[lambda x: ~x.index.duplicated()]  # tie -> earlier flight
    out = pd.DataFrame(index=k.index, columns=[f"product_name_{source}", f"collection_year_{source}",
                                               f"year_diff_{source}"], dtype=object)
    out.loc[j.index, f"product_name_{source}"] = j["name"]
    out.loc[j.index, f"collection_year_{source}"] = j.collection_year
    out.loc[j.index, f"year_diff_{source}"] = j.gap
    return out


def match_3dep(df, lat_col="lat", lon_col="lon", year_col="year", source="AWS", split_col=None, sources=("AWS",)):
    """Returns (matched, gap_counts). `matched` keeps the covered rows of `df` (input row order and index);
    rows with no footprint or a missing year are dropped. split_col (e.g. "test_split") adds per-split counts.
    sources: ("AWS",) = USGS 3DEP only (default); ("AWS", "NOAA") also NOAA Digital Coast EPTs (module docstring)."""
    find = _lookup()
    d = df.copy()
    keys = d[[lat_col, lon_col, year_col]].dropna().drop_duplicates()
    rows = []
    for la, lo, yr in keys.itertuples(index=False):
        try:
            # -> Series (product_name_<source>, collection_year_<source>, year_diff_<source>, ...) or None if uncovered
            r = find(float(la), float(lo), int(round(yr)), source=source)
        except Exception:  # footprint without a collection year, bad geometry, ...
            r = None
        rows.append(r or {})
    hits = pd.concat([keys.reset_index(drop=True), pd.DataFrame(rows, index=range(len(keys)))], axis=1)
    need = [f"product_name_{source}", f"collection_year_{source}", f"year_diff_{source}"]
    for c in need:
        if c not in hits:
            hits[c] = np.nan
    hits["lidar_source"] = np.where(hits[need[0]].notna(), "usgs_3dep", None)
    if "NOAA" in sources:
        nz = _noaa_nearest(keys, lat_col, lon_col, year_col, source)
        gap_3dep = pd.to_numeric(hits[need[2]], errors="coerce")
        gap_noaa = pd.to_numeric(nz[need[2]], errors="coerce")
        noaa_first = list(sources).index("NOAA") < list(sources).index("AWS") if "AWS" in sources else True
        better = gap_noaa.notna() & (gap_3dep.isna() | (gap_noaa < gap_3dep) | ((gap_noaa == gap_3dep) & noaa_first))
        if "AWS" not in sources:
            hits.loc[:, need] = np.nan
            hits["lidar_source"] = None
        hits.loc[better, need] = nz.loc[better, need].to_numpy()
        hits.loc[better, "lidar_source"] = "noaa_dc"
        print(f"[match_3dep] NOAA Digital Coast chosen for {int(better.sum())} of {len(keys)} locations")
    n_in = len(d)
    d = d.reset_index().merge(hits, on=[lat_col, lon_col, year_col], how="left").set_index("index")
    d.index.name = df.index.name
    d = d[d[need[0]].notna()].copy()
    d[need[1]] = d[need[1]].astype(int)
    d[need[2]] = d[need[2]].astype(int)
    d["signed_year_diff"] = d[need[1]] - d[year_col].round().astype(int)
    d = add_site_ids(d, lat_col, lon_col, tile_col=need[0])
    print(f"[match_3dep] {len(d)} of {n_in} rows covered by a lidar product with a collection year")
    return d, gap_counts(d, split_col, f"year_diff_{source}")


def gap_counts(d, split_col=None, gap_col="year_diff_AWS"):
    """Rows of `d` with year gap <= N for N in GAP_RANGE (and per split with `split_col`)."""
    out = pd.DataFrame({"max_year_diff_N": list(GAP_RANGE), "n_rows": [int((d[gap_col] <= n).sum()) for n in GAP_RANGE]})
    if split_col:
        for val, name in ((False, "n_train"), (True, "n_test")):
            sub = d[d[split_col] == val]
            out[name] = [int((sub[gap_col] <= n).sum()) for n in GAP_RANGE]
    return out


def apply_year_gap(matched, max_year_diff=3, gap_col="year_diff_AWS"):
    """The evaluation rows: gap <= max_year_diff (3 is the protocol default; document any other)."""
    return matched[matched[gap_col] <= max_year_diff].copy()


def footprint_candidates(df, lat_col="lat", lon_col="lon", year_col="year", max_year_diff=3, sources=("AWS", "NOAA")):
    """Every lidar product whose footprint contains a row's location, flown within `max_year_diff` years of its year.

    Opt-in fallback for tasks that rematch sites whose nearest-year cookie is empty (collection edges, see the module
    docstring); match_3dep is unchanged and stays the default for every table. Returns one row per (input row, product):
    the input index as `row`, `product_name_AWS`, `collection_year_AWS`, `year_diff_AWS` (absolute gap), `lidar_source`
    ("usgs_3dep" or "noaa_dc"). First user: data_cleaning/neon_vst/03_match_lidar.py (2026-12-21).
    """
    import geopandas as gpd

    from eagle_als.fetch import noaa_index, tile_index

    fps = []
    if "AWS" in sources:
        a = tile_index().reset_index()
        fps.append(a[["name", "collection_year", "geometry"]].assign(lidar_source="usgs_3dep"))
    if "NOAA" in sources:
        n = noaa_index().reset_index()
        n = n[n.collection_year.notna()].to_crs(fps[0].crs if fps else n.crs)
        fps.append(n[["name", "collection_year", "geometry"]].assign(lidar_source="noaa_dc"))
    fp = gpd.GeoDataFrame(pd.concat(fps, ignore_index=True), crs=fps[0].crs)
    d = df[[lat_col, lon_col, year_col]].dropna()
    g = gpd.GeoDataFrame({"row": d.index, "year": d[year_col].to_numpy()},
                         geometry=gpd.points_from_xy(d[lon_col], d[lat_col]), crs=4326).to_crs(fp.crs)
    j = gpd.sjoin(g, fp, predicate="within")
    j["year_diff_AWS"] = (j.collection_year - j.year.round()).abs()
    j = j[j.year_diff_AWS <= max_year_diff]
    return pd.DataFrame({"row": j.row.to_numpy(), "product_name_AWS": j.name.to_numpy(),
                         "collection_year_AWS": j.collection_year.astype(int).to_numpy(),
                         "year_diff_AWS": j.year_diff_AWS.astype(int).to_numpy(),
                         "lidar_source": j.lidar_source.to_numpy()})
