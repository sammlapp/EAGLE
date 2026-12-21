# location_rff: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.188 | 0.05 - 0.37            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.188 |      0.181 | 0.217 |    0.067 |          15 |
| nlcd_level1         |   0.271 | 0.05 - 0.43            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.271 |      0.263 | 0.318 |    0.125 |           8 |
| nlcd_forest         |   0.653 | 0.48 - 0.80            |           1 | location  |       424 |      431 |                0 |               0.191 |     0.653 |      0.64  | 0.708 |    0.5   |           2 |
| pnw_cms_species     |   0.207 | 0.00 - 0.77            |           1 | location  |       706 |      469 |                0 |               0.982 |     0.207 |      0.141 | 0.175 |    0.062 |          16 |
| lfrdb_ecosys        |   0.106 | 0.00 - 0.67            |           1 | location  |      4041 |     3986 |                0 |               0.996 |     0.106 |      0.053 | 0.064 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.114 | 0.00 - 0.67            |           1 | location  |      4041 |     3985 |                0 |               0.996 |     0.114 |      0.063 | 0.08  |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.173 | 0.00 - 0.94            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.173 |      0.127 | 0.224 |    0.018 |          57 |
| nps_vmi_group       |   0.113 | 0.00 - 0.89            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.113 |      0.072 | 0.131 |    0.01  |          96 |
| vegbench_formation  |   0.162 | 0.00 - 0.43            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.162 |      0.091 | 0.119 |    0.062 |          16 |
| vegbench_division   |   0.169 | 0.00 - 0.41            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.169 |      0.115 | 0.122 |    0.048 |          21 |
| vegbench_macrogroup |   0.181 | 0.00 - 0.40            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.181 |      0.09  | 0.072 |    0.026 |          38 |
| vegbench_group      |   0.125 | 0.00 - 0.40            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.125 |      0.052 | 0.061 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.857 |     0.208 | 0.03 - 1.00                 | 0.00 - 1.00              |           1 | location  |      1386 |     1402 |                0 |               0.17  |        0.857 |             0.037 |         346 |
| butterflies_occurrence   |   0.779 |     0.451 | 0.04 - 1.00                 | 0.01 - 1.00              |           1 | location  |       136 |      129 |                0 |               0.343 |        0.779 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.746 |     0.118 | 0.09 - 1.00                 | 0.00 - 0.92              |           1 | location  |      1595 |     1814 |                0 |               0     |        0.746 |             0.035 |         150 |
| satbird_winter_occupancy |   0.893 |     0.357 | 0.12 - 1.00                 | 0.00 - 1.00              |           1 | location  |     34327 |     6187 |                0 |               0     |        0.893 |             0.087 |         587 |
| satbird_summer_occupancy |   0.904 |     0.326 | 0.51 - 1.00                 | 0.00 - 1.00              |           1 | location  |     75846 |    16575 |                0 |               0     |        0.904 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.288 |        0.172 |          0.145 |          nan     |            nan     |          nan     |           nan     | 0.12 - 0.38             |         nan | location  |      4962 |     4949 |                0 |               0.094 |     0.227 |           0.482 |           8 |
| ofo_trees |     nan |         nan     |        0.367 |        nan     |            0.281 |              0.099 |          nan     |             0.233 | -0.28 - 0.54            |         nan | location  |       117 |       49 |                0 |               0     |     0.208 |           0.448 |           7 |
| neon_vst  |     nan |         nan     |        0.206 |        nan     |            0.017 |              0.066 |            0.277 |           nan     | -0.00 - 0.28            |         nan | location  |      1163 |      419 |                0 |               0.314 |     0.127 |           0.37  |          11 |
| pnw_cms   |     nan |         nan     |        0.147 |        nan     |            0.091 |              0.032 |          nan     |             0.13  | -0.04 - 0.19            |         nan | location  |       938 |      640 |                0 |               0.978 |     0.094 |           0.318 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | location  | cover_gap    | TotalFoliarCover_pct      |  0.378 |      0.605 |  17.927 |     22.731 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_ShrubCover_pct         |  0.161 |      0.429 |  12.405 |     13.542 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_SagebrushCover_pct     |  0.245 |      0.553 |  10.452 |     12.029 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | GapCover_101_plus_pct     |  0.369 |      0.604 |  21.365 |     26.887 |      4473 |     4493 |
| blm_aim   | location  | height       | Hgt_Woody_Avg_cm          |  0.122 |      0.381 |  67.35  |     71.891 |      4553 |     4557 |
| blm_aim   | location  | height       | Hgt_Shrub_Avg_cm          |  0.169 |      0.425 |  24.056 |     26.396 |      4378 |     4335 |
| blm_aim   | location  | height       | Hgt_Herbaceous_Avg_cm     |  0.224 |      0.459 |  10.789 |     12.244 |      4868 |     4851 |
| blm_aim   | location  | richness     | NumSpp_Total_n            |  0.145 |      0.402 |   7.2   |      7.787 |      4962 |     4949 |
| ofo_trees | location  | basal_area   | live_ba_m2ha              |  0.535 |      0.745 |  19.509 |     28.621 |       109 |       47 |
| ofo_trees | location  | basal_area   | snag_ba_m2ha              |  0.026 |      0.16  |   9.229 |      9.351 |       107 |       47 |
| ofo_trees | location  | composition  | conifer_ba_fraction       |  0.233 |      0.523 |   0.343 |      0.391 |       106 |       40 |
| ofo_trees | location  | size_density | qmd_cm                    | -0.281 |     -0.242 |  16.404 |     14.493 |       100 |       26 |
| ofo_trees | location  | size_density | large_tree_density_per_ha |  0.174 |      0.583 |  23.427 |     25.775 |       109 |       47 |
| ofo_trees | location  | size_density | live_tree_density_per_ha  |  0.404 |      0.701 |  99.242 |    128.548 |       109 |       47 |
| ofo_trees | location  | height       | top_height_m              |  0.367 |      0.666 |   7.431 |      9.34  |        88 |       42 |
| neon_vst  | location  | basal_area   | live_ba_m2ha              |  0.038 |      0.399 |  16.472 |     16.791 |      1162 |      419 |
| neon_vst  | location  | basal_area   | snag_ba_m2ha              | -0.004 |      0.197 |   4.107 |      4.099 |      1162 |      419 |
| neon_vst  | location  | size_density | live_tree_density_per_ha  |  0.001 |      0.337 | 334.079 |    334.326 |      1162 |      419 |
| neon_vst  | location  | size_density | qmd_cm                    |  0.042 |      0.242 |  10.528 |     10.758 |       803 |      273 |
| neon_vst  | location  | size_density | large_tree_density_per_ha |  0.092 |      0.289 |  23.341 |     24.499 |      1162 |      419 |
| neon_vst  | location  | size_density | ba_gini                   |  0.127 |      0.367 |   0.129 |      0.139 |       751 |      256 |
| neon_vst  | location  | understory   | small_stem_density_log    |  0.277 |      0.459 |   3.026 |      3.558 |      1155 |      419 |
| neon_vst  | location  | height       | top_height_m              |  0.162 |      0.272 |   6.51  |      7.112 |       873 |      235 |
| neon_vst  | location  | height       | max_height_m              |  0.237 |      0.504 |   7.135 |      8.17  |       873 |      235 |
| neon_vst  | location  | height       | lorey_height_m            |  0.175 |      0.408 |   6.467 |      7.118 |       783 |      219 |
| neon_vst  | location  | height       | height_sd_m               |  0.249 |      0.597 |   2.506 |      2.892 |       735 |      206 |
| pnw_cms   | location  | basal_area   | live_ba_m2ha              |  0.162 |      0.46  |  36.119 |     39.445 |       938 |      640 |
| pnw_cms   | location  | basal_area   | snag_ba_m2ha              |  0.021 |      0.148 |  12.113 |     12.242 |       938 |      640 |
| pnw_cms   | location  | composition  | conifer_ba_fraction       |  0.13  |      0.513 |   0.218 |      0.233 |       912 |      611 |
| pnw_cms   | location  | size_density | live_tree_density_per_ha  | -0.037 |      0.08  | 268.252 |    263.443 |       938 |      640 |
| pnw_cms   | location  | size_density | qmd_cm                    |  0.082 |      0.273 |  21.579 |     22.52  |       871 |      586 |
| pnw_cms   | location  | size_density | large_tree_density_per_ha |  0.075 |      0.277 |  51.976 |     54.04  |       938 |      640 |
| pnw_cms   | location  | size_density | ba_gini                   |  0.008 |      0.134 |   0.165 |      0.166 |       829 |      553 |
| pnw_cms   | location  | height       | top_height_m              |  0.189 |      0.458 |  14.257 |     15.831 |       760 |      463 |
| pnw_cms   | location  | height       | max_height_m              |  0.174 |      0.442 |  18.672 |     20.541 |       760 |      463 |
| pnw_cms   | location  | height       | lorey_height_m            |  0.181 |      0.439 |  15.631 |     17.27  |       727 |      440 |
| pnw_cms   | location  | height       | height_sd_m               |  0.045 |      0.271 |   7.068 |      7.232 |       689 |      411 |
