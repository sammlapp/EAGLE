"""Plot x event structure metrics from NEON vegetation structure tables (one row per plotID x eventID).

Inputs: datasets/raw/neon_vst/*.parquet from 01_download.py. Docs: datasets/raw/neon_vst/docs/ (user guide rev G).
Filters, in order (counts -> catalog/filter_counts.csv):
  1. events with samplingImpractical "OK" (or blank: legacy), not dataCollected "dendrometerOnly", with a centroid
  2. drop dataQF multiPlotDuplicate / measurementError; legacyData only with --drop-legacy. legacyData (user guide
     rev G, Table 4) = "recorded using a paper-based workflow that did not implement the full suite of front-end
     quality control features" of the mobile app; known issues: missing diameters of small growth forms, missing
     growthForm / canopyPosition / mapping data, out-of-range values (wrong units). Applied by eventID year to every
     2014-2017 record (validation_10098), so --drop-legacy removes all pre-2018 events.
  2b. duplicate plotID x eventID records in perplotperyear: keep the latest (4 pairs in the 2026 release)
  3. duplicate individualID in mappingandtagging: keep the most recent record (user guide)
  4. trees = growthForm in {single bole tree, multi-bole tree} with stemDiameter >= 10 cm (sampled over the whole
     totalSampledAreaTrees, so per-ha values need no nested-subplot scaling)
  5. live = plantStatus starts with "Live"; snag = "Standing dead" / "Dead, broken bole"; drop "No longer qualifies",
     "Removed", "Lost*", "Downed" from both
  6. stems: a record is eventID x individualID x tempStemID (readme); several tempStemIDs of one individual are separate
     boles (multi-bole trees), kept. Records repeating the full key (140 tree groups, 83% legacy, mostly entered on two
     dates) that are near-identical (DBH within 5%, height within 1 m) are one stem: keep the latest. Repeats that
     differ (10 groups, e.g. 14 vs 52 cm DBH) are taken as distinct stems under one tag and kept.
  7. height outliers: per site, robust z of the residual of log(height) ~ log(DBH) for live trees (median/MAD);
     |z| > 5 -> height set to NaN (the stem keeps its DBH, so basal area and density are unchanged). "broken bole"
     stems are exempt on the low side (short by damage, not by error).
Targets: basal area and QMD over stems; density and heights over individuals (height = max over its boles).
Zeros: NEON records absence explicitly in vst_perplotperyear, never by extra rows: "records with targetTaxaPresent = No
are the mechanism by which NEON documents plots with zero qualifying vegetation" (quick start guide v2), and the
growth-form fields (treesPresent ...) say whether a growth form is absent from the plot (user guide rev G, 6.1). So an
event with no qualifying stem gets 0 basal area and 0 density (QMD and heights NaN) when targetTaxaPresent = "N",
treesPresent is filled in, or the event has any stem record; it stays NaN only when all of these are blank.
Caveat: the 2026 release has known errors in the growth-form presence and totalSampledArea fields (issue 117604,
fixed from paper datasheets in RELEASE-2027 / current provisional data).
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
    has_rec = set(zip(ai.plotID, ai.eventID))  # events with any stem record, before the tree filter
    ai = ai.merge(mt[["individualID", "taxonID", "pointID", "stemDistance", "stemAzimuth"]], on="individualID", how="left")
    st = ai.plantStatus.fillna("")
    ai["live"] = st.str.startswith("Live")
    ai["snag"] = st.isin(["Standing dead", "Dead, broken bole"])
    ai = ai[(ai.live | ai.snag) & ai.growthForm.isin(TREE_FORMS) & (ai.stemDiameter >= 10)].copy()
    counts.append(("live / snag trees >= 10 cm DBH", "stem records", len(ai)))
    ai = dedupe_stems(ai, counts)
    ai = flag_height_outliers(ai, counts)
    ai["ba_m2"] = np.pi * (ai.stemDiameter / 200.0) ** 2
    area = ppy.set_index(["plotID", "eventID"])["totalSampledAreaTrees"]
    def agg(g):
        """Per plot-event targets; area is the sampled tree area in m2."""
        a = area.get((g.name[0], g.name[1]), np.nan)
        L = g[g.live]
        ind = L.groupby("individualID").height.max()  # one height per individual (max over its boles)
        h = ind.dropna().sort_values(ascending=False)
        n_top = max(1, int(round(100 * a / 1e4))) if a == a else 1  # tallest 100 trees/ha, as in ofo_trees
        return pd.Series(dict(
            live_ba_m2ha=L.ba_m2.sum() / a * 1e4, snag_ba_m2ha=g[g.snag].ba_m2.sum() / a * 1e4,
            live_tree_density_per_ha=len(ind) / a * 1e4,
            qmd_cm=np.sqrt((L.stemDiameter ** 2).mean()) if len(L) >= 3 else np.nan,
            top_height_m=h.iloc[:n_top].mean() if len(h) else np.nan, max_height_m=h.max() if len(h) else np.nan))
    m = ai.groupby(["plotID", "eventID"]).apply(agg, include_groups=False).reset_index()
    keep = ["plotID", "eventID", "siteID", "plotType", "nlcdClass", "decimalLatitude", "decimalLongitude",
            "coordinateUncertainty", "geodeticDatum", "date", "eventType"]
    keep += ["targetTaxaPresent", "treesPresent", "totalSampledAreaTrees"]
    out = ppy[[c for c in keep if c in ppy]].merge(m, on=["plotID", "eventID"], how="left")
    out = out.rename(columns={"totalSampledAreaTrees": "sampled_area_trees_m2"})
    # no qualifying stem: 0 basal area / density if the event was sampled (any stem record, or treesPresent filled in)
    none = out.live_ba_m2ha.isna()
    known = (pd.Series([(p, e) in has_rec for p, e in zip(out.plotID, out.eventID)], index=out.index)
             | out.treesPresent.fillna("").ne("") | out.targetTaxaPresent.eq("N"))
    zero = none & known & ((out.sampled_area_trees_m2 > 0) | out.targetTaxaPresent.eq("N"))  # absent: area not needed
    out.loc[zero, ["live_ba_m2ha", "snag_ba_m2ha", "live_tree_density_per_ha"]] = 0.0
    counts.append((f"events set to 0 (no tree >= 10 cm): {int(zero.sum())}; left NaN (absence not recorded): "
                   f"{int((none & ~zero).sum())}", "plot events", len(out)))
    out["year"] = pd.to_datetime(out.date).dt.year
    out = out.rename(columns={"decimalLatitude": "lat", "decimalLongitude": "lon"})
    (RAW / "derived").mkdir(exist_ok=True)
    out.to_parquet(RAW / "derived/plot_event_metrics.parquet")
    counts.append(("written", "plot events", len(out)))
    c = pd.DataFrame(counts, columns=["step", "unit", "n"])
    c["dropped"] = -c.groupby("unit").n.diff().fillna(0).astype(int)
    c.to_csv("data_cleaning/neon_vst/catalog/filter_counts.csv", index=False)


def dedupe_stems(ai, counts):
    """Collapse near-identical repeats of eventID x individualID x tempStemID to the latest record (see docstring 6)."""
    ai["tempStemID"] = ai.tempStemID.fillna("").astype(str)
    k = ["eventID", "individualID", "tempStemID"]
    g = ai.groupby(k)
    dbh_rel = g.stemDiameter.transform(lambda x: (x.max() - x.min()) / x.mean())
    h_rng = g.height.transform(lambda x: x.max() - x.min()).fillna(0)
    n = g.stemDiameter.transform("size")
    same = (n > 1) & (dbh_rel <= 0.05) & (h_rng <= 1.0)
    keep = ~same | ~ai.sort_values("date").duplicated(k, keep="last").reindex(ai.index)
    counts.append((f"near-identical repeated stems collapsed ({int(((n > 1) & ~same).sum())} differing repeats kept)",
                   "stem records", int(keep.sum())))
    return ai[keep]


def flag_height_outliers(ai, counts, zmax=5.0):
    """Height -> NaN where the per-site robust z of log(height) ~ log(DBH) residual exceeds zmax (docstring 7)."""
    ok = ai.live & (ai.height > 0)
    z = pd.Series(np.nan, index=ai.index)
    for _, g in ai[ok].groupby("siteID"):
        if len(g) < 30:
            continue
        x, y = np.log(g.stemDiameter), np.log(g.height)
        r = y - np.polyval(np.polyfit(x, y, 1), x)
        mad = 1.4826 * np.median(np.abs(r - np.median(r)))
        z[g.index] = (r - np.median(r)) / mad
    broken = ai.plantStatus.fillna("").str.contains("broken bole")
    out = (z > zmax) | ((z < -zmax) & ~broken)
    ai = ai.copy()
    ai["height_outlier"] = out
    ai.loc[out, "height"] = np.nan
    counts.append((f"height outliers set to NaN (|z| > {zmax}): {int(out.sum())}", "stem records", len(ai)))
    return ai

if __name__ == "__main__":
    import sys
    main(drop_legacy="--drop-legacy" in sys.argv[1:])
