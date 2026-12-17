"""Plot x event structure metrics from NEON vegetation structure tables (one row per plotID x eventID).

DRAFT, untested. Inputs: datasets/raw/neon_vst/*.parquet from 01_download.py.
Filters, in order (counts -> catalog/filter_counts.csv), each a decision point for the user:
  1. events with samplingImpractical "OK" (or blank: legacy), not dataCollected "dendrometerOnly", with a centroid
  2. drop dataQF multiPlotDuplicate / measurementError; legacyData only with --drop-legacy (OPEN DECISION: in the
     2026 release every 2014-2017 record is legacyData, so dropping it removes all pre-2018 events)
  2b. duplicate plotID x eventID records in perplotperyear: keep the latest (5 pairs in the 2026 release)
  3. duplicate individualID in mappingandtagging: keep the most recent record (user guide)
  4. trees = growthForm in {single bole tree, multi-bole tree} with stemDiameter >= 10 cm (sampled over the whole
     totalSampledAreaTrees, so per-ha values need no nested-subplot scaling)
  5. live = plantStatus starts with "Live"; snag = "Standing dead" / "Dead, broken bole"; drop "No longer qualifies",
     "Removed", "Lost*", "Downed" from both
Outputs: datasets/raw/neon_vst/derived/plot_event_metrics.parquet
"""
from pathlib import Path
import numpy as np
import pandas as pd

RAW = Path("datasets/raw/neon_vst")
TREE_FORMS = {"single bole tree", "multi-bole tree"}

def main(drop_legacy=False):
    """Build the plot-event table with basal area, density, QMD and height targets."""
    ppy = pd.read_parquet(RAW / "vst_perplotperyear.parquet")
    mt = pd.read_parquet(RAW / "vst_mappingandtagging.parquet")
    ai = pd.read_parquet(RAW / "vst_apparentindividual.parquet")
    counts = [("all", "plot events", len(ppy)), ("all", "stem records", len(ai))]
    # samplingImpractical: "OK" or blank (blank = 2014-2017 legacy events); dataCollected: "allGrowthForms", or blank
    # for legacy events; "dendrometerOnly" events re-measure dendrometer bands only, so they carry no plot inventory
    ok = ppy.samplingImpractical.fillna("").isin(["OK", ""]) & (ppy.dataCollected.fillna("") != "dendrometerOnly")
    ppy = ppy[ok].dropna(subset=["decimalLatitude", "decimalLongitude"])
    counts.append(("sampled, not dendrometer-only, with a centroid", "plot events", len(ppy)))
    # 5 plot events (2026 release) have two perplotperyear records (re-entries, some legacyData); keep the latest
    ppy = ppy.sort_values("date").drop_duplicates(["plotID", "eventID"], keep="last")
    counts.append(("duplicate plot-event records (latest kept)", "plot events", len(ppy)))
    mt = mt.sort_values("date").drop_duplicates("individualID", keep="last")
    bad = "legacyData|multiPlotDuplicate|measurementError" if drop_legacy else "multiPlotDuplicate|measurementError"
    ai = ai[~ai.dataQF.fillna("").str.contains(bad)]
    counts.append(("dataQF filter", "stem records", len(ai)))
    ai = ai.merge(mt[["individualID", "taxonID", "pointID", "stemDistance", "stemAzimuth"]], on="individualID", how="left")
    st = ai.plantStatus.fillna("")
    ai["live"] = st.str.startswith("Live")
    ai["snag"] = st.isin(["Standing dead", "Dead, broken bole"])
    ai = ai[(ai.live | ai.snag) & ai.growthForm.isin(TREE_FORMS) & (ai.stemDiameter >= 10)]
    ai["ba_m2"] = np.pi * (ai.stemDiameter / 200.0) ** 2
    area = ppy.set_index(["plotID", "eventID"])["totalSampledAreaTrees"]
    def agg(g):
        """Per plot-event targets; area is the sampled tree area in m2."""
        a = area.get((g.name[0], g.name[1]), np.nan)
        L = g[g.live]
        h = L.height.dropna().sort_values(ascending=False)
        n_top = max(1, int(round(100 * a / 1e4))) if a == a else 1  # tallest 100 trees/ha, as in ofo_trees
        return pd.Series(dict(
            live_ba_m2ha=L.ba_m2.sum() / a * 1e4, snag_ba_m2ha=g[g.snag].ba_m2.sum() / a * 1e4,
            live_tree_density_per_ha=len(L) / a * 1e4,
            qmd_cm=np.sqrt((L.stemDiameter ** 2).mean()) if len(L) >= 3 else np.nan,
            top_height_m=h.iloc[:n_top].mean() if len(h) else np.nan, max_height_m=h.max() if len(h) else np.nan,
            sampled_area_trees_m2=a))
    m = ai.groupby(["plotID", "eventID"]).apply(agg, include_groups=False).reset_index()
    keep = ["plotID", "eventID", "siteID", "plotType", "nlcdClass", "decimalLatitude", "decimalLongitude",
            "coordinateUncertainty", "geodeticDatum", "date", "eventType"]
    out = ppy[[c for c in keep if c in ppy]].merge(m, on=["plotID", "eventID"], how="left")
    out["year"] = pd.to_datetime(out.date).dt.year
    out = out.rename(columns={"decimalLatitude": "lat", "decimalLongitude": "lon"})
    (RAW / "derived").mkdir(exist_ok=True)
    out.to_parquet(RAW / "derived/plot_event_metrics.parquet")
    counts.append(("written", "plot events", len(out)))
    c = pd.DataFrame(counts, columns=["step", "unit", "n"])
    c["dropped"] = -c.groupby("unit").n.diff().fillna(0).astype(int)
    c.to_csv("data_cleaning/neon_vst/catalog/filter_counts.csv", index=False)

if __name__ == "__main__":
    import sys
    main(drop_legacy="--drop-legacy" in sys.argv[1:])
