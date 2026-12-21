# OFO trees evaluation set

One row per Open Forest Observatory (OFO) ground-reference plot. The survey unit is **one disc per plot, centred on the
plot coordinates: the largest that fits inside the plot, between 11 and 30 m** (`radius_m`; user decision 2026-12-21, before
that a fixed 30 m disc). Tree metrics are computed from the stem-mapped trees inside that disc, and the lidar and NAIP
features use the same disc (registry `radius_col`).

- 166 plots in 15 projects (California, Sierra Nevada mostly; VP2022 51, Eshom2020 38, TNC2023 24 plots), surveys 2016–2023.
- Each plot is matched to the 3DEP lidar product collected within 3 years of the survey.
- Split: OFO's own `withhold_from_training` flag, kept as published: 117 train, 49 test plots (test share 0.30, so
  `validate_datasets.py` warns). 8 test plots lie 300-500 m from a train plot, all in Eshom2020 (added 2026-12-21).
- Radii: 30 m for 105 plots, 29.2-29.9 m for 4, 11.1 m for 38 (Eshom2020), 17.5 m for 14 (Cambria2021), 13.8-20.1 m for 5.

Built by `data_cleaning/ofo/` from the OFO ground-reference GeoPackages (layers `*_v5`; Zenodo record 22731179,
downloaded 2026-09-14). Every cleaning decision and the
filter counts are in `data_cleaning/ofo/README.md`.

## Files

| file | content |
|---|---|
| `ofo_trees_eval.parquet` | the table (columns below) |
| `targets.csv` | the 7 regression targets: column, unit, reporting group, description, why, train/test counts. Generated from `data_cleaning/ofo/targets.yaml` (edit there). |
| `ofo_split_counts.csv` | plots per project and split, with how many have DBH and top-height targets |
| `ofo_all_plots.parquet` | all 287 OFO plots (`plot_id`, `lat`, `lon`, `year`, `project_name`): the registry `exclude_path`, so pre-training avoids every OFO plot, not only the 166 eval plots |
| `figures/` | `01_map_split.png`, `02_years_and_year_gap.png`, `03_target_distributions.png` |

## Columns

- **Id, location, time:** `plot_id` (OFO plot id), `lat`, `lon` (WGS84, plot centre; 112 raw plots had lat and lon
  swapped, fixed), `year` (survey year from `survey_date`).
- **Targets** (trees >= 25.4 cm DBH unless stated; the disc area is the denominator):

| column | group | meaning |
|---|---|---|
| `live_ba_m2ha` | basal_area | basal area of live trees |
| `snag_ba_m2ha` | basal_area | basal area of standing dead trees |
| `conifer_ba_fraction` | composition | softwood (FIA species code < 300) share of the live basal area of known species; about 2/3 of plots are 1 (pure conifer), 7 of 100 below 0.5. Replaced separate conifer and hardwood basal areas on 2026-12-18 |
| `qmd_cm` | size_density | quadratic mean DBH of live trees (NaN with fewer than 3) |
| `large_tree_density_per_ha` | size_density | live trees with DBH > 75 cm per ha |
| `live_tree_density_per_ha` | size_density | live trees per ha |
| `top_height_m` | height | mean height of the tallest 100 live trees/ha (28 in a 30 m disc, 4 in an 11.1 m one), any DBH |

- **Audit:** `n_trees_disc`, `frac_missing_dbh`, `frac_ba_unknown_status`, `frac_live_ba_unknown_species`,
  `frac_live_big_with_height`.
- **Plot metadata:** `project_name`, `project_id`, `contributor_plot_id`, `hyperplot_id`, `survey_date`,
  `survey_date_approx`, `plot_shape`, `plot_area_ha` (whole plot), `subplots`, `min_dbh`, `min_ht`, `height_measured`,
  `includes_snags`, `includes_damage`, `license_short`, `utm_epsg` (zone of the lidar cookie).
- **Split and lidar:** `test_split`, `product_name_AWS`, `collection_year_AWS`, `year_diff_AWS`, `signed_year_diff`,
  `als_site_id` (cookie key).

## Caveats and recommended use

- **Missing targets are structural.** FIA codes aside, a target is NaN when the disc cannot support it: FOCAL2020
  (8 plots) has heights but no DBH, so it only has `top_height_m`; STEF2018, CRBLDG2022, MNPK2018 and SJGEO2018 have no
  heights; SSMT2024 recorded no snags. Counts per target: `targets.csv`
  (basal area and densities 107-109 train / 47 test; QMD 100 / 26, since many small discs have fewer than 3 live trees).
- **Small discs are noisy.** In an 11.1 m disc (0.039 ha) one tree is 26 trees/ha, against 3.5 in a 30 m disc, so per-hectare
  densities are coarse there and the variance of a target depends on `radius_m`.
- **The test set is small (26-47 plots per target) and dominated by Eshom2020 (24, small discs) and VP2022 (14).** Test R2 is noisy;
  compare feature sets on the same rows and look at Spearman too. Location-only features do well here because
  projects are spatially clustered.
- **Two projects dominate** (VP2022 and TNC2023, Sierra Nevada mixed conifer, 0.29 ha circles that hold a 30 m disc).
- VP2022/TNC2023 (`min_ht` 6-9 m) may omit short broken snags, so `snag_ba_m2ha` can be low there.
- Survey dates are flagged approximate for almost every plot (`survey_date_approx`); the year is reliable.
- Report results per target and as mean R2 per group (basal_area, size_density, height), not one mean over all targets.
