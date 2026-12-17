"""Summary figures of the PNW CMS plots before the eval export (map + lidar pairing, year gaps, candidate targets).

Inputs: datasets/raw/PNW_CMS/derived/{plots_metric,plots_matched}.parquet (01, 02).
Outputs: data_cleaning/pnw_cms/figures/{01_map_match,02_year_gap,03_targets}.png (they move to the eval folder at export).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAW = Path("datasets/raw/PNW_CMS/derived")
FIG = Path("data_cleaning/pnw_cms/figures")
TARGETS = ["live_ba_m2ha", "snag_ba_m2ha", "dead_ba_fraction", "live_tree_density_per_ha", "qmd_cm",
           "large_tree_density_per_ha", "ba_gini", "conifer_ba_fraction", "top_height_m_imp", "lorey_height_m_imp",
           "height_sd_m_imp", "max_height_m_imp"]


def main():
    """Write the three figures."""
    FIG.mkdir(exist_ok=True)
    p = pd.read_parquet(RAW / "plots_metric.parquet")
    m = pd.read_parquet(RAW / "plots_matched.parquet")
    gap = p.plot_id.map(m.set_index("plot_id").year_diff_AWS)
    status = np.where(gap.isna(), "no EPT footprint", np.where(gap <= 3, "3DEP/NOAA EPT, gap <= 3 y", "3DEP/NOAA EPT, gap > 3 y"))

    fig, ax = plt.subplots(figsize=(7, 6))
    for s, c in (("no EPT footprint", "#bbbbbb"), ("3DEP/NOAA EPT, gap > 3 y", "#e69f00"), ("3DEP/NOAA EPT, gap <= 3 y", "#0072b2")):
        k = status == s
        ax.scatter(p.lon[k], p.lat[k], s=6, c=c, label=f"{s} ({k.sum()})")
    ax.set(xlabel="lon", ylabel="lat", title="PNW CMS plots (RDS-2020-0026) and lidar pairing (3DEP + NOAA EPT)")
    ax.legend(loc="lower left", fontsize=8)
    ax.set_aspect(1 / np.cos(np.radians(45)))
    fig.tight_layout()
    fig.savefig(FIG / "01_map_match.png", dpi=130)

    fig, ax = plt.subplots(figsize=(7, 3.5))
    d = m.signed_year_diff.value_counts().sort_index()
    ax.bar(d.index, d.values, color=["#0072b2" if abs(i) <= 3 else "#e69f00" for i in d.index])
    ax.set(xlabel="3DEP lidar collection year - inventory year", ylabel="plots",
           title=f"Year gap of the nearest 3DEP or NOAA EPT ({len(m)} covered plots)")
    fig.tight_layout()
    fig.savefig(FIG / "02_year_gap.png", dpi=130)

    ev = p.plot_id.isin(m.loc[m.year_diff_AWS <= 3, "plot_id"])
    fig, axs = plt.subplots(3, 4, figsize=(13, 8))
    for ax, c in zip(axs.flat, TARGETS):
        x = p[c].dropna()
        bins = np.histogram_bin_edges(x, 30)
        ax.hist(x, bins, color="#bbbbbb", label="all plots")
        ax.hist(p.loc[ev, c].dropna(), bins, color="#0072b2", label="lidar gap <= 3 y")
        ax.set_title(c, fontsize=9)
    axs.flat[0].legend(fontsize=7)
    fig.suptitle("Candidate plot-level targets (trees >= 12.7 cm DBH)")
    fig.tight_layout()
    fig.savefig(FIG / "03_targets.png", dpi=110)
    print(f"[03] figures -> {FIG}")


if __name__ == "__main__":
    main()
