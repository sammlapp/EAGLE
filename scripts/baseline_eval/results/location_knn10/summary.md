# location_knn10: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.32  | 0.00 - 0.44            |          20 | location  |       443 |      449 |                0 |               0.187 |     0.32  |      0.308 | 0.35  |    0.125 |           8 |
| nlcd                |   0.199 | 0.00 - 0.39            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.199 |      0.189 | 0.252 |    0.067 |          15 |
| nlcd_level1         |   0.371 | 0.26 - 0.49            |          20 | location  |       443 |      449 |                0 |               0.187 |     0.371 |      0.375 | 0.409 |    0.167 |           6 |
| nlcd_level1         |   0.286 | 0.00 - 0.46            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.286 |      0.287 | 0.385 |    0.125 |           8 |
| nlcd_forest         |   0.544 | 0.21 - 0.85            |          20 | location  |       424 |      431 |                0 |               0.191 |     0.544 |      0.529 | 0.749 |    0.5   |           2 |
| nlcd_forest         |   0.544 | 0.21 - 0.85            |           1 | location  |       424 |      431 |                0 |               0.191 |     0.544 |      0.529 | 0.749 |    0.5   |           2 |
| pnw_cms_species     |   0.594 | 0.06 - 0.94            |          20 | location  |       706 |      469 |                0 |               0.982 |     0.594 |      0.591 | 0.868 |    0.333 |           3 |
| pnw_cms_species     |   0.166 | 0.00 - 0.81            |           1 | location  |       706 |      469 |                0 |               0.982 |     0.166 |      0.163 | 0.644 |    0.062 |          16 |
| lfrdb_ecosys        |   0.292 | 0.00 - 0.87            |          20 | location  |      4041 |     3986 |                0 |               0.996 |     0.292 |      0.239 | 0.433 |    0.045 |          22 |
| lfrdb_ecosys        |   0.119 | 0.00 - 0.81            |           1 | location  |      4041 |     3986 |                0 |               0.996 |     0.119 |      0.069 | 0.203 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.197 | 0.00 - 0.86            |          20 | location  |      4041 |     3985 |                0 |               0.996 |     0.197 |      0.156 | 0.315 |    0.037 |          27 |
| lfrdb_nvc_group     |   0.095 | 0.00 - 0.81            |           1 | location  |      4041 |     3985 |                0 |               0.996 |     0.095 |      0.06  | 0.184 |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.34  | 0.00 - 0.85            |          20 | location  |      3441 |     2667 |                0 |               0.624 |     0.34  |      0.301 | 0.39  |    0.042 |          24 |
| nps_vmi_macrogroup  |   0.167 | 0.00 - 0.94            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.167 |      0.14  | 0.291 |    0.018 |          57 |
| nps_vmi_group       |   0.337 | 0.00 - 1.00            |          20 | location  |      3441 |     2667 |                0 |               0.624 |     0.337 |      0.292 | 0.382 |    0.043 |          23 |
| nps_vmi_group       |   0.129 | 0.00 - 0.94            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.129 |      0.106 | 0.258 |    0.01  |          96 |
| vegbench_formation  |   0.257 | 0.05 - 0.47            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.257 |      0.256 | 0.322 |    0.091 |          11 |
| vegbench_formation  |   0.176 | 0.00 - 0.47            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.176 |      0.176 | 0.319 |    0.062 |          16 |
| vegbench_division   |   0.217 | 0.00 - 0.47            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.217 |      0.223 | 0.308 |    0.062 |          16 |
| vegbench_division   |   0.164 | 0.00 - 0.47            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.164 |      0.169 | 0.302 |    0.048 |          21 |
| vegbench_macrogroup |   0.188 | 0.00 - 0.50            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.188 |      0.182 | 0.266 |    0.037 |          27 |
| vegbench_macrogroup |   0.144 | 0.00 - 0.44            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.144 |      0.131 | 0.251 |    0.026 |          38 |
| vegbench_group      |   0.15  | 0.00 - 0.53            |          20 | location  |      6163 |     3277 |                0 |               0.472 |     0.15  |      0.129 | 0.221 |    0.024 |          41 |
| vegbench_group      |   0.102 | 0.00 - 0.52            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.102 |      0.078 | 0.189 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.807 |     0.308 | 0.55 - 0.99                 | 0.03 - 0.94              |          20 | location  |      1386 |     1402 |                0 |               0.17  |        0.807 |             0.088 |         134 |
| bbs_occurrence           |   0.755 |     0.168 | 0.47 - 1.00                 | 0.00 - 0.94              |           1 | location  |      1386 |     1402 |                0 |               0.17  |        0.755 |             0.037 |         346 |
| butterflies_occurrence   |   0.698 |     0.576 | 0.55 - 0.96                 | 0.23 - 0.91              |          20 | location  |       136 |      129 |                0 |               0.343 |        0.698 |             0.408 |          51 |
| butterflies_occurrence   |   0.75  |     0.355 | 0.39 - 1.00                 | 0.01 - 1.00              |           1 | location  |       136 |      129 |                0 |               0.343 |        0.75  |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.711 |     0.264 | 0.49 - 0.93                 | 0.02 - 0.88              |          20 | location  |      1595 |     1814 |                0 |               0     |        0.711 |             0.126 |          37 |
| snapshot_usa_occurrence  |   0.606 |     0.107 | 0.46 - 1.00                 | 0.00 - 0.95              |           1 | location  |      1595 |     1814 |                0 |               0     |        0.606 |             0.035 |         150 |
| satbird_winter_occupancy |   0.843 |     0.415 | 0.52 - 1.00                 | 0.01 - 0.94              |          20 | location  |     34327 |     6187 |                0 |               0     |        0.843 |             0.109 |         467 |
| satbird_winter_occupancy |   0.802 |     0.345 | 0.49 - 1.00                 | 0.00 - 1.00              |           1 | location  |     34327 |     6187 |                0 |               0     |        0.802 |             0.087 |         587 |
| satbird_summer_occupancy |   0.835 |     0.356 | 0.50 - 1.00                 | 0.00 - 0.92              |          20 | location  |     75846 |    16575 |                0 |               0     |        0.835 |             0.084 |         540 |
| satbird_summer_occupancy |   0.813 |     0.325 | 0.49 - 1.00                 | 0.00 - 1.00              |           1 | location  |     75846 |    16575 |                0 |               0     |        0.813 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__composition |   r2__size_density |   r2__understory | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|------------------:|-------------------:|-----------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.356 |        0.204 |          0.252 |          nan     |           nan     |            nan     |          nan     | 0.18 - 0.43             |         nan | location  |      4962 |     4949 |                0 |               0.094 |     0.286 |           0.561 |           8 |
| ofo_trees |     nan |         nan     |        0.325 |        nan     |            0.277 |             0.273 |              0.107 |          nan     | -0.21 - 0.54            |         nan | location  |       117 |       49 |                0 |               0     |     0.21  |           0.444 |           7 |
| neon_vst  |     nan |         nan     |       -0.549 |        nan     |           -0.247 |           nan     |             -0.231 |           -0.001 | -0.96 - 0.00            |         nan | location  |      1163 |      419 |                0 |               0.314 |    -0.329 |           0.192 |          11 |
| pnw_cms   |     nan |         nan     |        0.077 |        nan     |           -0.035 |             0.071 |             -0.062 |          nan     | -0.21 - 0.14            |         nan | location  |       938 |      640 |                0 |               0.978 |     0.005 |           0.239 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | location  | cover_gap    | TotalFoliarCover_pct      |  0.428 |      0.647 |  17.185 |     22.731 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_ShrubCover_pct         |  0.256 |      0.515 |  11.681 |     13.542 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_SagebrushCover_pct     |  0.323 |      0.637 |   9.897 |     12.029 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | GapCover_101_plus_pct     |  0.418 |      0.642 |  20.518 |     26.887 |      4473 |     4493 |
| blm_aim   | location  | height       | Hgt_Woody_Avg_cm          |  0.183 |      0.545 |  64.981 |     71.891 |      4553 |     4557 |
| blm_aim   | location  | height       | Hgt_Shrub_Avg_cm          |  0.209 |      0.496 |  23.469 |     26.396 |      4378 |     4335 |
| blm_aim   | location  | height       | Hgt_Herbaceous_Avg_cm     |  0.219 |      0.47  |  10.821 |     12.244 |      4868 |     4851 |
| blm_aim   | location  | richness     | NumSpp_Total_n            |  0.252 |      0.534 |   6.734 |      7.787 |      4962 |     4949 |
| ofo_trees | location  | basal_area   | live_ba_m2ha              |  0.543 |      0.797 |  19.338 |     28.621 |       109 |       47 |
| ofo_trees | location  | basal_area   | snag_ba_m2ha              |  0.01  |      0.086 |   9.304 |      9.351 |       107 |       47 |
| ofo_trees | location  | composition  | conifer_ba_fraction       |  0.273 |      0.483 |   0.334 |      0.391 |       106 |       40 |
| ofo_trees | location  | size_density | qmd_cm                    | -0.206 |      0.093 |  15.919 |     14.493 |       100 |       26 |
| ofo_trees | location  | size_density | large_tree_density_per_ha |  0.162 |      0.252 |  23.589 |     25.775 |       109 |       47 |
| ofo_trees | location  | size_density | live_tree_density_per_ha  |  0.365 |      0.796 | 102.443 |    128.548 |       109 |       47 |
| ofo_trees | location  | height       | top_height_m              |  0.325 |      0.604 |   7.673 |      9.34  |        88 |       42 |
| neon_vst  | location  | basal_area   | live_ba_m2ha              | -0.344 |      0.093 |  19.466 |     16.791 |      1162 |      419 |
| neon_vst  | location  | basal_area   | snag_ba_m2ha              | -0.151 |      0.17  |   4.397 |      4.099 |      1162 |      419 |
| neon_vst  | location  | size_density | live_tree_density_per_ha  | -0.442 |      0.395 | 401.414 |    334.326 |      1162 |      419 |
| neon_vst  | location  | size_density | qmd_cm                    | -0.045 |      0.113 |  10.998 |     10.758 |       803 |      273 |
| neon_vst  | location  | size_density | large_tree_density_per_ha | -0.428 |      0.243 |  29.271 |     24.499 |      1162 |      419 |
| neon_vst  | location  | size_density | ba_gini                   | -0.011 |      0.385 |   0.139 |      0.139 |       751 |      256 |
| neon_vst  | location  | understory   | small_stem_density_log    | -0.001 |      0.144 |   3.56  |      3.558 |      1155 |      419 |
| neon_vst  | location  | height       | top_height_m              | -0.82  |     -0.047 |   9.594 |      7.112 |       873 |      235 |
| neon_vst  | location  | height       | max_height_m              | -0.965 |     -0.042 |  11.451 |      8.17  |       873 |      235 |
| neon_vst  | location  | height       | lorey_height_m            | -0.417 |      0.229 |   8.475 |      7.118 |       783 |      219 |
| neon_vst  | location  | height       | height_sd_m               |  0.004 |      0.425 |   2.886 |      2.892 |       735 |      206 |
| pnw_cms   | location  | basal_area   | live_ba_m2ha              |  0.143 |      0.408 |  36.514 |     39.445 |       938 |      640 |
| pnw_cms   | location  | basal_area   | snag_ba_m2ha              | -0.212 |      0.103 |  13.479 |     12.242 |       938 |      640 |
| pnw_cms   | location  | composition  | conifer_ba_fraction       |  0.071 |      0.502 |   0.225 |      0.233 |       912 |      611 |
| pnw_cms   | location  | size_density | live_tree_density_per_ha  | -0.103 |      0.106 | 276.71  |    263.443 |       938 |      640 |
| pnw_cms   | location  | size_density | qmd_cm                    | -0.013 |      0.157 |  22.669 |     22.52  |       871 |      586 |
| pnw_cms   | location  | size_density | large_tree_density_per_ha | -0.021 |      0.228 |  54.596 |     54.04  |       938 |      640 |
| pnw_cms   | location  | size_density | ba_gini                   | -0.112 |      0.032 |   0.175 |      0.166 |       829 |      553 |
| pnw_cms   | location  | height       | top_height_m              |  0.072 |      0.293 |  15.252 |     15.831 |       760 |      463 |
| pnw_cms   | location  | height       | max_height_m              |  0.098 |      0.299 |  19.506 |     20.541 |       760 |      463 |
| pnw_cms   | location  | height       | lorey_height_m            |  0.083 |      0.272 |  16.536 |     17.27  |       727 |      440 |
| pnw_cms   | location  | height       | height_sd_m               |  0.055 |      0.229 |   7.03  |      7.232 |       689 |      411 |
