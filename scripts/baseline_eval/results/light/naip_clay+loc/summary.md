# naip_clay: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling              |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:---------------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.473 | 0.24 - 0.74            |           1 | naip_s30m+loc        |       443 |      449 |                0 |               0.094 |     0.473 |      0.461 | 0.504 |    0.067 |          15 |
| nlcd_level1         |   0.627 | 0.40 - 0.75            |           1 | naip_s30m+loc        |       443 |      449 |                0 |               0.094 |     0.627 |      0.62  | 0.675 |    0.125 |           8 |
| nlcd_forest         |   0.804 | 0.72 - 0.91            |           1 | naip_s30m+loc        |       424 |      431 |                0 |               0.094 |     0.804 |      0.815 | 0.865 |    0.5   |           2 |
| pnw_cms_species     |   0.251 | 0.00 - 0.88            |           1 | naip_r11.3-17.9m+loc |       706 |      469 |                0 |               0.155 |     0.251 |      0.202 | 0.469 |    0.062 |          16 |
| lfrdb_ecosys        |   0.135 | 0.00 - 0.54            |           1 | naip_r50m+loc        |      3966 |     3711 |              350 |               0.448 |     0.135 |      0.102 | 0.24  |    0.01  |          96 |
| lfrdb_nvc_group     |   0.13  | 0.00 - 0.79            |           1 | naip_r50m+loc        |      3966 |     3710 |              350 |               0.448 |     0.13  |      0.101 | 0.22  |    0.01  |         100 |
| nps_vmi_macrogroup  |   0.257 | 0.00 - 0.91            |           1 | naip_r30m+loc        |      3441 |     2661 |                6 |               0.084 |     0.257 |      0.225 | 0.327 |    0.018 |          57 |
| nps_vmi_group       |   0.213 | 0.00 - 0.94            |           1 | naip_r30m+loc        |      3441 |     2661 |                6 |               0.084 |     0.213 |      0.186 | 0.298 |    0.01  |          96 |
| vegbench_formation  |   0.296 | 0.00 - 0.54            |           1 | naip_r50m+loc        |      6163 |     3277 |                0 |               0.186 |     0.296 |      0.286 | 0.439 |    0.062 |          16 |
| vegbench_division   |   0.3   | 0.00 - 0.57            |           1 | naip_r50m+loc        |      6163 |     3277 |                0 |               0.186 |     0.3   |      0.277 | 0.406 |    0.048 |          21 |
| vegbench_macrogroup |   0.266 | 0.00 - 0.56            |           1 | naip_r50m+loc        |      6163 |     3277 |                0 |               0.186 |     0.266 |      0.229 | 0.323 |    0.026 |          38 |
| vegbench_group      |   0.197 | 0.00 - 0.56            |           1 | naip_r50m+loc        |      6163 |     3277 |                0 |               0.186 |     0.197 |      0.164 | 0.245 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling        |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:---------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.884 |     0.257 | 0.27 - 1.00                 | 0.00 - 1.00              |           1 | naip_r150m+loc |      1377 |     1389 |               22 |               0.164 |        0.884 |             0.038 |         342 |
| butterflies_occurrence   |   0.79  |     0.451 | 0.22 - 1.00                 | 0.01 - 1.00              |           1 | naip_r50m+loc  |       136 |      129 |                0 |               0     |        0.79  |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.72  |     0.125 | 0.11 - 1.00                 | 0.00 - 1.00              |           1 | naip_r100m+loc |      1595 |     1783 |               31 |               0.396 |        0.72  |             0.035 |         150 |
| satbird_winter_occupancy |   0.93  |     0.478 | 0.17 - 1.00                 | 0.00 - 1.00              |           1 | naip_r300m+loc |     34327 |     6187 |                0 |               1     |        0.93  |             0.087 |         587 |
| satbird_summer_occupancy |   0.944 |     0.477 | 0.29 - 1.00                 | 0.00 - 1.00              |           1 | naip_r300m+loc |     75846 |    16575 |                0 |               1     |        0.944 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling              |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:---------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.522 |        0.326 |          0.278 |          nan     |            nan     |          nan     |           nan     | 0.28 - 0.55             |         nan | naip_r50m+loc        |      4648 |     4583 |              680 |               0.356 |     0.418 |           0.644 |           8 |
| ofo_trees |     nan |         nan     |        0.454 |        nan     |            0.304 |              0.254 |          nan     |             0.306 | -0.03 - 0.59            |         nan | naip_r11.1-30m+loc   |       117 |       49 |                0 |               0.705 |     0.305 |           0.507 |           7 |
| neon_vst  |     nan |         nan     |        0.461 |        nan     |            0.324 |              0.244 |            0.326 |           nan     | 0.10 - 0.56             |         nan | naip_s20m+loc        |      1080 |      369 |              133 |               0.186 |     0.345 |           0.63  |          11 |
| pnw_cms   |     nan |         nan     |        0.374 |        nan     |            0.142 |              0.187 |          nan     |             0.162 | 0.02 - 0.41             |         nan | naip_r11.3-17.9m+loc |       938 |      640 |                0 |               0.184 |     0.245 |           0.526 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling              | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:---------------------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | naip_r50m+loc        | cover_gap    | TotalFoliarCover_pct      |  0.55  |      0.734 |  15.199 |     22.651 |      4648 |     4583 |
| blm_aim   | naip_r50m+loc        | cover_gap    | AH_ShrubCover_pct         |  0.512 |      0.734 |   9.569 |     13.702 |      4648 |     4583 |
| blm_aim   | naip_r50m+loc        | cover_gap    | AH_SagebrushCover_pct     |  0.542 |      0.766 |   8.212 |     12.135 |      4648 |     4583 |
| blm_aim   | naip_r50m+loc        | cover_gap    | GapCover_101_plus_pct     |  0.485 |      0.701 |  18.938 |     26.392 |      4174 |     4142 |
| blm_aim   | naip_r50m+loc        | height       | Hgt_Woody_Avg_cm          |  0.413 |      0.552 |  55.852 |     72.87  |      4271 |     4223 |
| blm_aim   | naip_r50m+loc        | height       | Hgt_Shrub_Avg_cm          |  0.285 |      0.553 |  22.367 |     26.448 |      4102 |     4011 |
| blm_aim   | naip_r50m+loc        | height       | Hgt_Herbaceous_Avg_cm     |  0.28  |      0.542 |  10.452 |     12.318 |      4561 |     4497 |
| blm_aim   | naip_r50m+loc        | richness     | NumSpp_Total_n            |  0.278 |      0.571 |   6.659 |      7.837 |      4648 |     4583 |
| ofo_trees | naip_r11.1-30m+loc   | basal_area   | live_ba_m2ha              |  0.595 |      0.802 |  18.222 |     28.621 |       109 |       47 |
| ofo_trees | naip_r11.1-30m+loc   | basal_area   | snag_ba_m2ha              |  0.014 |      0.161 |   9.283 |      9.351 |       107 |       47 |
| ofo_trees | naip_r11.1-30m+loc   | composition  | conifer_ba_fraction       |  0.306 |      0.521 |   0.326 |      0.391 |       106 |       40 |
| ofo_trees | naip_r11.1-30m+loc   | size_density | qmd_cm                    | -0.03  |      0.134 |  14.708 |     14.493 |       100 |       26 |
| ofo_trees | naip_r11.1-30m+loc   | size_density | large_tree_density_per_ha |  0.282 |      0.468 |  21.84  |     25.775 |       109 |       47 |
| ofo_trees | naip_r11.1-30m+loc   | size_density | live_tree_density_per_ha  |  0.511 |      0.774 |  89.868 |    128.548 |       109 |       47 |
| ofo_trees | naip_r11.1-30m+loc   | height       | top_height_m              |  0.454 |      0.692 |   6.903 |      9.34  |        88 |       42 |
| neon_vst  | naip_s20m+loc        | basal_area   | live_ba_m2ha              |  0.485 |      0.783 |  11.613 |     16.186 |      1079 |      369 |
| neon_vst  | naip_s20m+loc        | basal_area   | snag_ba_m2ha              |  0.163 |      0.626 |   3.677 |      4.019 |      1079 |      369 |
| neon_vst  | naip_s20m+loc        | size_density | live_tree_density_per_ha  |  0.437 |      0.749 | 238.795 |    318.368 |      1079 |      369 |
| neon_vst  | naip_s20m+loc        | size_density | qmd_cm                    |  0.19  |      0.497 |   9.469 |     10.518 |       728 |      235 |
| neon_vst  | naip_s20m+loc        | size_density | large_tree_density_per_ha |  0.25  |      0.554 |  22.255 |     25.703 |      1079 |      369 |
| neon_vst  | naip_s20m+loc        | size_density | ba_gini                   |  0.097 |      0.351 |   0.121 |      0.127 |       683 |      223 |
| neon_vst  | naip_s20m+loc        | understory   | small_stem_density_log    |  0.326 |      0.438 |   2.877 |      3.504 |      1073 |      369 |
| neon_vst  | naip_s20m+loc        | height       | top_height_m              |  0.414 |      0.686 |   5.396 |      7.052 |       793 |      217 |
| neon_vst  | naip_s20m+loc        | height       | max_height_m              |  0.558 |      0.78  |   5.36  |      8.06  |       793 |      217 |
| neon_vst  | naip_s20m+loc        | height       | lorey_height_m            |  0.413 |      0.699 |   5.383 |      7.028 |       711 |      203 |
| neon_vst  | naip_s20m+loc        | height       | height_sd_m               |  0.457 |      0.772 |   2.124 |      2.882 |       668 |      190 |
| pnw_cms   | naip_r11.3-17.9m+loc | basal_area   | live_ba_m2ha              |  0.259 |      0.577 |  33.954 |     39.445 |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m+loc | basal_area   | snag_ba_m2ha              |  0.025 |      0.256 |  12.086 |     12.242 |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m+loc | composition  | conifer_ba_fraction       |  0.162 |      0.571 |   0.214 |      0.233 |       912 |      611 |
| pnw_cms   | naip_r11.3-17.9m+loc | size_density | live_tree_density_per_ha  |  0.018 |      0.307 | 261.092 |    263.443 |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m+loc | size_density | qmd_cm                    |  0.307 |      0.567 |  18.746 |     22.52  |       871 |      586 |
| pnw_cms   | naip_r11.3-17.9m+loc | size_density | large_tree_density_per_ha |  0.217 |      0.53  |  47.822 |     54.04  |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m+loc | size_density | ba_gini                   |  0.206 |      0.45  |   0.148 |      0.166 |       829 |      553 |
| pnw_cms   | naip_r11.3-17.9m+loc | height       | top_height_m              |  0.374 |      0.633 |  12.524 |     15.831 |       760 |      463 |
| pnw_cms   | naip_r11.3-17.9m+loc | height       | max_height_m              |  0.406 |      0.643 |  15.831 |     20.541 |       760 |      463 |
| pnw_cms   | naip_r11.3-17.9m+loc | height       | lorey_height_m            |  0.385 |      0.632 |  13.549 |     17.27  |       727 |      440 |
| pnw_cms   | naip_r11.3-17.9m+loc | height       | height_sd_m               |  0.332 |      0.615 |   5.911 |      7.232 |       689 |      411 |
