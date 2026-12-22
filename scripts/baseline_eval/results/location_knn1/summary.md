# location_knn1: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.269 | 0.04 - 0.37            |          20 | location  |       443 |      449 |                0 |               0.187 |     0.269 |      0.272 | 0.288 |    0.125 |           8 |
| nlcd                |   0.153 | 0.00 - 0.33            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.153 |      0.157 | 0.194 |    0.067 |          15 |
| nlcd_level1         |   0.357 | 0.28 - 0.45            |          20 | location  |       443 |      449 |                0 |               0.187 |     0.357 |      0.355 | 0.375 |    0.167 |           6 |
| nlcd_level1         |   0.261 | 0.00 - 0.38            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.261 |      0.263 | 0.318 |    0.125 |           8 |
| nlcd_forest         |   0.591 | 0.38 - 0.82            |          20 | location  |       424 |      431 |                0 |               0.191 |     0.591 |      0.595 | 0.715 |    0.5   |           2 |
| nlcd_forest         |   0.591 | 0.38 - 0.82            |           1 | location  |       424 |      431 |                0 |               0.191 |     0.591 |      0.595 | 0.715 |    0.5   |           2 |
| pnw_cms_species     |   0.606 | 0.16 - 0.92            |          20 | location  |       706 |      469 |                0 |               0.982 |     0.606 |      0.61  | 0.845 |    0.333 |           3 |
| pnw_cms_species     |   0.197 | 0.00 - 0.86            |           1 | location  |       706 |      469 |                0 |               0.982 |     0.197 |      0.186 | 0.571 |    0.062 |          16 |
| lfrdb_ecosys        |   0.256 | 0.00 - 0.84            |          20 | location  |      4041 |     3986 |                0 |               0.996 |     0.256 |      0.236 | 0.357 |    0.045 |          22 |
| lfrdb_ecosys        |   0.127 | 0.00 - 0.67            |           1 | location  |      4041 |     3986 |                0 |               0.996 |     0.127 |      0.087 | 0.143 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.177 | 0.00 - 0.47            |          20 | location  |      4041 |     3985 |                0 |               0.996 |     0.177 |      0.162 | 0.195 |    0.037 |          27 |
| lfrdb_nvc_group     |   0.124 | 0.00 - 0.75            |           1 | location  |      4041 |     3985 |                0 |               0.996 |     0.124 |      0.095 | 0.145 |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.33  | 0.00 - 0.96            |          20 | location  |      3441 |     2667 |                0 |               0.624 |     0.33  |      0.32  | 0.354 |    0.042 |          24 |
| nps_vmi_macrogroup  |   0.213 | 0.00 - 1.00            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.213 |      0.191 | 0.276 |    0.018 |          57 |
| nps_vmi_group       |   0.338 | 0.00 - 1.00            |          20 | location  |      3441 |     2667 |                0 |               0.624 |     0.338 |      0.33  | 0.369 |    0.043 |          23 |
| nps_vmi_group       |   0.157 | 0.00 - 1.00            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.157 |      0.128 | 0.234 |    0.01  |          96 |
| vegbench_formation  |   0.218 | 0.05 - 0.43            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.218 |      0.216 | 0.291 |    0.091 |          11 |
| vegbench_formation  |   0.149 | 0.00 - 0.42            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.149 |      0.148 | 0.286 |    0.062 |          16 |
| vegbench_division   |   0.188 | 0.00 - 0.43            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.188 |      0.19  | 0.274 |    0.062 |          16 |
| vegbench_division   |   0.142 | 0.00 - 0.42            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.142 |      0.144 | 0.27  |    0.048 |          21 |
| vegbench_macrogroup |   0.159 | 0.00 - 0.38            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.159 |      0.153 | 0.227 |    0.037 |          27 |
| vegbench_macrogroup |   0.114 | 0.00 - 0.37            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.114 |      0.112 | 0.213 |    0.026 |          38 |
| vegbench_group      |   0.139 | 0.00 - 0.51            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.139 |      0.136 | 0.189 |    0.024 |          41 |
| vegbench_group      |   0.093 | 0.00 - 0.47            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.093 |      0.089 | 0.169 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.626 |     0.177 | 0.49 - 0.88                 | 0.01 - 0.85              |          20 | location  |      1386 |     1402 |                0 |               0.17  |        0.626 |             0.088 |         134 |
| bbs_occurrence           |   0.592 |     0.103 | 0.49 - 1.00                 | 0.00 - 1.00              |           1 | location  |      1386 |     1402 |                0 |               0.17  |        0.592 |             0.037 |         346 |
| butterflies_occurrence   |   0.619 |     0.493 | 0.47 - 0.97                 | 0.17 - 0.91              |          20 | location  |       136 |      129 |                0 |               0.343 |        0.619 |             0.408 |          51 |
| butterflies_occurrence   |   0.632 |     0.282 | 0.43 - 1.00                 | 0.01 - 1.00              |           1 | location  |       136 |      129 |                0 |               0.343 |        0.632 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.598 |     0.194 | 0.49 - 0.74                 | 0.01 - 0.85              |          20 | location  |      1595 |     1814 |                0 |               0     |        0.598 |             0.126 |          37 |
| snapshot_usa_occurrence  |   0.538 |     0.061 | 0.48 - 1.00                 | 0.00 - 0.85              |           1 | location  |      1595 |     1814 |                0 |               0     |        0.538 |             0.035 |         150 |
| satbird_winter_occupancy |   0.669 |     0.257 | 0.50 - 0.93                 | 0.00 - 0.89              |          20 | location  |     34327 |     6187 |                0 |               0     |        0.669 |             0.109 |         467 |
| satbird_winter_occupancy |   0.642 |     0.21  | 0.50 - 0.96                 | 0.00 - 0.89              |           1 | location  |     34327 |     6187 |                0 |               0     |        0.642 |             0.087 |         587 |
| satbird_summer_occupancy |   0.661 |     0.21  | 0.50 - 0.91                 | 0.00 - 0.86              |          20 | location  |     75846 |    16575 |                0 |               0     |        0.661 |             0.084 |         540 |
| satbird_summer_occupancy |   0.651 |     0.191 | 0.50 - 1.00                 | 0.00 - 0.86              |           1 | location  |     75846 |    16575 |                0 |               0     |        0.651 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__composition |   r2__size_density |   r2__understory | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|------------------:|-------------------:|-----------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |          -0.058 |       -0.215 |         -0.165 |          nan     |           nan     |            nan     |          nan     | -0.33 - 0.06            |         nan | location  |      4962 |     4949 |                0 |               0.094 |    -0.13  |           0.432 |           8 |
| ofo_trees |     nan |         nan     |       -0.605 |        nan     |           -0.085 |            -0.568 |             -0.057 |          nan     | -0.60 - 0.26            |         nan | location  |       117 |       49 |                0 |               0     |    -0.216 |           0.262 |           7 |
| neon_vst  |     nan |         nan     |        0.016 |        nan     |           -0.361 |           nan     |             -1.414 |           -0.758 | -5.26 - 0.10            |         nan | location  |      1163 |      419 |                0 |               0.314 |    -0.643 |           0.408 |          11 |
| pnw_cms   |     nan |         nan     |       -0.496 |        nan     |           -0.823 |            -0.442 |             -0.782 |          nan     | -1.23 - -0.42           |         nan | location  |       938 |      640 |                0 |               0.978 |    -0.655 |           0.155 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | location  | cover_gap    | TotalFoliarCover_pct      |  0.046 |      0.507 |  22.204 |     22.731 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_ShrubCover_pct         | -0.237 |      0.369 |  15.061 |     13.542 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_SagebrushCover_pct     | -0.098 |      0.511 |  12.602 |     12.029 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | GapCover_101_plus_pct     |  0.058 |      0.504 |  26.095 |     26.887 |      4473 |     4493 |
| blm_aim   | location  | height       | Hgt_Woody_Avg_cm          | -0.116 |      0.418 |  75.946 |     71.891 |      4553 |     4557 |
| blm_aim   | location  | height       | Hgt_Shrub_Avg_cm          | -0.332 |      0.351 |  30.466 |     26.396 |      4378 |     4335 |
| blm_aim   | location  | height       | Hgt_Herbaceous_Avg_cm     | -0.197 |      0.372 |  13.396 |     12.244 |      4868 |     4851 |
| blm_aim   | location  | richness     | NumSpp_Total_n            | -0.165 |      0.423 |   8.404 |      7.787 |      4962 |     4949 |
| ofo_trees | location  | basal_area   | live_ba_m2ha              |  0.261 |      0.486 |  24.604 |     28.621 |       109 |       47 |
| ofo_trees | location  | basal_area   | snag_ba_m2ha              | -0.431 |      0.181 |  11.187 |      9.351 |       107 |       47 |
| ofo_trees | location  | composition  | conifer_ba_fraction       | -0.568 |      0.297 |   0.49  |      0.391 |       106 |       40 |
| ofo_trees | location  | size_density | qmd_cm                    | -0.216 |      0.51  |  15.985 |     14.493 |       100 |       26 |
| ofo_trees | location  | size_density | large_tree_density_per_ha | -0.086 |     -0.229 |  26.867 |     25.775 |       109 |       47 |
| ofo_trees | location  | size_density | live_tree_density_per_ha  |  0.133 |      0.783 | 119.677 |    128.548 |       109 |       47 |
| ofo_trees | location  | height       | top_height_m              | -0.605 |     -0.191 |  11.832 |      9.34  |        88 |       42 |
| neon_vst  | location  | basal_area   | live_ba_m2ha              | -0.559 |      0.239 |  20.963 |     16.791 |      1162 |      419 |
| neon_vst  | location  | basal_area   | snag_ba_m2ha              | -0.163 |      0.196 |   4.421 |      4.099 |      1162 |      419 |
| neon_vst  | location  | size_density | live_tree_density_per_ha  | -5.265 |      0.153 | 836.804 |    334.326 |      1162 |      419 |
| neon_vst  | location  | size_density | qmd_cm                    | -0.035 |      0.383 |  10.945 |     10.758 |       803 |      273 |
| neon_vst  | location  | size_density | large_tree_density_per_ha | -0.1   |      0.533 |  25.692 |     24.499 |      1162 |      419 |
| neon_vst  | location  | size_density | ba_gini                   | -0.255 |      0.434 |   0.155 |      0.139 |       751 |      256 |
| neon_vst  | location  | understory   | small_stem_density_log    | -0.758 |      0.168 |   4.718 |      3.558 |      1155 |      419 |
| neon_vst  | location  | height       | top_height_m              | -0.093 |      0.603 |   7.437 |      7.112 |       873 |      235 |
| neon_vst  | location  | height       | max_height_m              |  0.087 |      0.6   |   7.807 |      8.17  |       873 |      235 |
| neon_vst  | location  | height       | lorey_height_m            |  0.097 |      0.648 |   6.765 |      7.118 |       783 |      219 |
| neon_vst  | location  | height       | height_sd_m               | -0.028 |      0.531 |   2.932 |      2.892 |       735 |      206 |
| pnw_cms   | location  | basal_area   | live_ba_m2ha              | -0.418 |      0.304 |  46.975 |     39.445 |       938 |      640 |
| pnw_cms   | location  | basal_area   | snag_ba_m2ha              | -1.228 |      0.086 |  18.273 |     12.242 |       938 |      640 |
| pnw_cms   | location  | composition  | conifer_ba_fraction       | -0.442 |      0.383 |   0.28  |      0.233 |       912 |      611 |
| pnw_cms   | location  | size_density | live_tree_density_per_ha  | -0.764 |      0.04  | 349.886 |    263.443 |       938 |      640 |
| pnw_cms   | location  | size_density | qmd_cm                    | -0.72  |      0.139 |  29.534 |     22.52  |       871 |      586 |
| pnw_cms   | location  | size_density | large_tree_density_per_ha | -0.883 |      0.205 |  74.153 |     54.04  |       938 |      640 |
| pnw_cms   | location  | size_density | ba_gini                   | -0.763 |      0.079 |   0.221 |      0.166 |       829 |      553 |
| pnw_cms   | location  | height       | top_height_m              | -0.52  |      0.178 |  19.518 |     15.831 |       760 |      463 |
| pnw_cms   | location  | height       | max_height_m              | -0.437 |      0.117 |  24.626 |     20.541 |       760 |      463 |
| pnw_cms   | location  | height       | lorey_height_m            | -0.43  |      0.099 |  20.651 |     17.27  |       727 |      440 |
| pnw_cms   | location  | height       | height_sd_m               | -0.598 |      0.071 |   9.143 |      7.232 |       689 |      411 |
