# NEON vegetation structure (DRAFT, not in the repo yet)

Draft ingestion for NEON DP1.10098.001 paired with 3DEP (AWS EPT) and NEON AOP lidar (DP1.30003.001).
Written 2026-12-17 in a cloud session that could not reach data.neonscience.org, so 01-03 are untested; run on Delta.
Run from the repo root on Delta, e.g. `pixi run python data_cleaning/neon_vst/01_download.py --sites SJER HARV`.

See `PLANNING.md` for the product inventory, lidar coverage, probe results and the decision points.

- `neon_3dep_match.py`: site-level 3DEP coverage (tower +-2 km grid) and AOP years -> catalog/neon_site_3dep_*.csv (run, works)
- `ept_disc.py`: PDAL-free EPT disc reader (laspy + lazrs), used for the 3DEP probe (run, works)
- `01_download.py`, `02_plot_metrics.py`, `03_match_lidar.py`: draft pipeline, decisions marked in docstrings
