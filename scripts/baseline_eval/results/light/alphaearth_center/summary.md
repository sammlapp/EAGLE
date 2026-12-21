# alphaearth_center: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.591 | 0.30 - 0.78            |           1 | center    |       443 |      449 |                0 |               0.187 |     0.591 |      0.569 | 0.607 |    0.067 |          15 |
| nlcd_level1         |   0.727 | 0.35 - 0.85            |           1 | center    |       443 |      449 |                0 |               0.187 |     0.727 |      0.692 | 0.744 |    0.125 |           8 |
| nlcd_forest         |   0.911 | 0.85 - 0.95            |           1 | center    |       424 |      431 |                0 |               0.191 |     0.911 |      0.899 | 0.921 |    0.5   |           2 |
| pnw_cms_species     |   0.332 | 0.00 - 0.81            |           1 | center    |       706 |      469 |                0 |               0.982 |     0.332 |      0.27  | 0.503 |    0.062 |          16 |
| lfrdb_ecosys        |   0.244 | 0.00 - 0.71            |           1 | center    |      4041 |     3986 |                0 |               0.996 |     0.244 |      0.167 | 0.262 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.221 | 0.00 - 0.75            |           1 | center    |      4041 |     3985 |                0 |               0.996 |     0.221 |      0.148 | 0.23  |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.372 | 0.00 - 0.91            |           1 | center    |      3441 |     2667 |                0 |               0.624 |     0.372 |      0.281 | 0.41  |    0.018 |          57 |
| nps_vmi_group       |   0.353 | 0.00 - 0.93            |           1 | center    |      3441 |     2667 |                0 |               0.624 |     0.353 |      0.256 | 0.308 |    0.01  |          96 |
| vegbench_formation  |   0.414 | 0.00 - 0.59            |           1 | center    |      6163 |     3277 |                0 |               0.472 |     0.414 |      0.32  | 0.473 |    0.062 |          16 |
| vegbench_division   |   0.433 | 0.00 - 0.60            |           1 | center    |      6163 |     3277 |                0 |               0.472 |     0.433 |      0.325 | 0.427 |    0.048 |          21 |
| vegbench_macrogroup |   0.344 | 0.00 - 0.64            |           1 | center    |      6163 |     3277 |                0 |               0.472 |     0.344 |      0.257 | 0.326 |    0.026 |          38 |
| vegbench_group      |   0.293 | 0.00 - 0.65            |           1 | center    |      6163 |     3277 |                0 |               0.472 |     0.293 |      0.2   | 0.266 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.897 |     0.264 | 0.32 - 1.00                 | 0.00 - 1.00              |           1 | center    |      1386 |     1402 |                0 |               0.17  |        0.897 |             0.037 |         346 |
| butterflies_occurrence   |   0.734 |     0.388 | 0.00 - 1.00                 | 0.01 - 1.00              |           1 | center    |       136 |      129 |                0 |               0.343 |        0.734 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.771 |     0.156 | 0.15 - 1.00                 | 0.00 - 1.00              |           1 | center    |      1595 |     1814 |                0 |               0     |        0.771 |             0.035 |         150 |
| satbird_winter_occupancy |   0.925 |     0.425 | 0.16 - 1.00                 | 0.00 - 1.00              |           1 | center    |     34327 |     6187 |                0 |               0     |        0.925 |             0.087 |         587 |
| satbird_summer_occupancy |   0.937 |     0.411 | 0.12 - 1.00                 | 0.00 - 0.95              |           1 | center    |     75846 |    16575 |                0 |               0     |        0.937 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.583 |        0.407 |          0.296 |          nan     |            nan     |          nan     |           nan     | 0.30 - 0.66             |         nan | center    |      4650 |     4583 |              678 |               0.094 |     0.481 |           0.685 |           8 |
| ofo_trees |     nan |         nan     |        0.42  |        nan     |            0.276 |              0.277 |          nan     |             0.081 | -0.02 - 0.57            |         nan | center    |       117 |       49 |                0 |               0     |     0.269 |           0.598 |           7 |
| neon_vst  |     nan |         nan     |        0.335 |        nan     |            0.281 |              0.236 |            0.305 |           nan     | 0.09 - 0.43             |         nan | center    |      1163 |      417 |                0 |               0.328 |     0.287 |           0.607 |          11 |
| pnw_cms   |     nan |         nan     |        0.547 |        nan     |            0.301 |              0.34  |          nan     |             0.254 | 0.10 - 0.60             |         nan | center    |       938 |      640 |                0 |               0.978 |     0.4   |           0.66  |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | center    | cover_gap    | TotalFoliarCover_pct      |  0.664 |      0.807 |  13.137 |     22.651 |      4650 |     4583 |
| blm_aim   | center    | cover_gap    | AH_ShrubCover_pct         |  0.546 |      0.752 |   9.236 |     13.702 |      4650 |     4583 |
| blm_aim   | center    | cover_gap    | AH_SagebrushCover_pct     |  0.533 |      0.778 |   8.291 |     12.135 |      4650 |     4583 |
| blm_aim   | center    | cover_gap    | GapCover_101_plus_pct     |  0.588 |      0.77  |  16.947 |     26.392 |      4176 |     4142 |
| blm_aim   | center    | height       | Hgt_Woody_Avg_cm          |  0.463 |      0.631 |  53.383 |     72.87  |      4273 |     4223 |
| blm_aim   | center    | height       | Hgt_Shrub_Avg_cm          |  0.347 |      0.552 |  21.374 |     26.448 |      4103 |     4011 |
| blm_aim   | center    | height       | Hgt_Herbaceous_Avg_cm     |  0.411 |      0.644 |   9.451 |     12.318 |      4563 |     4497 |
| blm_aim   | center    | richness     | NumSpp_Total_n            |  0.296 |      0.549 |   6.577 |      7.837 |      4650 |     4583 |
| ofo_trees | center    | basal_area   | live_ba_m2ha              |  0.569 |      0.873 |  18.795 |     28.621 |       109 |       47 |
| ofo_trees | center    | basal_area   | snag_ba_m2ha              | -0.017 |      0.044 |   9.43  |      9.351 |       107 |       47 |
| ofo_trees | center    | composition  | conifer_ba_fraction       |  0.081 |      0.554 |   0.375 |      0.391 |       106 |       40 |
| ofo_trees | center    | size_density | qmd_cm                    |  0.074 |      0.466 |  13.95  |     14.493 |       100 |       26 |
| ofo_trees | center    | size_density | large_tree_density_per_ha |  0.259 |      0.712 |  22.188 |     25.775 |       109 |       47 |
| ofo_trees | center    | size_density | live_tree_density_per_ha  |  0.499 |      0.823 |  90.959 |    128.548 |       109 |       47 |
| ofo_trees | center    | height       | top_height_m              |  0.42  |      0.711 |   7.111 |      9.34  |        88 |       42 |
| neon_vst  | center    | basal_area   | live_ba_m2ha              |  0.434 |      0.814 |  12.593 |     16.74  |      1162 |      417 |
| neon_vst  | center    | basal_area   | snag_ba_m2ha              |  0.128 |      0.41  |   3.869 |      4.143 |      1162 |      417 |
| neon_vst  | center    | size_density | live_tree_density_per_ha  |  0.352 |      0.619 | 269.884 |    335.281 |      1162 |      417 |
| neon_vst  | center    | size_density | qmd_cm                    |  0.086 |      0.342 |  10.252 |     10.721 |       803 |      270 |
| neon_vst  | center    | size_density | large_tree_density_per_ha |  0.275 |      0.588 |  20.523 |     24.097 |      1162 |      417 |
| neon_vst  | center    | size_density | ba_gini                   |  0.232 |      0.499 |   0.121 |      0.139 |       749 |      253 |
| neon_vst  | center    | understory   | small_stem_density_log    |  0.305 |      0.399 |   2.976 |      3.57  |      1155 |      417 |
| neon_vst  | center    | height       | top_height_m              |  0.316 |      0.789 |   5.804 |      7.016 |       877 |      235 |
| neon_vst  | center    | height       | max_height_m              |  0.411 |      0.783 |   6.24  |      8.128 |       877 |      235 |
| neon_vst  | center    | height       | lorey_height_m            |  0.284 |      0.754 |   5.966 |      7.048 |       783 |      218 |
| neon_vst  | center    | height       | height_sd_m               |  0.33  |      0.681 |   2.319 |      2.834 |       733 |      205 |
| pnw_cms   | center    | basal_area   | live_ba_m2ha              |  0.507 |      0.776 |  27.709 |     39.445 |       938 |      640 |
| pnw_cms   | center    | basal_area   | snag_ba_m2ha              |  0.096 |      0.401 |  11.642 |     12.242 |       938 |      640 |
| pnw_cms   | center    | composition  | conifer_ba_fraction       |  0.254 |      0.575 |   0.201 |      0.233 |       912 |      611 |
| pnw_cms   | center    | size_density | live_tree_density_per_ha  |  0.244 |      0.588 | 229.085 |    263.443 |       938 |      640 |
| pnw_cms   | center    | size_density | qmd_cm                    |  0.457 |      0.702 |  16.593 |     22.52  |       871 |      586 |
| pnw_cms   | center    | size_density | large_tree_density_per_ha |  0.429 |      0.699 |  40.853 |     54.04  |       938 |      640 |
| pnw_cms   | center    | size_density | ba_gini                   |  0.229 |      0.485 |   0.146 |      0.166 |       829 |      553 |
| pnw_cms   | center    | height       | top_height_m              |  0.598 |      0.794 |  10.042 |     15.831 |       760 |      463 |
| pnw_cms   | center    | height       | max_height_m              |  0.574 |      0.77  |  13.405 |     20.541 |       760 |      463 |
| pnw_cms   | center    | height       | lorey_height_m            |  0.554 |      0.757 |  11.534 |     17.27  |       727 |      440 |
| pnw_cms   | center    | height       | height_sd_m               |  0.464 |      0.715 |   5.294 |      7.232 |       689 |      411 |
