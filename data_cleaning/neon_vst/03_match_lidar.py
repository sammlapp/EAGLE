"""Pair each plot event with 3DEP (repo standard, eagle_als.match) and with the nearest NEON AOP lidar flight.

Run on Delta 2026-12-17 (1,524 3DEP cookie sites, fetched by job 25430511). Inputs: derived/plot_event_metrics.parquet, NEON AOP availability (neonutilities.list_available_dates
for DP1.30003.001, or catalog/aop_DP3.30015_chm_availability.json). Adds product_name_AWS, collection_year_AWS,
year_diff_AWS, als_site_id (3DEP) and neon_aop_year, neon_aop_month, year_diff_NEON, neon_aop_product (DP1.30003.001).
Writes derived/als_sites.parquet (3DEP cookie sites, |gap| <= 3 y), catalog/year_gap_counts.csv (3DEP) and catalog/year_gap_counts_neon.csv. Rows without 3DEP are kept in the
derived table (the NEON-lidar column can still be used) but not in the 3DEP eval table.
"""
import json
from pathlib import Path
import pandas as pd
from eagle_als.match import match_3dep, gap_counts

RAW = Path("datasets/raw/neon_vst")
CAT = Path("data_cleaning/neon_vst/catalog")

def nearest_aop(site, year, aop):
    """(year, month, |gap|) of the AOP flight closest to `year` at `site`; ties go to the later flight."""
    flights = [(int(m[:4]), int(m[5:7])) for m in aop.get(site, [])]
    if not flights:
        return (None, None, None)
    y, mo = min(flights, key=lambda f: (abs(f[0] - year), -f[0]))
    return (y, mo, abs(y - year))

def main(max_gap=3):
    """Match, report gaps, save the paired table and the 3DEP cookie site table."""
    d = pd.read_parquet(RAW / "derived/plot_event_metrics.parquet")
    aop = json.load(open(CAT / "aop_DP3.30015_chm_availability.json"))
    r = d.apply(lambda x: nearest_aop(x.siteID, x.year, aop), axis=1, result_type="expand")
    d[["neon_aop_year", "neon_aop_month", "year_diff_NEON"]] = r
    d["neon_aop_product"] = "DP1.30003.001"
    matched, gaps = match_3dep(d, "lat", "lon", "year")  # covered rows + 3DEP columns; gaps = rows for N=0..5
    gaps.to_csv(CAT / "year_gap_counts.csv", index=False)
    gap_counts(d.dropna(subset=["year_diff_NEON"]), gap_col="year_diff_NEON").to_csv(CAT / "year_gap_counts_neon.csv", index=False)
    d.merge(matched[["plotID", "eventID", "product_name_AWS", "collection_year_AWS", "year_diff_AWS", "als_site_id"]],
            on=["plotID", "eventID"], how="left").to_parquet(RAW / "derived/plot_event_paired.parquet")
    # 3DEP cookie site table (eagle_als.cache input): one row per (plot centroid, 3DEP product) within --max-gap years.
    # A 100 m cookie around the plot centroid also covers the 20 x 20 m subplots of 40 x 40 m tower plots.
    s = matched[matched.year_diff_AWS <= max_gap][["als_site_id", "lat", "lon", "product_name_AWS"]]
    s = s.drop_duplicates("als_site_id").assign(dataset="neon_vst")
    s.to_parquet(RAW / "derived/als_sites.parquet", index=False)
    print(f"[03] {len(s)} 3DEP cookie sites (|gap| <= {max_gap} y) -> {RAW / 'derived/als_sites.parquet'}")

if __name__ == "__main__":
    main()
