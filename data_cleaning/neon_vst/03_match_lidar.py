"""Pair each unit x event with 3DEP (repo standard, eagle_als.match) and the nearest NEON AOP flight, then keep one
event per survey unit.

Inputs: derived/unit_event_metrics.parquet (02), catalog/aop_DP3.30015_chm_availability.json (NEON AOP flight months).
Selection (user, 2026-12-17), one row per unit_id:
  - "3dep": the event closest in time to a 3DEP collection (|gap| <= --max-gap years; ties -> the later survey). Its
    NEON AOP flight is the one nearest that same survey (so both lidar columns describe the same plot record).
  - "aop_only" (no 3DEP within --max-gap): a random event (seed 0) among those surveyed in 2017 or later with a NEON
    AOP flight in the same year (avoids the 2014-2016 legacy paper era). Kept for the later NEON-lidar evaluation;
    not in the 3DEP eval table.
Writes derived/unit_event_paired.parquet (every unit event with its lidar columns), derived/units_selected.parquet
(one row per unit, `lidar_set`), derived/als_sites.parquet (3DEP cookie sites of the "3dep" rows),
catalog/year_gap_counts.csv (3DEP) and catalog/year_gap_counts_neon.csv.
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

def main(max_gap=3, seed=0):
    """Match, report gaps, select one event per unit, save the paired tables and the 3DEP cookie site table."""
    d = pd.read_parquet(RAW / "derived/unit_event_metrics.parquet")
    aop = json.load(open(CAT / "aop_DP3.30015_chm_availability.json"))
    r = d.apply(lambda x: nearest_aop(x.siteID, x.year, aop), axis=1, result_type="expand")
    d[["neon_aop_year", "neon_aop_month", "year_diff_NEON"]] = r
    d["neon_aop_product"] = "DP1.30003.001"
    matched, gaps = match_3dep(d, "lat", "lon", "year")  # covered rows + 3DEP columns; gaps = rows for N=0..5
    gaps.to_csv(CAT / "year_gap_counts.csv", index=False)
    gap_counts(d.dropna(subset=["year_diff_NEON"]), gap_col="year_diff_NEON").to_csv(CAT / "year_gap_counts_neon.csv", index=False)
    key = ["unit_id", "eventID"]
    d = d.merge(matched[key + ["product_name_AWS", "collection_year_AWS", "year_diff_AWS", "als_site_id"]], on=key, how="left")
    d.to_parquet(RAW / "derived/unit_event_paired.parquet")
    # 3DEP rows: closest event to a 3DEP collection, ties -> later survey
    t = d[d.year_diff_AWS <= max_gap].sort_values(["unit_id", "year_diff_AWS", "year"], ascending=[True, True, False])
    t = t.drop_duplicates("unit_id").assign(lidar_set="3dep")
    # AOP-only rows: units without 3DEP, random same-year AOP event surveyed in 2017+
    rest = d[~d.unit_id.isin(t.unit_id) & (d.year >= 2017) & (d.year_diff_NEON == 0)]
    a = rest.sample(frac=1.0, random_state=seed).drop_duplicates("unit_id").assign(lidar_set="aop_only")
    sel = pd.concat([t, a], ignore_index=True).sort_values("unit_id").reset_index(drop=True)
    sel.to_parquet(RAW / "derived/units_selected.parquet")
    n_units = d.unit_id.nunique()
    print(f"[03] {n_units} units: {len(t)} 3dep, {len(a)} aop_only, {n_units - len(sel)} with neither")
    # 3DEP cookie site table (eagle_als.cache input): one row per (unit centre, 3DEP product) of the selected rows
    s = t[["als_site_id", "lat", "lon", "product_name_AWS"]].drop_duplicates("als_site_id").assign(dataset="neon_vst")
    s.to_parquet(RAW / "derived/als_sites.parquet", index=False)
    print(f"[03] {len(s)} 3DEP cookie sites (|gap| <= {max_gap} y) -> {RAW / 'derived/als_sites.parquet'}")

if __name__ == "__main__":
    main()
