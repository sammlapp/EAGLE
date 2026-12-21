# forpt: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling         |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.286 | 0.00 - 0.59            |           1 | cookie_r15m+loc |       414 |      421 |               57 |               0.187 |     0.286 |      0.292 | 0.35  |    0.067 |          15 |
| nlcd_level1         |   0.393 | 0.00 - 0.71            |           1 | cookie_r15m+loc |       414 |      421 |               57 |               0.187 |     0.393 |      0.407 | 0.504 |    0.125 |           8 |
| nlcd_forest         |   0.822 | 0.74 - 0.92            |           1 | cookie_r15m+loc |       395 |      404 |               56 |               0.191 |     0.822 |      0.832 | 0.879 |    0.5   |           2 |
| lfrdb_ecosys        |   0.167 | 0.00 - 1.00            |           1 | cookie_r50m+loc |      3752 |     3558 |              717 |               0.996 |     0.167 |      0.136 | 0.182 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.152 | 0.00 - 0.67            |           1 | cookie_r50m+loc |      3752 |     3557 |              717 |               0.996 |     0.152 |      0.119 | 0.182 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.277 | 0.00 - 0.91            |           1 | cookie_r30m+loc |      3334 |     2425 |              349 |               0.624 |     0.277 |      0.243 | 0.38  |    0.018 |          55 |
| nps_vmi_group       |   0.216 | 0.00 - 0.91            |           1 | cookie_r30m+loc |      3334 |     2425 |              349 |               0.624 |     0.216 |      0.172 | 0.306 |    0.011 |          94 |
| vegbench_formation  |   0.275 | 0.00 - 0.58            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.275 |      0.251 | 0.432 |    0.062 |          16 |
| vegbench_division   |   0.275 | 0.00 - 0.56            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.275 |      0.245 | 0.412 |    0.048 |          21 |
| vegbench_macrogroup |   0.25  | 0.00 - 0.53            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.25  |      0.195 | 0.281 |    0.026 |          38 |
| vegbench_group      |   0.205 | 0.00 - 0.56            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.205 |      0.155 | 0.224 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.852 |     0.215 | 0.13 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1386 |     1402 |                0 |               0.17  |        0.852 |             0.037 |         346 |
| butterflies_occurrence   |   0.736 |     0.379 | 0.00 - 1.00                 | 0.01 - 1.00              |           1 | cookie_r50m+loc  |       135 |      129 |                1 |               0.343 |        0.736 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.692 |     0.118 | 0.00 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1568 |     1721 |              120 |               0     |        0.692 |             0.035 |         148 |
| satbird_winter_occupancy |   0.906 |     0.406 | 0.22 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     32887 |     5883 |             1744 |               0     |        0.906 |             0.087 |         584 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling           |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.344 |        0.336 |          0.254 |          nan     |            nan     |          nan     |           nan     | 0.20 - 0.55             |         nan | cookie_r22.9m+loc |      4511 |     4456 |              944 |               0.094 |     0.33  |           0.566 |           8 |
| ofo_trees |     nan |         nan     |        0.668 |        nan     |            0.314 |              0.426 |          nan     |             0.633 | 0.11 - 0.67             |         nan | cookie_r30m+loc   |        82 |       23 |                4 |               0     |     0.458 |           0.711 |           7 |
| neon_vst  |     nan |         nan     |        0.64  |        nan     |            0.314 |              0.353 |            0.173 |           nan     | 0.03 - 0.68             |         nan | cookie_r11.3m+loc |      1081 |      397 |              102 |               0.328 |     0.412 |           0.672 |          12 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling           | group        | target                    |    r2 |   spearman |     rmse |   test_std |   n_train |   n_test |
|:----------|:------------------|:-------------|:--------------------------|------:|-----------:|---------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m+loc | cover_gap    | TotalFoliarCover_pct      | 0.398 |      0.621 |   17.594 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc | cover_gap    | AH_ShrubCover_pct         | 0.292 |      0.57  |   11.481 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc | cover_gap    | AH_SagebrushCover_pct     | 0.321 |      0.624 |   10.04  |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc | cover_gap    | GapCover_101_plus_pct     | 0.366 |      0.594 |   21.021 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m+loc | height       | Hgt_Woody_Avg_cm          | 0.554 |      0.599 |   48.574 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m+loc | height       | Hgt_Shrub_Avg_cm          | 0.252 |      0.522 |   22.464 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m+loc | height       | Hgt_Herbaceous_Avg_cm     | 0.202 |      0.456 |   11.029 |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m+loc | richness     | NumSpp_Total_n            | 0.254 |      0.539 |    6.749 |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r30m+loc   | basal_area   | live_ba_m2ha              | 0.513 |      0.702 |   13.163 |     18.864 |        75 |       22 |
| ofo_trees | cookie_r30m+loc   | basal_area   | snag_ba_m2ha              | 0.115 |      0.509 |    6.384 |      6.785 |        73 |       22 |
| ofo_trees | cookie_r30m+loc   | composition  | conifer_ba_fraction       | 0.633 |      0.827 |    0.134 |      0.221 |        74 |       22 |
| ofo_trees | cookie_r30m+loc   | size_density | qmd_cm                    | 0.546 |      0.73  |    9.001 |     13.359 |        74 |       22 |
| ofo_trees | cookie_r30m+loc   | size_density | large_tree_density_per_ha | 0.317 |      0.539 |   18.754 |     22.69  |        75 |       22 |
| ofo_trees | cookie_r30m+loc   | size_density | live_tree_density_per_ha  | 0.416 |      0.775 |   83.6   |    109.35  |        75 |       22 |
| ofo_trees | cookie_r30m+loc   | height       | top_height_m              | 0.668 |      0.894 |    3.474 |      6.031 |        72 |       22 |
| neon_vst  | cookie_r11.3m+loc | basal_area   | live_ba_m2ha              | 0.591 |      0.85  |   10.798 |     16.88  |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | basal_area   | snag_ba_m2ha              | 0.038 |      0.475 |    4.056 |      4.135 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | size_density | live_tree_density_per_ha  | 0.359 |      0.682 |  271.916 |    339.619 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | size_density | qmd_cm                    | 0.408 |      0.582 |    8.408 |     10.926 |       764 |      254 |
| neon_vst  | cookie_r11.3m+loc | size_density | large_tree_density_per_ha | 0.4   |      0.609 |   18.544 |     23.938 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | size_density | ba_gini                   | 0.246 |      0.559 |    0.121 |      0.14  |       718 |      237 |
| neon_vst  | cookie_r11.3m+loc | understory   | small_stem_density_per_ha | 0.034 |      0.403 | 3034.39  |   3087.89  |      1073 |      397 |
| neon_vst  | cookie_r11.3m+loc | understory   | small_stem_density_log    | 0.312 |      0.477 |    2.98  |      3.594 |      1073 |      397 |
| neon_vst  | cookie_r11.3m+loc | height       | top_height_m              | 0.64  |      0.849 |    4.265 |      7.107 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc | height       | max_height_m              | 0.667 |      0.87  |    4.755 |      8.245 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc | height       | lorey_height_m            | 0.677 |      0.873 |    4.065 |      7.148 |       744 |      202 |
| neon_vst  | cookie_r11.3m+loc | height       | height_sd_m               | 0.578 |      0.831 |    1.891 |      2.91  |       702 |      189 |
