# PNW CMS evaluation set

One row per fixed-area forest inventory plot in WA, OR and ID (Fekety et al. 2020, https://doi.org/10.2737/RDS-2020-0026): 1,578
plots, 938 train / 640 test (`eagle_als.splits`, 0.25 degree blocks). Built by `data_cleaning/pnw_cms/` (its README has the
provenance, filters and caveats). Trees < 12.7 cm DBH were removed by the provider.

| file | content |
|---|---|
| `pnw_cms_eval.parquet` | `plot_id`, `lat`, `lon`, `year`, `radius_m` (the plot's radius, 11.3-17.9 m; features use this disc), targets, `test_split`, plot and lidar metadata (`lidar_source`: 3DEP or NOAA Digital Coast) |
| `targets.csv` | the 11 regression targets with unit, group, description, counts (from `data_cleaning/pnw_cms/targets.yaml`) |
| `dominant_species_counts.csv` | plots per dominant species and split: label `dominant_species` of the task `pnw_cms_species` (species with >= 60% of live basal area; null otherwise) |
| `split_projects.csv` | plots per project and split |
| `imagery_year_gap.csv` | AlphaEarth year minus survey year: median 7 y (0-15). NAIP image year minus survey year: median 1 y (0-9). Quote them next to imagery scores |
| `pnw_cms_all_plots.parquet` | all 2,674 plots with usable coordinates, kept out of pre-training (`exclude_path`) |

- Heights are measured, never imputed: NaN unless >= 90% of the live trees have a height, and for FremontWinemaNF (provider mixed
  in predicted heights). 760 train / 463 test plots have a top height.
- CoosBay is 886 of the 1,578 plots, and each project has one plot size, so plot size and project are confounded.
- 9 plots have no usable lidar at the plot (BuncoRoush 3, CFLRA 2, FSVeg 4), so lidar-based features cover 1,569 plots; imagery features cover all.
