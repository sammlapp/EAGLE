# lidr_std: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling                |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-----------------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.26  | 0.00 - 0.53            |           1 | cookie_r15m+loc        |       414 |      421 |               57 |               0.187 |     0.26  |      0.263 | 0.319 |    0.067 |          15 |
| nlcd_level1         |   0.362 | 0.00 - 0.72            |           1 | cookie_r15m+loc        |       414 |      421 |               57 |               0.187 |     0.362 |      0.366 | 0.487 |    0.125 |           8 |
| nlcd_forest         |   0.861 | 0.78 - 0.93            |           1 | cookie_r15m+loc        |       395 |      404 |               56 |               0.191 |     0.861 |      0.856 | 0.891 |    0.5   |           2 |
| pnw_cms_species     |   0.26  | 0.00 - 0.82            |           1 | cookie_r11.3-17.9m+loc |       702 |      467 |                6 |               0.982 |     0.26  |      0.188 | 0.336 |    0.062 |          16 |
| lfrdb_ecosys        |   0.154 | 0.00 - 0.75            |           1 | cookie_r50m+loc        |      3752 |     3558 |              717 |               0.996 |     0.154 |      0.113 | 0.136 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.166 | 0.00 - 1.00            |           1 | cookie_r50m+loc        |      3752 |     3557 |              717 |               0.996 |     0.166 |      0.112 | 0.14  |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.24  | 0.00 - 0.94            |           1 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.24  |      0.199 | 0.33  |    0.018 |          55 |
| nps_vmi_group       |   0.211 | 0.00 - 0.94            |           1 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.211 |      0.161 | 0.237 |    0.011 |          94 |
| vegbench_formation  |   0.235 | 0.00 - 0.51            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.235 |      0.169 | 0.257 |    0.062 |          16 |
| vegbench_division   |   0.221 | 0.00 - 0.49            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.221 |      0.169 | 0.234 |    0.048 |          21 |
| vegbench_macrogroup |   0.21  | 0.00 - 0.52            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.21  |      0.138 | 0.153 |    0.026 |          38 |
| vegbench_group      |   0.169 | 0.00 - 0.55            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.169 |      0.096 | 0.132 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.869 |     0.222 | 0.05 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1386 |     1402 |                0 |               0.17  |        0.869 |             0.037 |         346 |
| butterflies_occurrence   |   0.75  |     0.372 | 0.06 - 1.00                 | 0.01 - 1.00              |           1 | cookie_r50m+loc  |       135 |      129 |                1 |               0.343 |        0.75  |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.761 |     0.125 | 0.03 - 1.00                 | 0.00 - 0.86              |           1 | cookie_r100m+loc |      1568 |     1721 |              120 |               0     |        0.761 |             0.035 |         148 |
| satbird_winter_occupancy |   0.907 |     0.394 | 0.13 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     32887 |     5883 |             1744 |               0     |        0.907 |             0.087 |         584 |
| satbird_summer_occupancy |   0.92  |     0.374 | 0.18 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     72669 |    15824 |             3928 |               0     |        0.92  |             0.074 |         612 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling                |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:-----------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.306 |        0.336 |          0.196 |          nan     |            nan     |          nan     |           nan     | 0.20 - 0.56             |         nan | cookie_r22.9m+loc      |      4511 |     4456 |              944 |               0.094 |     0.303 |           0.541 |           8 |
| ofo_trees |     nan |         nan     |        0.815 |        nan     |            0.411 |              0.524 |          nan     |             0.304 | 0.03 - 0.82             |         nan | cookie_r11.1-30m+loc   |       113 |       49 |                4 |               0     |     0.502 |           0.668 |           7 |
| neon_vst  |     nan |         nan     |        0.784 |        nan     |            0.419 |              0.399 |            0.324 |           nan     | 0.20 - 0.83             |         nan | cookie_r11.3m+loc      |      1081 |      397 |              102 |               0.328 |     0.536 |           0.739 |          11 |
| pnw_cms   |     nan |         nan     |        0.819 |        nan     |            0.408 |              0.531 |          nan     |             0.154 | 0.08 - 0.85             |         nan | cookie_r11.3-17.9m+loc |       931 |      638 |                9 |               0.978 |     0.579 |           0.768 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling                | group        | target                    |    r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-----------------------|:-------------|:--------------------------|------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | TotalFoliarCover_pct      | 0.381 |      0.605 |  17.837 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | AH_ShrubCover_pct         | 0.214 |      0.492 |  12.096 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | AH_SagebrushCover_pct     | 0.266 |      0.575 |  10.438 |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | GapCover_101_plus_pct     | 0.362 |      0.588 |  21.092 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m+loc      | height       | Hgt_Woody_Avg_cm          | 0.563 |      0.646 |  48.109 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m+loc      | height       | Hgt_Shrub_Avg_cm          | 0.226 |      0.499 |  22.857 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m+loc      | height       | Hgt_Herbaceous_Avg_cm     | 0.22  |      0.456 |  10.906 |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m+loc      | richness     | NumSpp_Total_n            | 0.196 |      0.465 |   7.008 |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r11.1-30m+loc   | basal_area   | live_ba_m2ha              | 0.793 |      0.92  |  13.027 |     28.621 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | basal_area   | snag_ba_m2ha              | 0.029 |      0.191 |   9.214 |      9.351 |       103 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | composition  | conifer_ba_fraction       | 0.304 |      0.55  |   0.327 |      0.391 |       102 |       40 |
| ofo_trees | cookie_r11.1-30m+loc   | size_density | qmd_cm                    | 0.422 |      0.577 |  11.017 |     14.493 |        96 |       26 |
| ofo_trees | cookie_r11.1-30m+loc   | size_density | large_tree_density_per_ha | 0.598 |      0.732 |  16.343 |     25.775 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | size_density | live_tree_density_per_ha  | 0.553 |      0.836 |  85.948 |    128.548 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | height       | top_height_m              | 0.815 |      0.871 |   4.014 |      9.34  |        87 |       42 |
| neon_vst  | cookie_r11.3m+loc      | basal_area   | live_ba_m2ha              | 0.637 |      0.878 |  10.176 |     16.88  |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | basal_area   | snag_ba_m2ha              | 0.201 |      0.679 |   3.696 |      4.135 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | size_density | live_tree_density_per_ha  | 0.509 |      0.796 | 237.929 |    339.619 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | size_density | qmd_cm                    | 0.39  |      0.579 |   8.535 |     10.926 |       764 |      254 |
| neon_vst  | cookie_r11.3m+loc      | size_density | large_tree_density_per_ha | 0.417 |      0.609 |  18.275 |     23.938 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | size_density | ba_gini                   | 0.281 |      0.554 |   0.119 |      0.14  |       718 |      237 |
| neon_vst  | cookie_r11.3m+loc      | understory   | small_stem_density_log    | 0.324 |      0.402 |   2.954 |      3.594 |      1073 |      397 |
| neon_vst  | cookie_r11.3m+loc      | height       | top_height_m              | 0.79  |      0.903 |   3.255 |      7.107 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc      | height       | max_height_m              | 0.829 |      0.927 |   3.407 |      8.245 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc      | height       | lorey_height_m            | 0.831 |      0.934 |   2.936 |      7.148 |       744 |      202 |
| neon_vst  | cookie_r11.3m+loc      | height       | height_sd_m               | 0.686 |      0.864 |   1.629 |      2.91  |       702 |      189 |
| pnw_cms   | cookie_r11.3-17.9m+loc | basal_area   | live_ba_m2ha              | 0.735 |      0.89  |  20.33  |     39.495 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | basal_area   | snag_ba_m2ha              | 0.08  |      0.349 |  11.757 |     12.258 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | composition  | conifer_ba_fraction       | 0.154 |      0.55  |   0.215 |      0.234 |       906 |      609 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | live_tree_density_per_ha  | 0.394 |      0.719 | 205.148 |    263.599 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | qmd_cm                    | 0.718 |      0.863 |  11.956 |     22.529 |       866 |      584 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | large_tree_density_per_ha | 0.567 |      0.78  |  35.594 |     54.115 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | ba_gini                   | 0.444 |      0.688 |   0.124 |      0.166 |       824 |      552 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | top_height_m              | 0.833 |      0.915 |   6.473 |     15.861 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | max_height_m              | 0.824 |      0.903 |   8.624 |     20.584 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | lorey_height_m            | 0.845 |      0.912 |   6.807 |     17.303 |       727 |      438 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | height_sd_m               | 0.773 |      0.884 |   3.448 |      7.236 |       689 |      410 |
