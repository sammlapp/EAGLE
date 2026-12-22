# NEON vegetation structure (`neon_vst`) evaluation table

Forest structure of NEON plots, measured in the field (NEON DP1.10098.001), matched to 3DEP lidar collected within 3 years of the
survey. **One row per 20 x 20 m unit**: a 20 x 20 m plot, or one measured subplot of a 40 x 40 m tower plot. Regression, 11 targets.
Provenance, run order, cleaning rules and decisions: [data_cleaning/neon_vst/](../../data_cleaning/neon_vst/README.md).

## Files

| file | contents |
|---|---|
| `neon_vst_eval.parquet` | 1,582 units (1,163 train / 419 test) of 1,171 plots at 32 NEON sites, surveys 2014-2025 |
| `targets.csv` | the 11 targets: unit, group, definition, reason, rows per split, share of zeros (from `data_cleaning/neon_vst/targets.yaml`) |
| `split_sites.csv` | units and plots per site and split |
| `neon_vst_all_units.parquet` | all unit centres and plot centroids, kept out of pre-training (registry `exclude_path`) |
| `figures/` | split map, target distributions |

## Columns

| column | meaning |
|---|---|
| `unit_id` | unique id of the unit |
| `lat`, `lon` | WGS84 centre of the unit |
| `year`, `date`, `eventID` | the survey used: one per unit, the one closest in time to a 3DEP collection |
| the 11 targets | see `targets.csv`. Trees are >= 10 cm DBH; missing = not measured or too few trees, 0 = NEON recorded an absence |
| `rotation_deg` | angle of the square's sides against the UTM grid of the lidar cookie (degrees, counter-clockwise) |
| `test_split` | True = test. Whole NEON sites (BONA, DELA, JORN, KONZ, NIWO, SCBI, STEI, UKFS) |
| `plotID`, `subplot`, `siteID`, `domainID`, `plotType`, `nlcdClass`, `eventType` | NEON plot metadata (1,003 tower and 579 distributed units) |
| `coordinateUncertainty`, `sampled_area_trees_m2`, `sampled_area_small_m2`, `targetTaxaPresent`, `treesPresent`, `shrubsPresent` | NEON's location uncertainty, sampled areas and presence records |
| `product_name_AWS`, `collection_year_AWS`, `year_diff_AWS`, `als_site_id` | matched lidar product, its year, the gap in years (0 / 1 / 2 / 3: 774 / 468 / 236 / 104 units), cookie id |
| `lidar_fallback` | True for the 100 units moved to another product or survey because the first cookie had no points in the plot |
| `neon_aop_year`, `neon_aop_month`, `neon_aop_product`, `year_diff_NEON` | nearest NEON airborne lidar flight, for a later comparison |

## Caveats

- The test share is 26% because whole sites are held out: scores measure transfer to new sites.
- Units of one tower plot, and plots of one site, are close together and not independent.
- 4 units have no usable lidar. One unit uses a NOAA Digital Coast product (`product_name_AWS` starts with `NOAA_DC`).
- NEON provisional data (2024 and later) are included. NEON reports wrong presence and sampled-area fields in the 2026 release (issue
  117604), to be fixed in RELEASE-2027: rebuild then.
- About half of the units have no snags and 70% no large trees (`frac_zero` in `targets.csv`).
