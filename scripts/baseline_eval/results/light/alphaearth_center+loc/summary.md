# alphaearth_center: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling    |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.544 | 0.24 - 0.79            |           1 | center+loc |       443 |      449 |                0 |               0.187 |     0.544 |      0.538 | 0.578 |    0.067 |          15 |
| nlcd_level1         |   0.688 | 0.36 - 0.81            |           1 | center+loc |       443 |      449 |                0 |               0.187 |     0.688 |      0.669 | 0.717 |    0.125 |           8 |
| nlcd_forest         |   0.906 | 0.86 - 0.95            |           1 | center+loc |       424 |      431 |                0 |               0.191 |     0.906 |      0.905 | 0.928 |    0.5   |           2 |
| pnw_cms_species     |   0.334 | 0.00 - 0.83            |           1 | center+loc |       706 |      469 |                0 |               0.982 |     0.334 |      0.283 | 0.488 |    0.062 |          16 |
| lfrdb_ecosys        |   0.263 | 0.00 - 1.00            |           1 | center+loc |      4041 |     3986 |                0 |               0.996 |     0.263 |      0.2   | 0.289 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.212 | 0.00 - 0.82            |           1 | center+loc |      4041 |     3985 |                0 |               0.996 |     0.212 |      0.154 | 0.246 |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.343 | 0.00 - 0.93            |           1 | center+loc |      3441 |     2667 |                0 |               0.624 |     0.343 |      0.302 | 0.423 |    0.018 |          57 |
| nps_vmi_group       |   0.29  | 0.00 - 0.97            |           1 | center+loc |      3441 |     2667 |                0 |               0.624 |     0.29  |      0.24  | 0.347 |    0.01  |          96 |
| vegbench_formation  |   0.382 | 0.00 - 0.60            |           1 | center+loc |      6163 |     3277 |                0 |               0.472 |     0.382 |      0.333 | 0.503 |    0.062 |          16 |
| vegbench_division   |   0.387 | 0.00 - 0.61            |           1 | center+loc |      6163 |     3277 |                0 |               0.472 |     0.387 |      0.331 | 0.458 |    0.048 |          21 |
| vegbench_macrogroup |   0.322 | 0.00 - 0.59            |           1 | center+loc |      6163 |     3277 |                0 |               0.472 |     0.322 |      0.263 | 0.351 |    0.026 |          38 |
| vegbench_group      |   0.272 | 0.00 - 0.66            |           1 | center+loc |      6163 |     3277 |                0 |               0.472 |     0.272 |      0.194 | 0.286 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling    |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.896 |     0.266 | 0.52 - 1.00                 | 0.00 - 1.00              |           1 | center+loc |      1386 |     1402 |                0 |               0.17  |        0.896 |             0.037 |         346 |
| butterflies_occurrence   |   0.774 |     0.44  | 0.02 - 1.00                 | 0.01 - 1.00              |           1 | center+loc |       136 |      129 |                0 |               0.343 |        0.774 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.755 |     0.139 | 0.01 - 1.00                 | 0.00 - 1.00              |           1 | center+loc |      1595 |     1814 |                0 |               0     |        0.755 |             0.035 |         150 |
| satbird_winter_occupancy |   0.93  |     0.465 | 0.16 - 1.00                 | 0.00 - 1.00              |           1 | center+loc |     34327 |     6187 |                0 |               0     |        0.93  |             0.087 |         587 |
| satbird_summer_occupancy |   0.943 |     0.461 | 0.13 - 1.00                 | 0.00 - 1.00              |           1 | center+loc |     75846 |    16575 |                0 |               0     |        0.943 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling    |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:-----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.599 |        0.415 |          0.368 |          nan     |            nan     |          nan     |           nan     | 0.35 - 0.68             |         nan | center+loc |      4650 |     4583 |              678 |               0.094 |     0.501 |           0.702 |           8 |
| ofo_trees |     nan |         nan     |        0.528 |        nan     |            0.366 |              0.344 |          nan     |             0.275 | 0.02 - 0.71             |         nan | center+loc |       117 |       49 |                0 |               0     |     0.367 |           0.604 |           7 |
| neon_vst  |     nan |         nan     |        0.422 |        nan     |            0.311 |              0.247 |            0.346 |           nan     | 0.08 - 0.49             |         nan | center+loc |      1163 |      417 |                0 |               0.328 |     0.331 |           0.633 |          11 |
| pnw_cms   |     nan |         nan     |        0.562 |        nan     |            0.294 |              0.33  |          nan     |             0.257 | 0.08 - 0.62             |         nan | center+loc |       938 |      640 |                0 |               0.978 |     0.401 |           0.658 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling    | group        | target                    |    r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-----------|:-------------|:--------------------------|------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | center+loc | cover_gap    | TotalFoliarCover_pct      | 0.679 |      0.817 |  12.835 |     22.651 |      4650 |     4583 |
| blm_aim   | center+loc | cover_gap    | AH_ShrubCover_pct         | 0.56  |      0.76  |   9.093 |     13.702 |      4650 |     4583 |
| blm_aim   | center+loc | cover_gap    | AH_SagebrushCover_pct     | 0.55  |      0.781 |   8.14  |     12.135 |      4650 |     4583 |
| blm_aim   | center+loc | cover_gap    | GapCover_101_plus_pct     | 0.607 |      0.783 |  16.553 |     26.392 |      4176 |     4142 |
| blm_aim   | center+loc | height       | Hgt_Woody_Avg_cm          | 0.47  |      0.62  |  53.045 |     72.87  |      4273 |     4223 |
| blm_aim   | center+loc | height       | Hgt_Shrub_Avg_cm          | 0.353 |      0.572 |  21.266 |     26.448 |      4103 |     4011 |
| blm_aim   | center+loc | height       | Hgt_Herbaceous_Avg_cm     | 0.423 |      0.652 |   9.358 |     12.318 |      4563 |     4497 |
| blm_aim   | center+loc | richness     | NumSpp_Total_n            | 0.368 |      0.628 |   6.23  |      7.837 |      4650 |     4583 |
| ofo_trees | center+loc | basal_area   | live_ba_m2ha              | 0.713 |      0.869 |  15.331 |     28.621 |       109 |       47 |
| ofo_trees | center+loc | basal_area   | snag_ba_m2ha              | 0.018 |      0.165 |   9.265 |      9.351 |       107 |       47 |
| ofo_trees | center+loc | composition  | conifer_ba_fraction       | 0.275 |      0.563 |   0.333 |      0.391 |       106 |       40 |
| ofo_trees | center+loc | size_density | qmd_cm                    | 0.074 |      0.375 |  13.944 |     14.493 |       100 |       26 |
| ofo_trees | center+loc | size_density | large_tree_density_per_ha | 0.313 |      0.726 |  21.36  |     25.775 |       109 |       47 |
| ofo_trees | center+loc | size_density | live_tree_density_per_ha  | 0.645 |      0.8   |  76.62  |    128.548 |       109 |       47 |
| ofo_trees | center+loc | height       | top_height_m              | 0.528 |      0.729 |   6.414 |      9.34  |        88 |       42 |
| neon_vst  | center+loc | basal_area   | live_ba_m2ha              | 0.442 |      0.782 |  12.508 |     16.74  |      1162 |      417 |
| neon_vst  | center+loc | basal_area   | snag_ba_m2ha              | 0.18  |      0.591 |   3.751 |      4.143 |      1162 |      417 |
| neon_vst  | center+loc | size_density | live_tree_density_per_ha  | 0.405 |      0.676 | 258.726 |    335.281 |      1162 |      417 |
| neon_vst  | center+loc | size_density | qmd_cm                    | 0.081 |      0.299 |  10.279 |     10.721 |       803 |      270 |
| neon_vst  | center+loc | size_density | large_tree_density_per_ha | 0.281 |      0.578 |  20.431 |     24.097 |      1162 |      417 |
| neon_vst  | center+loc | size_density | ba_gini                   | 0.222 |      0.499 |   0.122 |      0.139 |       749 |      253 |
| neon_vst  | center+loc | understory   | small_stem_density_log    | 0.346 |      0.48  |   2.887 |      3.57  |      1155 |      417 |
| neon_vst  | center+loc | height       | top_height_m              | 0.419 |      0.784 |   5.348 |      7.016 |       877 |      235 |
| neon_vst  | center+loc | height       | max_height_m              | 0.485 |      0.78  |   5.832 |      8.128 |       877 |      235 |
| neon_vst  | center+loc | height       | lorey_height_m            | 0.377 |      0.755 |   5.565 |      7.048 |       783 |      218 |
| neon_vst  | center+loc | height       | height_sd_m               | 0.409 |      0.741 |   2.179 |      2.834 |       733 |      205 |
| pnw_cms   | center+loc | basal_area   | live_ba_m2ha              | 0.506 |      0.774 |  27.732 |     39.445 |       938 |      640 |
| pnw_cms   | center+loc | basal_area   | snag_ba_m2ha              | 0.082 |      0.382 |  11.727 |     12.242 |       938 |      640 |
| pnw_cms   | center+loc | composition  | conifer_ba_fraction       | 0.257 |      0.592 |   0.201 |      0.233 |       912 |      611 |
| pnw_cms   | center+loc | size_density | live_tree_density_per_ha  | 0.2   |      0.545 | 235.676 |    263.443 |       938 |      640 |
| pnw_cms   | center+loc | size_density | qmd_cm                    | 0.451 |      0.689 |  16.679 |     22.52  |       871 |      586 |
| pnw_cms   | center+loc | size_density | large_tree_density_per_ha | 0.42  |      0.692 |  41.158 |     54.04  |       938 |      640 |
| pnw_cms   | center+loc | size_density | ba_gini                   | 0.248 |      0.502 |   0.144 |      0.166 |       829 |      553 |
| pnw_cms   | center+loc | height       | top_height_m              | 0.616 |      0.801 |   9.806 |     15.831 |       760 |      463 |
| pnw_cms   | center+loc | height       | max_height_m              | 0.589 |      0.774 |  13.175 |     20.541 |       760 |      463 |
| pnw_cms   | center+loc | height       | lorey_height_m            | 0.574 |      0.764 |  11.267 |     17.27  |       727 |      440 |
| pnw_cms   | center+loc | height       | height_sd_m               | 0.467 |      0.718 |   5.277 |      7.232 |       689 |      411 |
