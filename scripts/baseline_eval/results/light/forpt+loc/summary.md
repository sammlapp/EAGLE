# forpt: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling                |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-----------------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.286 | 0.00 - 0.59            |           1 | cookie_r15m+loc        |       414 |      421 |               57 |               0.187 |     0.286 |      0.292 | 0.35  |    0.067 |          15 |
| nlcd_level1         |   0.393 | 0.00 - 0.71            |           1 | cookie_r15m+loc        |       414 |      421 |               57 |               0.187 |     0.393 |      0.407 | 0.504 |    0.125 |           8 |
| nlcd_forest         |   0.822 | 0.74 - 0.92            |           1 | cookie_r15m+loc        |       395 |      404 |               56 |               0.191 |     0.822 |      0.832 | 0.879 |    0.5   |           2 |
| pnw_cms_species     |   0.259 | 0.00 - 0.84            |           1 | cookie_r11.3-17.9m+loc |       702 |      467 |                6 |               0.982 |     0.259 |      0.206 | 0.537 |    0.062 |          16 |
| lfrdb_ecosys        |   0.167 | 0.00 - 1.00            |           1 | cookie_r50m+loc        |      3752 |     3558 |              717 |               0.996 |     0.167 |      0.136 | 0.182 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.152 | 0.00 - 0.67            |           1 | cookie_r50m+loc        |      3752 |     3557 |              717 |               0.996 |     0.152 |      0.119 | 0.182 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.277 | 0.00 - 0.91            |           1 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.277 |      0.243 | 0.38  |    0.018 |          55 |
| nps_vmi_group       |   0.216 | 0.00 - 0.91            |           1 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.216 |      0.172 | 0.306 |    0.011 |          94 |
| vegbench_formation  |   0.275 | 0.00 - 0.58            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.275 |      0.251 | 0.432 |    0.062 |          16 |
| vegbench_division   |   0.275 | 0.00 - 0.56            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.275 |      0.245 | 0.412 |    0.048 |          21 |
| vegbench_macrogroup |   0.25  | 0.00 - 0.53            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.25  |      0.195 | 0.281 |    0.026 |          38 |
| vegbench_group      |   0.205 | 0.00 - 0.56            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.205 |      0.155 | 0.224 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.852 |     0.215 | 0.13 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1386 |     1402 |                0 |               0.17  |        0.852 |             0.037 |         346 |
| butterflies_occurrence   |   0.736 |     0.379 | 0.00 - 1.00                 | 0.01 - 1.00              |           1 | cookie_r50m+loc  |       135 |      129 |                1 |               0.343 |        0.736 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.692 |     0.118 | 0.00 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1568 |     1721 |              120 |               0     |        0.692 |             0.035 |         148 |
| satbird_winter_occupancy |   0.906 |     0.406 | 0.22 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     32887 |     5883 |             1744 |               0     |        0.906 |             0.087 |         584 |
| satbird_summer_occupancy |   0.924 |     0.392 | 0.33 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     72669 |    15824 |             3928 |               0     |        0.924 |             0.074 |         612 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling                |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:-----------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.344 |        0.336 |          0.254 |          nan     |            nan     |          nan     |           nan     | 0.20 - 0.55             |         nan | cookie_r22.9m+loc      |      4511 |     4456 |              944 |               0.094 |     0.33  |           0.566 |           8 |
| ofo_trees |     nan |         nan     |        0.725 |        nan     |            0.421 |              0.39  |          nan     |             0.507 | 0.10 - 0.74             |         nan | cookie_r11.1-30m+loc   |       113 |       49 |                4 |               0     |     0.464 |           0.686 |           7 |
| neon_vst  |     nan |         nan     |        0.64  |        nan     |            0.314 |              0.353 |            0.312 |           nan     | 0.04 - 0.68             |         nan | cookie_r11.3m+loc      |      1081 |      397 |              102 |               0.328 |     0.447 |           0.696 |          11 |
| pnw_cms   |     nan |         nan     |        0.782 |        nan     |            0.38  |              0.508 |          nan     |             0.417 | 0.07 - 0.82             |         nan | cookie_r11.3-17.9m+loc |       931 |      638 |                9 |               0.978 |     0.576 |           0.754 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling                | group        | target                    |    r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-----------------------|:-------------|:--------------------------|------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | TotalFoliarCover_pct      | 0.398 |      0.621 |  17.594 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | AH_ShrubCover_pct         | 0.292 |      0.57  |  11.481 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | AH_SagebrushCover_pct     | 0.321 |      0.624 |  10.04  |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc      | cover_gap    | GapCover_101_plus_pct     | 0.366 |      0.594 |  21.021 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m+loc      | height       | Hgt_Woody_Avg_cm          | 0.554 |      0.599 |  48.574 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m+loc      | height       | Hgt_Shrub_Avg_cm          | 0.252 |      0.522 |  22.464 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m+loc      | height       | Hgt_Herbaceous_Avg_cm     | 0.202 |      0.456 |  11.029 |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m+loc      | richness     | NumSpp_Total_n            | 0.254 |      0.539 |   6.749 |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r11.1-30m+loc   | basal_area   | live_ba_m2ha              | 0.741 |      0.914 |  14.579 |     28.621 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | basal_area   | snag_ba_m2ha              | 0.102 |      0.417 |   8.862 |      9.351 |       103 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | composition  | conifer_ba_fraction       | 0.507 |      0.652 |   0.275 |      0.391 |       102 |       40 |
| ofo_trees | cookie_r11.1-30m+loc   | size_density | qmd_cm                    | 0.142 |      0.436 |  13.422 |     14.493 |        96 |       26 |
| ofo_trees | cookie_r11.1-30m+loc   | size_density | large_tree_density_per_ha | 0.385 |      0.703 |  20.216 |     25.775 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | size_density | live_tree_density_per_ha  | 0.643 |      0.828 |  76.769 |    128.548 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m+loc   | height       | top_height_m              | 0.725 |      0.853 |   4.897 |      9.34  |        87 |       42 |
| neon_vst  | cookie_r11.3m+loc      | basal_area   | live_ba_m2ha              | 0.591 |      0.85  |  10.797 |     16.88  |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | basal_area   | snag_ba_m2ha              | 0.038 |      0.475 |   4.056 |      4.135 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | size_density | live_tree_density_per_ha  | 0.359 |      0.682 | 271.905 |    339.619 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | size_density | qmd_cm                    | 0.408 |      0.582 |   8.408 |     10.926 |       764 |      254 |
| neon_vst  | cookie_r11.3m+loc      | size_density | large_tree_density_per_ha | 0.4   |      0.609 |  18.544 |     23.938 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc      | size_density | ba_gini                   | 0.246 |      0.559 |   0.121 |      0.14  |       718 |      237 |
| neon_vst  | cookie_r11.3m+loc      | understory   | small_stem_density_log    | 0.312 |      0.477 |   2.98  |      3.594 |      1073 |      397 |
| neon_vst  | cookie_r11.3m+loc      | height       | top_height_m              | 0.64  |      0.849 |   4.265 |      7.107 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc      | height       | max_height_m              | 0.667 |      0.87  |   4.755 |      8.245 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc      | height       | lorey_height_m            | 0.677 |      0.874 |   4.065 |      7.148 |       744 |      202 |
| neon_vst  | cookie_r11.3m+loc      | height       | height_sd_m               | 0.578 |      0.831 |   1.891 |      2.91  |       702 |      189 |
| pnw_cms   | cookie_r11.3-17.9m+loc | basal_area   | live_ba_m2ha              | 0.689 |      0.857 |  22.018 |     39.495 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | basal_area   | snag_ba_m2ha              | 0.07  |      0.356 |  11.822 |     12.258 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | composition  | conifer_ba_fraction       | 0.417 |      0.588 |   0.178 |      0.234 |       906 |      609 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | live_tree_density_per_ha  | 0.407 |      0.697 | 203.065 |    263.599 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | qmd_cm                    | 0.644 |      0.827 |  13.433 |     22.529 |       866 |      584 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | large_tree_density_per_ha | 0.59  |      0.795 |  34.633 |     54.115 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m+loc | size_density | ba_gini                   | 0.389 |      0.62  |   0.13  |      0.166 |       824 |      552 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | top_height_m              | 0.821 |      0.913 |   6.717 |     15.861 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | max_height_m              | 0.781 |      0.883 |   9.633 |     20.584 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | lorey_height_m            | 0.791 |      0.888 |   7.901 |     17.303 |       727 |      438 |
| pnw_cms   | cookie_r11.3-17.9m+loc | height       | height_sd_m               | 0.736 |      0.872 |   3.718 |      7.236 |       689 |      410 |
