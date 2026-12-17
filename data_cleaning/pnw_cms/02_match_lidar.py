"""Pair PNW CMS plots with streamable lidar: USGS 3DEP and NOAA Digital Coast EPTs (eagle_als.match, user 2026-12-17).

Lidar sources: `match_3dep(..., sources=("AWS", "NOAA"))`: nearest year over 3DEP (s3://usgs-lidar-public) and NOAA
Digital Coast (s3://noaa-nos-coastal-lidar-pds, NOAA_DC_<id>), tie -> 3DEP; `lidar_source` says which. Plots whose only
lidar within the gap is plain LAZ tiles (USGS legacy projects, OpenTopography) are not paired here and are dropped from
the task (user decision 2026-12-17); 04_lidar_sources.py lists them (catalog/dropped_laz_only_plots.csv).
Input: datasets/raw/PNW_CMS/derived/plots_metric.parquet (01). One lookup per plot (lat, lon, inventory year).
Outputs: derived/plots_matched.parquet (covered plots with product_name_AWS, collection_year_AWS, year_diff_AWS,
signed_year_diff, lidar_source, als_site_id, provisional test_split), derived/als_sites.parquet (cookie sites of |gap| <= 3 y),
catalog/year_gap_counts.csv (N = 0..5, per split), catalog/match_by_project.csv (coverage, gap, and whether the
matched product is the provider's own lidar acquisition: collection year within 1 y of LIDAR_YEAR).
The split is the standard stable spatial split (eagle_als.splits, 0.25 degree blocks), grouped by location so the
MoscowMtn 2003 / 2009 remeasurements of one plot stay together. It is provisional until the table is exported.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from eagle_als.match import gap_counts, match_3dep
from eagle_als.splits import spatial_split

RAW = Path("datasets/raw/PNW_CMS")
CAT = Path("data_cleaning/pnw_cms/catalog")
MAX_GAP = 3


def main():
    """Match, write gap counts and the per-project match report, save the matched table and cookie sites."""
    p = pd.read_parquet(RAW / "derived/plots_metric.parquet")
    # location group: remeasured plots (MoscowMtn2003 vs 2009, < 2 m apart) share the rounded 4-decimal location
    p["loc_group"] = p.lat.round(4).astype(str) + "_" + p.lon.round(4).astype(str)
    p["test_split"], p["split_block"] = spatial_split(p, "lat", "lon", group="loc_group")
    matched, _ = match_3dep(p, "lat", "lon", "year", sources=("AWS", "NOAA"))  # covered rows + lidar columns
    gaps = gap_counts(matched, "test_split")
    gaps.insert(1, "n_plots_total", len(p))
    gaps.to_csv(CAT / "year_gap_counts.csv", index=False)
    # flights can span two calendar years (start year recorded), so allow 1 y
    matched["same_acquisition_year"] = (matched.collection_year_AWS - matched.source_lidar_year).abs() <= 1
    matched.to_parquet(RAW / "derived/plots_matched.parquet", index=False)

    g = matched.groupby("project")
    rep = pd.DataFrame({
        "n_plots": p.groupby("project").size(),
        "n_covered": g.size(),
        "n_gap_le3": g.year_diff_AWS.apply(lambda x: int((x <= MAX_GAP).sum())),
        "n_gap_le3_noaa": g.apply(lambda x: int(((x.year_diff_AWS <= MAX_GAP) & (x.lidar_source == "noaa_dc")).sum())),
        "gap_median": g.year_diff_AWS.median(),
        "source_lidar_years": p.groupby("project").source_lidar_year.agg(lambda x: ",".join(map(str, sorted(set(x))))),
        "lidar_years": g.collection_year_AWS.agg(lambda x: ",".join(map(str, sorted(set(x))))),
        "n_same_year_as_source": g.same_acquisition_year.sum(),
        "lidar_products": g.product_name_AWS.agg(lambda x: "; ".join(sorted(set(x)))),
    }).fillna({"n_covered": 0, "n_gap_le3": 0, "n_gap_le3_noaa": 0, "n_same_year_as_source": 0})
    rep.to_csv(CAT / "match_by_project.csv")

    ev = matched[matched.year_diff_AWS <= MAX_GAP]
    s = ev[["als_site_id", "lat", "lon", "product_name_AWS"]].drop_duplicates("als_site_id").assign(dataset="pnw_cms")
    s.to_parquet(RAW / "derived/als_sites.parquet", index=False)
    pd.set_option("display.width", 250)
    print(gaps.to_string(index=False))
    print(rep.drop(columns="lidar_products").to_string())
    print(f"[02] {len(ev)} plots with |gap| <= {MAX_GAP} (test share {ev.test_split.mean():.2f}; {ev.lidar_source.value_counts().to_dict()}); "
          f"{len(s)} cookie sites -> {RAW / 'derived/als_sites.parquet'}")


if __name__ == "__main__":
    main()
