"""Survey-unit x event structure metrics from NEON vegetation structure tables (one row per unit_id x eventID).

Survey unit (user decision 1, a + b): every unit is 20 x 20 m. A 20 x 20 m plot (distributed plots, tower plots at
short-stature sites) is one unit (unit_id = plotID) at the plot centroid; a 40 x 40 m tower plot, where 2 of the 4
400 m2 subplots are measured, gives one unit per measured subplot (unit_id = plotID_<21|23|39|41>) at the subplot
centre (build_units). Trees are assigned by the first token of their subplotID.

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
Targets (trees >= 10 cm): basal area and QMD over stems; density and heights over individuals (height = max over its
boles, basal area = sum over its boles, diameter = sqrt(sum of squared bole DBH)):
  live_ba_m2ha, snag_ba_m2ha, live_tree_density_per_ha, qmd_cm (>= 3 stems), top_height_m (tallest 100/ha),
  max_height_m, lorey_height_m (basal-area-weighted mean height, >= 3 trees with a height), height_sd_m (SD of tree
  heights, >= 5 trees), ba_gini (Gini coefficient of tree basal area, >= 5 trees), large_tree_density_per_ha (live
  trees >= 50 cm), dead_ba_fraction (snag / (live + snag) basal area; NaN with no tree at all).
Small stems: small_stem_density_per_ha = live 'small tree' (tree species, DBH < 10 cm) + 'sapling' (tree recruit,
DBH < 1 cm, ddh > 1 cm) individuals (protocol NEON.DOC.000987 rev N, p. 41) per ha of totalSampledAreaShrubSapling:
these forms are counted in nested subplots whose area is nestedSubplotAreaShrubSapling (shared with shrubs), scaled
to the plot in totalSampledAreaShrubSapling (user guide rev G, 6.1). Shrubs are left out.
Zeros: NEON records absence explicitly in vst_perplotperyear, never by extra rows: "records with targetTaxaPresent = No
are the mechanism by which NEON documents plots with zero qualifying vegetation" (quick start guide v2), and the
growth-form fields (treesPresent ...) say whether a growth form is absent from the plot (user guide rev G, 6.1). So an
event with no qualifying stem gets 0 basal area and 0 density (QMD and heights NaN) when targetTaxaPresent = "N",
treesPresent is filled in, or the event has any stem record; it stays NaN only when all of these are blank. Small
stems: likewise with shrubsPresent and totalSampledAreaShrubSapling.
Caveat: the 2026 release has known errors in the growth-form presence and totalSampledArea fields (issue 117604,
fixed from paper datasheets in RELEASE-2027 / current provisional data).
Outputs: datasets/raw/neon_vst/derived/unit_event_metrics.parquet
"""
from pathlib import Path
import numpy as np
import pandas as pd
from pyproj import Transformer

RAW = Path("datasets/raw/neon_vst")
TREE_FORMS = {"single bole tree", "multi-bole tree"}
SMALL_FORMS = {"small tree", "sapling"}
LARGE_DBH_CM = 50.0

def main(drop_legacy=False):
    """Build the unit x event table (unit = a 20 x 20 m plot or tower subplot) with the tree and small-stem targets."""
    ppy = pd.read_parquet(RAW / "vst_perplotperyear.parquet")
    mt = pd.read_parquet(RAW / "vst_mappingandtagging.parquet")
    ai = pd.read_parquet(RAW / "vst_apparentindividual.parquet")
    counts = [("all", "plot events", len(ppy)), ("all", "stem records", len(ai))]
    # samplingImpractical: "OK" or blank (blank = 2014-2017 legacy events); dataCollected: "allGrowthForms", or blank
    # for legacy events; "dendrometerOnly" events re-measure dendrometer bands only, so they carry no plot inventory
    ok = ppy.samplingImpractical.fillna("").isin(["OK", ""]) & (ppy.dataCollected.fillna("") != "dendrometerOnly")
    ppy = ppy[ok].dropna(subset=["decimalLatitude", "decimalLongitude"])
    counts.append(("sampled, not dendrometer-only, with a centroid", "plot events", len(ppy)))
    # a few plot events have two perplotperyear records (re-entries, some legacyData); keep the latest
    ppy = ppy.sort_values("date").drop_duplicates(["plotID", "eventID"], keep="last")
    counts.append(("duplicate plot-event records (latest kept)", "plot events", len(ppy)))
    mt = mt.sort_values("date").drop_duplicates("individualID", keep="last")
    bad = "legacyData|multiPlotDuplicate|measurementError" if drop_legacy else "multiPlotDuplicate|measurementError"
    ai = ai[~ai.dataQF.fillna("").str.contains(bad)]
    counts.append(("dataQF filter", "stem records", len(ai)))
    has_rec = set(zip(ai.plotID, ai.eventID))  # plot events with any stem record, before the tree filter
    units = build_units(ppy, ai, counts)
    ai = ai.assign(sub=ai.subplotID.fillna("").str.split("_").str[0])
    big = set(zip(units.loc[units.subplot != "", "plotID"], units.loc[units.subplot != "", "eventID"]))
    isbig = pd.Series([k in big for k in zip(ai.plotID, ai.eventID)], index=ai.index)
    ai["unit_id"] = np.where(isbig, ai.plotID + "_" + ai["sub"], ai.plotID)
    ai = ai.merge(mt[["individualID", "taxonID", "pointID", "stemDistance", "stemAzimuth"]], on="individualID", how="left")
    st = ai.plantStatus.fillna("")
    ai["live"] = st.str.startswith("Live")
    ai["snag"] = st.isin(["Standing dead", "Dead, broken bole"])
    sm = ai[ai.live & ai.growthForm.isin(SMALL_FORMS)]
    ai = ai[(ai.live | ai.snag) & ai.growthForm.isin(TREE_FORMS) & (ai.stemDiameter >= 10)].copy()
    counts.append(("live / snag trees >= 10 cm DBH", "stem records", len(ai)))
    ai = dedupe_stems(ai, counts)
    ai = flag_height_outliers(ai, counts)
    ai["ba_m2"] = np.pi * (ai.stemDiameter / 200.0) ** 2
    key = ["unit_id", "eventID"]
    n_out = len(ai) - len(ai.merge(units[key], on=key))
    counts.append((f"trees not in a kept unit event (dropped or dendrometer-only events, other subplots): {n_out}",
                   "stem records", len(ai) - n_out))
    area = units.set_index(key)["sampled_area_trees_m2"]

    def agg(g):
        """Targets of one unit-event; a = sampled tree area in m2."""
        a = area.get(g.name, np.nan)
        L = g[g.live]
        # one row per individual: height = max over its boles, basal area = sum, diameter = sqrt(sum d^2)
        ind = L.assign(d2=L.stemDiameter ** 2).groupby("individualID").agg(height=("height", "max"), ba=("ba_m2", "sum"),
                                                                          d2=("d2", "sum"))
        h = ind.height.dropna().sort_values(ascending=False)
        hb = ind.dropna(subset=["height"])
        n_top = max(1, int(round(100 * a / 1e4))) if a == a else 1  # tallest 100 trees/ha, as in ofo_trees
        live_ba, snag_ba = L.ba_m2.sum(), g[g.snag].ba_m2.sum()
        return pd.Series(dict(
            live_ba_m2ha=live_ba / a * 1e4, snag_ba_m2ha=snag_ba / a * 1e4,
            live_tree_density_per_ha=len(ind) / a * 1e4,
            qmd_cm=np.sqrt((L.stemDiameter ** 2).mean()) if len(L) >= 3 else np.nan,
            top_height_m=h.iloc[:n_top].mean() if len(h) else np.nan, max_height_m=h.max() if len(h) else np.nan,
            lorey_height_m=(hb.height * hb.ba).sum() / hb.ba.sum() if len(hb) >= 3 else np.nan,
            height_sd_m=h.std(ddof=1) if len(h) >= 5 else np.nan,
            ba_gini=gini(ind.ba.to_numpy()) if len(ind) >= 5 else np.nan,
            large_tree_density_per_ha=(np.sqrt(ind.d2) >= LARGE_DBH_CM).sum() / a * 1e4,
            dead_ba_fraction=snag_ba / (live_ba + snag_ba) if live_ba + snag_ba > 0 else np.nan))
    m = ai.groupby(key).apply(agg, include_groups=False).reset_index()
    out = units.merge(m, on=key, how="left")
    # no qualifying stem: 0 basal area / density if the plot event was sampled (see docstring, "Zeros")
    rec = pd.Series([(p, e) in has_rec for p, e in zip(out.plotID, out.eventID)], index=out.index)
    absent = out.targetTaxaPresent.eq("N")  # NEON's explicit zero: the sampled area is not needed
    none = out.live_ba_m2ha.isna()
    zero = none & (rec | out.treesPresent.fillna("").ne("") | absent) & ((out.sampled_area_trees_m2 > 0) | absent)
    out.loc[zero, ["live_ba_m2ha", "snag_ba_m2ha", "live_tree_density_per_ha", "large_tree_density_per_ha"]] = 0.0
    counts.append((f"unit events set to 0 (no tree >= 10 cm): {int(zero.sum())}; left NaN (absence not recorded): "
                   f"{int((none & ~zero).sum())}", "unit events", len(out)))
    isbig = pd.Series([k in big for k in zip(sm.plotID, sm.eventID)], index=sm.index)
    sm = sm.assign(unit_id=np.where(isbig, sm.plotID + "_" + sm["sub"], sm.plotID))
    n = sm.groupby(key).individualID.nunique().rename("n_small").reset_index()
    out = out.merge(n, on=key, how="left")
    a = out.sampled_area_small_m2.where(out.sampled_area_small_m2 > 0)
    out["small_stem_density_per_ha"] = out.n_small / a * 1e4
    none = out.n_small.isna()
    zero = none & (rec | out.shrubsPresent.fillna("").ne("") | absent) & ((a > 0) | absent)
    out.loc[zero, "small_stem_density_per_ha"] = 0.0
    counts.append((f"small stems: {int(out.small_stem_density_per_ha.gt(0).sum())} unit events > 0, {int(zero.sum())} "
                   f"set to 0, {int(out.small_stem_density_per_ha.isna().sum())} NaN", "unit events", len(out)))
    out = out.drop(columns="n_small")
    out["year"] = pd.to_datetime(out.date).dt.year
    (RAW / "derived").mkdir(exist_ok=True)
    out.to_parquet(RAW / "derived/unit_event_metrics.parquet")
    counts.append(("written", "unit events", len(out)))
    c = pd.DataFrame(counts, columns=["step", "unit", "n"])
    c["dropped"] = -c.groupby("unit").n.diff().fillna(0).astype(int)
    c.to_csv("data_cleaning/neon_vst/catalog/filter_counts.csv", index=False)


def build_units(ppy, ai, counts):
    """One row per survey unit x event. 20 x 20 m plots are one unit at the plot centroid. 40 x 40 m tower plots
    (subplots of 400 m2) give one unit per sampled subplot: 21 = SW, 23 = SE, 39 = NW, 41 = NE quadrant (subplots are
    named by their SW corner point; point 41 is the plot centre; checked with the mapped stems), centre at the plot
    centroid +-10 m in UTM. Sampled subplots come from subplotsSampled, else (blank in legacy events) from the stem
    records. Per-unit areas: trees 400 m2 per subplot; small stems totalSampledAreaShrubSapling / n subplots."""
    keep = ["plotID", "eventID", "siteID", "domainID", "plotType", "nlcdClass", "decimalLatitude", "decimalLongitude",
            "easting", "northing", "utmZone", "coordinateUncertainty", "date", "eventType", "subplotsSampled",
            "targetTaxaPresent", "treesPresent", "shrubsPresent", "totalSampledAreaTrees", "totalSampledAreaShrubSapling"]
    p = ppy[[c for c in keep if c in ppy]].copy()
    rec = ai.assign(sub=ai.subplotID.fillna("")).groupby(["plotID", "eventID"])["sub"].agg(
        lambda s: sorted({x.split("_")[0] for x in s if x.endswith("_400")}))
    # the layout is decided per event: some 40 x 40 m plots were sampled as a central 20 x 20 m plot in some years
    rows = []
    for r in p.itertuples(index=False):
        listed = str(r.subplotsSampled or "")
        subs = sorted({x.split("_")[0] for x in listed.split("|") if x.endswith("_400")})
        if not listed:
            subs = rec.get((r.plotID, r.eventID), [])
        rows += [(r.plotID, r.eventID, x) for x in subs] or [(r.plotID, r.eventID, "")]
    u = pd.DataFrame(rows, columns=["plotID", "eventID", "subplot"])
    u = u.merge(p, on=["plotID", "eventID"], how="left")
    nsub = u.groupby(["plotID", "eventID"]).subplot.transform("size")
    isbig = u.subplot != ""
    # legacy events with stems in more subplots than the sampled area allows: which subplots were complete is unknown
    bad = isbig & u.totalSampledAreaTrees.notna() & (u.totalSampledAreaTrees != 400.0 * nsub)
    n_bad, n_bad_ev = int(bad.sum()), u[bad].groupby(["plotID", "eventID"]).ngroups
    u, nsub, isbig = u[~bad], nsub[~bad], isbig[~bad]
    u["unit_id"] = np.where(isbig, u.plotID + "_" + u.subplot, u.plotID)
    u["sampled_area_trees_m2"] = np.where(isbig, 400.0, u.totalSampledAreaTrees)
    u["sampled_area_small_m2"] = np.where(isbig, u.totalSampledAreaShrubSapling / nsub, u.totalSampledAreaShrubSapling)
    off = {"21": (-10, -10), "23": (10, -10), "39": (-10, 10), "41": (10, 10)}
    dx = u.subplot.map(lambda s: off.get(s, (np.nan, np.nan))[0]).where(isbig, 0.0)
    dy = u.subplot.map(lambda s: off.get(s, (np.nan, np.nan))[1]).where(isbig, 0.0)
    u["lat"], u["lon"] = u.decimalLatitude, u.decimalLongitude
    for z, g in u[isbig].groupby("utmZone"):
        epsg = 32600 + int(str(z)[:-1]) if str(z).endswith("N") else 32700 + int(str(z)[:-1])
        tr = Transformer.from_crs(f"EPSG:{epsg}", "EPSG:4326", always_xy=True)
        lon, lat = tr.transform((g.easting + dx[g.index]).to_numpy(), (g.northing + dy[g.index]).to_numpy())
        u.loc[g.index, "lon"], u.loc[g.index, "lat"] = lon, lat
    u = u.drop(columns=["decimalLatitude", "decimalLongitude", "totalSampledAreaTrees", "totalSampledAreaShrubSapling"])
    counts.append((f"survey units: {int((~isbig).sum())} 20 x 20 m plot events + {int(isbig.sum())} tower subplot events; "
                   f"dropped {n_bad} subplot rows of {n_bad_ev} events whose totalSampledAreaTrees != 400 m2 x subplots "
                   "with stems", "unit events", len(u)))
    return u.reset_index(drop=True)


def gini(x):
    """Gini coefficient of non-negative values (0 = all equal, -> 1 = one tree holds everything)."""
    x = np.sort(x)
    n, s = len(x), x.sum()
    return float((2 * np.arange(1, n + 1) - n - 1) @ x / (n * s)) if s > 0 else np.nan


def small_stem_density(sm, ppy):
    """Live small-tree + sapling individuals per ha of totalSampledAreaShrubSapling, per plot-event (events with any)."""
    n = sm.groupby(["plotID", "eventID"]).individualID.nunique().rename("n_small").reset_index()
    a = ppy[["plotID", "eventID", "totalSampledAreaShrubSapling"]]
    n = n.merge(a, on=["plotID", "eventID"], how="inner")
    n["small_stem_density_per_ha"] = n.n_small / n.totalSampledAreaShrubSapling * 1e4
    n.loc[~(n.totalSampledAreaShrubSapling > 0), "small_stem_density_per_ha"] = np.nan
    return n[["plotID", "eventID", "small_stem_density_per_ha"]]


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
