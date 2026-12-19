"""PNW CMS field plots (RDS-2020-0026): convert to metric, apply location filters, compute plot-level forest metrics.

Inputs (datasets/raw/PNW_CMS/, unmodified download; provenance in data_cleaning/pnw_cms/README.md):
  Data/PlotData.csv (one row per STAND_ID = plot, FVS StandInit format), Data/TreeData.csv (FVS TreeInit format,
  English units, trees with DBH < 5.0 in removed by the provider), Supplements/SpeciesCodes.csv (latin-1).

Units: DBH in -> cm (x 2.54), HT / HTTOPK / CANOPY_BASE_HT ft -> m (x 0.3048), DG in -> cm, ELEVFT ft -> m,
per-acre -> per-ha (/ 0.40468564224). Columns keep the FVS names in lower case with the unit as suffix.

Tree expansion (FVS convention, Essential FVS ch. 4): trees per acre represented by a record =
  TREE_COUNT x E / NUM_PLOTS, with E = -BASAL_AREA_FACTOR (inverse large-tree plot size, acres) for DBH >= BRK_DBH and
  E = INV_PLOT_SIZE (inverse small-tree plot size) below it. BASAL_AREA_FACTOR = 0 with INV_PLOT_SIZE = 1 and
  BRK_DBH = 999 (USFS R6 and Idaho Panhandle projects) means TREE_COUNT is already trees per acre. NUM_PLOTS blank -> 1
  (all such stands are single fixed plots). No variable-radius plot (positive BAF) occurs.
Plot area (large trees): 4046.86 m2 / E; for the TPA-coded projects E = the stand's most common TREE_COUNT (e.g. 10 ->
  1/10 acre = 404.7 m2). FIA plots (PREF_FIA2011): 4 subplots of 1/24 acre (7.32 m) spread over 36.6 m from the centre.

Tree QC (flags -> catalog/tree_qc_counts.csv; the record is kept, only the bad value is set to NaN):
  - height outlier: per FVS variant x species (>= 30 trees, else variant), robust z (median / MAD) of the residual of log(ht) ~ log(dbh) for live trees,
    |z| > 5 (MAD floored at 0.12) or > 100 m -> ht NaN (catches HT = 500 ft, 1 ft on a 7 in tree)
  - crown ratio: values > 100, and all crown ratios of projects where CRRATIO == HT on > 20% of the records (Idaho
    Panhandle 2017 projects: the column holds the height) -> NaN
  - htttopk_m > ht_m (top-kill height above total height) -> flagged only
  - tally records: TREE_COUNT > 20 in a project where TREE_COUNT is a tree count, not a per-acre value (1 CFLRA, 4
    ColvilleNF2017 records, up to 246 trees of 9 in DBH on one 1/5-acre plot) -> plot flag `suspect_tally`
Plot filters, in order (counts -> catalog/filter_counts.csv):
  1. valid lat/lon inside the dataset's bounding box (metadata)
  2. coordinate precision: >= 4 decimals on both lat and lon (~10 m at 45 N); fewer cannot place a 7-18 m plot
  3. plots without tree records are kept as zero-tree plots (FVS convention; comments say field, meadow, clearcut);
     flagged `no_tree_records`
Plot metrics (all trees >= 12.7 cm DBH = the provider's 5 in threshold; live = HISTORY 0-5, snag = 6-9, i.e. dead at
inventory; heights: measured, plus `_imp` variants where missing live heights are filled by a log-log height-DBH fit
per project x species, falling back to variant x species, then variant): see METRICS below.
Outputs: datasets/raw/PNW_CMS/derived/{trees_metric,plots_metric}.parquet, catalog/{filter_counts,crs_check,
tree_qc_counts,project_summary}.csv
"""
from pathlib import Path
import numpy as np
import pandas as pd
from eagle_als.crs import check_lonlat

RAW = Path("datasets/raw/PNW_CMS")
CAT = Path("data_cleaning/pnw_cms/catalog")
# conversions from English units to metric
IN2CM, FT2M, AC2HA, M2_PER_AC = 2.54, 0.3048, 0.40468564224, 4046.8564224
# bounding box for the study area (from metadata coordinates, with small buffer)
BBOX = (-124.4269 - 0.01, 42.10223 - 0.01, -115.0244 + 0.01, 48.98967 + 0.01) 
CONIFER_GENERA = {"Abies", "Callitropsis", "Calocedrus", "Chamaecyparis", "Juniperus", "Larix", "Picea", "Pinus", "Pseudotsuga", "Taxus", "Thuja", "Tsuga"}
LARGE_CM, VERY_LARGE_CM = 50.0, 75.0  # NEON and OFO large-tree thresholds

METRICS = """live_ba_m2ha, snag_ba_m2ha, dead_ba_fraction, conifer_ba_m2ha, hardwood_ba_m2ha, conifer_ba_fraction,
live_tree_density_per_ha, snag_density_per_ha, qmd_cm, large_tree_density_per_ha (>= 50 cm), very_large_tree_density_per_ha
(>= 75 cm), ba_gini, dominant_species (by live basal area), dominant_species_ba_fraction, n_species_live,
top_height_m, max_height_m, lorey_height_m, height_sd_m (+ _imp), ht_measured_frac, mean_crown_ratio_pct"""


def decimals(s):
    """Number of decimals of each value as written in the CSV (read as string)."""
    return s.str.split(".").str[1].fillna("").str.len()


def wgini(x, w):
    """Gini coefficient of values x with frequency weights w (NaN when the total is 0)."""
    o = np.argsort(x)
    x, w = np.asarray(x, float)[o], np.asarray(w, float)[o]
    W, S = w.sum(), (w * x).sum()
    if W <= 0 or S <= 0:
        return np.nan
    cw = np.cumsum(w) - w / 2  # weighted rank midpoints
    return float(2 * (w * x * cw).sum() / (W * S) - 1)


def top_mean(h, w, n_per_ha):
    """Weighted mean of the largest h values covering the first n_per_ha trees per ha (w = trees/ha per record)."""
    o = np.argsort(-h)
    h, w = h[o], w[o]
    take = np.clip(n_per_ha - (np.cumsum(w) - w), 0, w)
    return float((h * take).sum() / take.sum()) if take.sum() > 0 else np.nan


def impute_heights(tr):
    """Missing live heights from log(ht) = a + b log(dbh), fitted on measured live trees per group (>= 10 trees)."""
    out = tr.ht_m.copy()
    live = tr.live & tr.ht_m.notna()
    for keys in (["PROJECT", "SPECIES"], ["VARIANT", "SPECIES"], ["VARIANT"]):
        need = out.isna() & tr.live
        if not need.any():
            break
        fits = {}
        for k, g in tr[live].groupby(keys):
            if len(g) >= 10 and g.dbh_cm.nunique() > 2:
                b, a = np.polyfit(np.log(g.dbh_cm), np.log(g.ht_m), 1)
                fits[k if isinstance(k, tuple) else (k,)] = (a, b)
        idx = tr.index[need]
        kk = list(tr.loc[idx, keys].itertuples(index=False, name=None))
        for i, k in zip(idx, kk):
            if k in fits:
                a, b = fits[k]
                out[i] = np.exp(a + b * np.log(tr.at[i, "dbh_cm"]))
    return out


def plot_metrics(g):
    """Forest metrics of one plot from its tree records (g: tph = trees/ha per record, ba_m2 per stem)."""
    lv, sn = g[g.live], g[~g.live]
    lba = (lv.tph * lv.ba_m2).sum()
    sba = (sn.tph * sn.ba_m2).sum()
    n_live = lv.tph.sum()
    r = dict(live_ba_m2ha=lba, snag_ba_m2ha=sba,
             dead_ba_fraction=sba / (lba + sba) if lba + sba > 0 else np.nan,
             conifer_ba_m2ha=(lv.tph * lv.ba_m2)[lv.group == "conifer"].sum(),
             hardwood_ba_m2ha=(lv.tph * lv.ba_m2)[lv.group == "hardwood"].sum(),
             live_tree_density_per_ha=n_live, snag_density_per_ha=sn.tph.sum(),
             large_tree_density_per_ha=lv.tph[lv.dbh_cm >= LARGE_CM].sum(),
             very_large_tree_density_per_ha=lv.tph[lv.dbh_cm >= VERY_LARGE_CM].sum(),
             n_tree_records=len(g), n_live_records=len(lv))
    r["conifer_ba_fraction"] = r["conifer_ba_m2ha"] / lba if lba > 0 else np.nan
    r["qmd_cm"] = float(np.sqrt((lv.tph * lv.dbh_cm**2).sum() / n_live)) if len(lv) >= 3 else np.nan
    r["ba_gini"] = wgini(lv.ba_m2.values, lv.tph.values) if len(lv) >= 5 else np.nan
    if lba > 0:
        sp = (lv.tph * lv.ba_m2).groupby(lv.SPECIES).sum().sort_values(ascending=False)
        r["dominant_species"], r["dominant_species_ba_fraction"] = sp.index[0], sp.iloc[0] / lba
    r["n_species_live"] = lv.SPECIES.nunique()
    hm = lv[lv.ht_m.notna()]
    r["ht_measured_frac"] = hm.tph.sum() / n_live if n_live > 0 else np.nan
    r["mean_crown_ratio_pct"] = float(np.average(lv.cr_pct.dropna(), weights=lv.tph[lv.cr_pct.notna()])) \
        if lv.cr_pct.notna().sum() >= 3 else np.nan
    for suf, col in (("", "ht_m"), ("_imp", "ht_imp_m")):
        h = lv[lv[col].notna()]
        r[f"max_height_m{suf}"] = h[col].max() if len(h) else np.nan
        r[f"top_height_m{suf}"] = top_mean(h[col].values, h.tph.values, 100.0) if len(h) else np.nan
        hb = h.tph * h.ba_m2
        r[f"lorey_height_m{suf}"] = float((hb * h[col]).sum() / hb.sum()) if len(h) >= 3 else np.nan
        r[f"height_sd_m{suf}"] = float(np.sqrt(np.cov(h[col], aweights=h.tph))) if len(h) >= 5 else np.nan
    return r


def main():
    """Metric tree and plot tables with QC flags and plot-level metrics; catalog CSVs."""
    p = pd.read_csv(RAW / "Data/PlotData.csv", dtype=str, keep_default_na=False)
    t = pd.read_csv(RAW / "Data/TreeData.csv", dtype={"STAND_ID": str, "STANDPLOT_ID": str, "PLOT_ID": str},
                    low_memory=False)
    spp = pd.read_csv(RAW / "Supplements/SpeciesCodes.csv", encoding="latin-1")
    dec = np.minimum(decimals(p.LATITUDE), decimals(p.LONGITUDE))
    p = p.replace({"NA": np.nan, "": np.nan})
    num = ["LATITUDE", "LONGITUDE", "INV_YEAR", "LIDAR_YEAR", "ELEVFT", "SLOPE", "ASPECT", "BASAL_AREA_FACTOR",
           "INV_PLOT_SIZE", "BRK_DBH", "NUM_PLOTS", "AGE", "STATE"]
    p[num] = p[num].apply(pd.to_numeric)
    p["coord_decimals"] = dec

    # --- trees: metric units, QC ---
    genus = spp.set_index("SPECIES_CODE").SCIENTIFIC_NAME.str.split().str[0]
    t["genus"] = t.SPECIES.map(genus)
    t["group"] = np.where(t.genus.isin(CONIFER_GENERA) | (t.SPECIES == "OS"), "conifer",
                          np.where(t.SPECIES == "OT", "unknown", "hardwood"))
    t["scientific_name"] = t.SPECIES.map(spp.set_index("SPECIES_CODE").SCIENTIFIC_NAME.str.strip())
    t["dbh_cm"] = t.DBH * IN2CM
    t["dg_cm"] = t.DG * IN2CM
    t["ht_m"] = t.HT * FT2M
    t["httopk_m"] = t.HTTOPK * FT2M
    t["canopy_base_ht_m"] = t.CANOPY_BASE_HT * FT2M
    t["cr_pct"] = t.CRRATIO
    t["live"] = t.HISTORY <= 5
    t = t.merge(p[["STAND_ID", "VARIANT", "BASAL_AREA_FACTOR", "INV_PLOT_SIZE", "BRK_DBH", "NUM_PLOTS"]],
                on="STAND_ID", how="left")
    qc = [("tree records", len(t))]
    # height outliers per variant
    # height outliers: fit group = variant x species (>= 30 measured live trees), else variant (short species such as
    # western juniper would otherwise be flagged as a whole)
    lv = t.live & (t.ht_m > 0)
    n_vs = t[lv].groupby(["VARIANT", "SPECIES"]).size()
    big_vs = set(n_vs[n_vs >= 30].index)
    t["ht_group"] = [f"{v}|{s}" if (v, s) in big_vs else f"{v}|*" for v, s in zip(t.VARIANT, t.SPECIES)]
    res = pd.Series(np.nan, index=t.index)
    for v, g in t[lv].groupby("ht_group"):
        b, a = np.polyfit(np.log(g.dbh_cm), np.log(g.ht_m), 1)
        res[g.index] = np.log(g.ht_m) - (a + b * np.log(g.dbh_cm))
    med = res.groupby(t.ht_group).transform("median")
    # MAD floor 0.12 (log units, ~12% of height): in FremontWinemaNF 14-39% of heights lie on a smooth curve
    # (provider-predicted, not measured), which shrinks the MAD and flags ordinary trees
    mad = ((res - med).abs().groupby(t.ht_group).transform("median") * 1.4826).clip(lower=0.12)
    t["ht_outlier"] = (((res - med) / mad).abs() > 5) | (t.ht_m > 100)
    qc.append(("live heights set to NaN: |robust z| > 5 of log(ht)~log(dbh) residual per variant x species, "
               "or > 100 m (HT = 500 ft)", int(t.ht_outlier.sum())))
    t.loc[t.ht_outlier, "ht_m"] = np.nan
    cr_eq_ht = (t.CRRATIO == t.HT).groupby(t.PROJECT).mean()
    bad_cr = cr_eq_ht[cr_eq_ht > 0.2].index
    qc.append((f"crown ratio NaN: projects with CRRATIO == HT on > 20% of records ({', '.join(bad_cr)})",
               int((t.PROJECT.isin(bad_cr) & t.cr_pct.notna()).sum())))
    t.loc[t.PROJECT.isin(bad_cr), "cr_pct"] = np.nan
    qc.append(("crown ratio NaN: > 100 (other projects)", int((t.cr_pct > 100).sum())))
    t.loc[t.cr_pct > 100, "cr_pct"] = np.nan
    t["httopk_above_ht"] = t.httopk_m > t.ht_m + 1e-6
    qc.append(("height to top-kill above total height (flag only)", int(t.httopk_above_ht.sum())))
    tpa_coded = t.BASAL_AREA_FACTOR == 0
    t["tally_record"] = ~tpa_coded & (t.TREE_COUNT > 20)
    qc.append(("tally records: TREE_COUNT > 20 where it is a count (plot flag suspect_tally)", int(t.tally_record.sum())))
    pd.DataFrame(qc, columns=["check", "n_records"]).to_csv(CAT / "tree_qc_counts.csv", index=False)

    # expansion: trees per acre per record -> per ha
    big = t.DBH >= t.BRK_DBH
    e = np.where(tpa_coded, t.INV_PLOT_SIZE, np.where(big, -t.BASAL_AREA_FACTOR, t.INV_PLOT_SIZE.fillna(0)))
    t["tph"] = t.TREE_COUNT * e / t.NUM_PLOTS.fillna(1) / AC2HA
    t["ba_m2"] = np.pi * (t.dbh_cm / 200) ** 2
    t["ht_imp_m"] = impute_heights(t)
    t.loc[~t.live, "ht_imp_m"] = t.loc[~t.live, "ht_m"]
    keep = ["PROJECT", "STAND_ID", "STANDPLOT_ID", "PLOT_ID", "TREE_ID", "TREE_COUNT", "HISTORY", "live", "SPECIES",
            "scientific_name", "genus", "group", "dbh_cm", "dg_cm", "ht_m", "ht_imp_m", "httopk_m", "cr_pct",
            "canopy_base_ht_m", "tph", "ba_m2", "ht_outlier", "httopk_above_ht", "tally_record",
            "DAMAGE1", "SEVERITY1", "TREEVALUE", "COMMENTS_1"]
    t[keep].to_parquet(RAW / "derived/trees_metric.parquet", index=False)

    # --- plots: area, filters, metrics ---
    # most common TREE_COUNT per stand among the project's usual values (>= 1% of its records): a few Damon records
    # carry odd per-acre values (2.4 - 60.6) that are not plot sizes
    tc = t[tpa_coded]
    share = tc.groupby("PROJECT").TREE_COUNT.value_counts(normalize=True)
    usual = tc[[share[(pr, v)] >= 0.01 for pr, v in zip(tc.PROJECT, tc.TREE_COUNT)]]
    mode_tc = usual.groupby("STAND_ID").TREE_COUNT.agg(lambda s: s.mode().iloc[0])
    e_large = np.where(p.BASAL_AREA_FACTOR < 0, -p.BASAL_AREA_FACTOR, p.STAND_ID.map(mode_tc))
    p["subplot_area_m2"] = M2_PER_AC / e_large
    p["n_subplots"] = p.NUM_PLOTS.fillna(1).astype(int)
    p["plot_area_m2"] = p.subplot_area_m2 * p.n_subplots
    p["plot_radius_m"] = np.sqrt(p.subplot_area_m2 / np.pi)
    p["footprint_radius_m"] = np.where(p.PLOT_TYPE == "Fixed_Area_FIA", 36.6 + p.plot_radius_m, p.plot_radius_m)
    # TPA-coded zero-tree plots: area unknown from the data -> project's usual value
    proj_area = p.groupby("PROJECT").subplot_area_m2.agg(lambda s: s.mode().iloc[0] if s.notna().any() else np.nan)
    miss = p.subplot_area_m2.isna()
    p.loc[miss, "subplot_area_m2"] = p.loc[miss, "PROJECT"].map(proj_area)
    for c, f in (("plot_area_m2", p.subplot_area_m2 * p.n_subplots), ("plot_radius_m", np.sqrt(p.subplot_area_m2 / np.pi))):
        p.loc[miss, c] = f[miss]
    p.loc[miss, "footprint_radius_m"] = p.loc[miss, "plot_radius_m"]

    counts = [("all plots", len(p), 0)]
    check_lonlat(p.LATITUDE, p.LONGITUDE, bbox=BBOX).to_csv(CAT / "crs_check.csv", index=False)
    ok = p.LATITUDE.between(BBOX[1], BBOX[3]) & p.LONGITUDE.between(BBOX[0], BBOX[2])
    counts.append(("1. valid lat/lon inside the metadata bounding box", int(ok.sum()), int((~ok).sum())))
    p = p[ok]
    ok = p.coord_decimals >= 4
    counts.append(("2. >= 4 decimals on lat and lon", int(ok.sum()), int((~ok).sum())))
    p = p[ok].copy()
    p["no_tree_records"] = ~p.STAND_ID.isin(t.STAND_ID)
    counts.append(("3. (kept) of which without tree records = zero-tree plots", int(p.no_tree_records.sum()), 0))
    pd.DataFrame(counts, columns=["step", "n_plots", "dropped"]).to_csv(CAT / "filter_counts.csv", index=False)

    tt = t[t.STAND_ID.isin(p.STAND_ID)]
    m = pd.DataFrame.from_dict({sid: plot_metrics(g) for sid, g in tt.groupby("STAND_ID")}, orient="index")
    m.index.name = "STAND_ID"
    p = p.merge(m, left_on="STAND_ID", right_index=True, how="left")
    zero = p.no_tree_records
    for c in ["live_ba_m2ha", "snag_ba_m2ha", "conifer_ba_m2ha", "hardwood_ba_m2ha", "live_tree_density_per_ha",
              "snag_density_per_ha", "large_tree_density_per_ha", "very_large_tree_density_per_ha", "n_tree_records",
              "n_live_records", "n_species_live"]:
        p.loc[zero, c] = 0
    p["suspect_tally"] = p.STAND_ID.isin(t.loc[t.tally_record, "STAND_ID"])
    p["elev_m"] = p.ELEVFT * FT2M
    p = p.rename(columns={"LATITUDE": "lat", "LONGITUDE": "lon", "INV_YEAR": "year", "STAND_ID": "plot_id",
                          "LIDAR_YEAR": "source_lidar_year", "LIDAR_UNIT": "source_lidar_unit", "PROJECT": "project",
                          "SLOPE": "slope_pct", "ASPECT": "aspect_deg", "VARIANT": "fvs_variant",
                          "PLOT_TYPE": "plot_type", "PV_CODE": "pv_code"})
    p["year"] = p.year.astype(int)
    p["source_lidar_year"] = p.source_lidar_year.astype(int)
    p = p.drop(columns=["ELEVFT", "COMMENTS_2", "COMMENTS_3", "COMMENTS_4"])
    p.to_parquet(RAW / "derived/plots_metric.parquet", index=False)

    s = p.groupby("project").agg(n_plots=("plot_id", "size"), inv_years=("year", lambda x: f"{x.min()}-{x.max()}"),
                                 source_lidar_years=("source_lidar_year", lambda x: ",".join(map(str, sorted(set(x))))),
                                 subplot_area_m2=("subplot_area_m2", lambda x: ",".join(f"{v:.0f}" for v in sorted(set(x.round(0))))),
                                 n_subplots=("n_subplots", "max"), zero_tree=("no_tree_records", "sum"),
                                 live_ba_median=("live_ba_m2ha", "median"), live_ba_max=("live_ba_m2ha", "max"),
                                 ht_measured_frac_median=("ht_measured_frac", "median"),
                                 top_height_imp_median=("top_height_m_imp", "median"))
    s.round(2).to_csv(CAT / "project_summary.csv")
    print(pd.read_csv(CAT / "filter_counts.csv").to_string(index=False))
    print(pd.read_csv(CAT / "tree_qc_counts.csv").to_string(index=False))
    print(s.round(2).to_string())


if __name__ == "__main__":
    main()
