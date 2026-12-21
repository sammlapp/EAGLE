# naip_clay: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.469 | 0.07 - 0.77            |           1 | naip_r15m        |       443 |      449 |                0 |               0.094 |     0.469 |      0.455 | 0.5   |    0.067 |          15 |
| nlcd_level1         |   0.615 | 0.50 - 0.75            |           1 | naip_r15m        |       443 |      449 |                0 |               0.094 |     0.615 |      0.611 | 0.646 |    0.125 |           8 |
| nlcd_forest         |   0.788 | 0.69 - 0.90            |           1 | naip_r15m        |       424 |      431 |                0 |               0.094 |     0.788 |      0.797 | 0.852 |    0.5   |           2 |
| pnw_cms_species     |   0.287 | 0.00 - 0.88            |           1 | naip_r11.3-17.9m |       706 |      469 |                0 |               0.155 |     0.287 |      0.239 | 0.542 |    0.062 |          16 |
| lfrdb_ecosys        |   0.124 | 0.00 - 0.75            |           1 | naip_r50m        |      3966 |     3711 |              350 |               0.448 |     0.124 |      0.105 | 0.221 |    0.01  |          96 |
| lfrdb_nvc_group     |   0.122 | 0.00 - 0.76            |           1 | naip_r50m        |      3966 |     3710 |              350 |               0.448 |     0.122 |      0.097 | 0.194 |    0.01  |         100 |
| nps_vmi_macrogroup  |   0.253 | 0.00 - 0.87            |           1 | naip_r30m        |      3441 |     2661 |                6 |               0.084 |     0.253 |      0.222 | 0.331 |    0.018 |          57 |
| nps_vmi_group       |   0.23  | 0.00 - 0.90            |           1 | naip_r30m        |      3441 |     2661 |                6 |               0.084 |     0.23  |      0.184 | 0.27  |    0.01  |          96 |
| vegbench_formation  |   0.3   | 0.00 - 0.52            |           1 | naip_r50m        |      6163 |     3277 |                0 |               0.186 |     0.3   |      0.275 | 0.435 |    0.062 |          16 |
| vegbench_division   |   0.293 | 0.00 - 0.54            |           1 | naip_r50m        |      6163 |     3277 |                0 |               0.186 |     0.293 |      0.257 | 0.393 |    0.048 |          21 |
| vegbench_macrogroup |   0.249 | 0.00 - 0.52            |           1 | naip_r50m        |      6163 |     3277 |                0 |               0.186 |     0.249 |      0.199 | 0.288 |    0.026 |          38 |
| vegbench_group      |   0.193 | 0.00 - 0.55            |           1 | naip_r50m        |      6163 |     3277 |                0 |               0.186 |     0.193 |      0.15  | 0.216 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling    |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.838 |     0.201 | 0.11 - 1.00                 | 0.00 - 1.00              |           1 | naip_r150m |      1377 |     1389 |               22 |               0.164 |        0.838 |             0.038 |         342 |
| butterflies_occurrence   |   0.725 |     0.341 | 0.18 - 1.00                 | 0.01 - 1.00              |           1 | naip_r50m  |       136 |      129 |                0 |               0     |        0.725 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.694 |     0.096 | 0.08 - 1.00                 | 0.00 - 0.88              |           1 | naip_r100m |      1595 |     1783 |               31 |               0.396 |        0.694 |             0.035 |         150 |
| satbird_winter_occupancy |   0.912 |     0.407 | 0.42 - 1.00                 | 0.00 - 0.96              |           1 | naip_r300m |     34327 |     6187 |                0 |               1     |        0.912 |             0.087 |         587 |
| satbird_summer_occupancy |   0.928 |     0.406 | 0.04 - 1.00                 | 0.00 - 1.00              |           1 | naip_r300m |     75846 |    16575 |                0 |               1     |        0.928 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.498 |        0.303 |           0.22 |          nan     |            nan     |          nan     |           nan     | 0.22 - 0.53             |         nan | naip_r50m        |      4648 |     4583 |              680 |               0.356 |     0.39  |           0.619 |           8 |
| ofo_trees |     nan |         nan     |        0.456 |         nan    |            0.273 |              0.304 |          nan     |             0.237 | 0.00 - 0.54             |         nan | naip_r11.1-30m   |       117 |       49 |                0 |               0.705 |     0.307 |           0.526 |           7 |
| neon_vst  |     nan |         nan     |        0.467 |         nan    |            0.327 |              0.247 |            0.269 |           nan     | 0.14 - 0.55             |         nan | naip_r11.3m      |      1080 |      369 |              133 |               0.186 |     0.343 |           0.622 |          11 |
| pnw_cms   |     nan |         nan     |        0.391 |         nan    |            0.153 |              0.219 |          nan     |             0.137 | 0.02 - 0.42             |         nan | naip_r11.3-17.9m |       938 |      640 |                0 |               0.184 |     0.262 |           0.543 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling          | group        | target                    |    r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-----------------|:-------------|:--------------------------|------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | naip_r50m        | cover_gap    | TotalFoliarCover_pct      | 0.506 |      0.705 |  15.921 |     22.651 |      4648 |     4583 |
| blm_aim   | naip_r50m        | cover_gap    | AH_ShrubCover_pct         | 0.501 |      0.726 |   9.681 |     13.702 |      4648 |     4583 |
| blm_aim   | naip_r50m        | cover_gap    | AH_SagebrushCover_pct     | 0.528 |      0.751 |   8.334 |     12.135 |      4648 |     4583 |
| blm_aim   | naip_r50m        | cover_gap    | GapCover_101_plus_pct     | 0.457 |      0.677 |  19.448 |     26.392 |      4174 |     4142 |
| blm_aim   | naip_r50m        | height       | Hgt_Woody_Avg_cm          | 0.401 |      0.535 |  56.384 |     72.87  |      4271 |     4223 |
| blm_aim   | naip_r50m        | height       | Hgt_Shrub_Avg_cm          | 0.264 |      0.527 |  22.683 |     26.448 |      4102 |     4011 |
| blm_aim   | naip_r50m        | height       | Hgt_Herbaceous_Avg_cm     | 0.245 |      0.519 |  10.704 |     12.318 |      4561 |     4497 |
| blm_aim   | naip_r50m        | richness     | NumSpp_Total_n            | 0.22  |      0.517 |   6.923 |      7.837 |      4648 |     4583 |
| ofo_trees | naip_r11.1-30m   | basal_area   | live_ba_m2ha              | 0.544 |      0.788 |  19.334 |     28.621 |       109 |       47 |
| ofo_trees | naip_r11.1-30m   | basal_area   | snag_ba_m2ha              | 0.002 |      0.198 |   9.341 |      9.351 |       107 |       47 |
| ofo_trees | naip_r11.1-30m   | composition  | conifer_ba_fraction       | 0.237 |      0.474 |   0.342 |      0.391 |       106 |       40 |
| ofo_trees | naip_r11.1-30m   | size_density | qmd_cm                    | 0.108 |      0.27  |  13.685 |     14.493 |       100 |       26 |
| ofo_trees | naip_r11.1-30m   | size_density | large_tree_density_per_ha | 0.341 |      0.525 |  20.93  |     25.775 |       109 |       47 |
| ofo_trees | naip_r11.1-30m   | size_density | live_tree_density_per_ha  | 0.464 |      0.766 |  94.14  |    128.548 |       109 |       47 |
| ofo_trees | naip_r11.1-30m   | height       | top_height_m              | 0.456 |      0.659 |   6.888 |      9.34  |        88 |       42 |
| neon_vst  | naip_r11.3m      | basal_area   | live_ba_m2ha              | 0.497 |      0.771 |  11.485 |     16.186 |      1079 |      369 |
| neon_vst  | naip_r11.3m      | basal_area   | snag_ba_m2ha              | 0.157 |      0.598 |   3.691 |      4.019 |      1079 |      369 |
| neon_vst  | naip_r11.3m      | size_density | live_tree_density_per_ha  | 0.47  |      0.709 | 231.725 |    318.368 |      1079 |      369 |
| neon_vst  | naip_r11.3m      | size_density | qmd_cm                    | 0.187 |      0.489 |   9.484 |     10.518 |       728 |      235 |
| neon_vst  | naip_r11.3m      | size_density | large_tree_density_per_ha | 0.192 |      0.529 |  23.106 |     25.703 |      1079 |      369 |
| neon_vst  | naip_r11.3m      | size_density | ba_gini                   | 0.138 |      0.38  |   0.118 |      0.127 |       683 |      223 |
| neon_vst  | naip_r11.3m      | understory   | small_stem_density_log    | 0.269 |      0.421 |   2.996 |      3.504 |      1073 |      369 |
| neon_vst  | naip_r11.3m      | height       | top_height_m              | 0.442 |      0.712 |   5.268 |      7.052 |       793 |      217 |
| neon_vst  | naip_r11.3m      | height       | max_height_m              | 0.547 |      0.777 |   5.422 |      8.06  |       793 |      217 |
| neon_vst  | naip_r11.3m      | height       | lorey_height_m            | 0.463 |      0.741 |   5.15  |      7.028 |       711 |      203 |
| neon_vst  | naip_r11.3m      | height       | height_sd_m               | 0.417 |      0.721 |   2.201 |      2.882 |       668 |      190 |
| pnw_cms   | naip_r11.3-17.9m | basal_area   | live_ba_m2ha              | 0.285 |      0.577 |  33.346 |     39.445 |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m | basal_area   | snag_ba_m2ha              | 0.02  |      0.29  |  12.117 |     12.242 |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m | composition  | conifer_ba_fraction       | 0.137 |      0.535 |   0.217 |      0.233 |       912 |      611 |
| pnw_cms   | naip_r11.3-17.9m | size_density | live_tree_density_per_ha  | 0.082 |      0.366 | 252.384 |    263.443 |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m | size_density | qmd_cm                    | 0.36  |      0.614 |  18.016 |     22.52  |       871 |      586 |
| pnw_cms   | naip_r11.3-17.9m | size_density | large_tree_density_per_ha | 0.242 |      0.552 |  47.049 |     54.04  |       938 |      640 |
| pnw_cms   | naip_r11.3-17.9m | size_density | ba_gini                   | 0.192 |      0.439 |   0.149 |      0.166 |       829 |      553 |
| pnw_cms   | naip_r11.3-17.9m | height       | top_height_m              | 0.39  |      0.649 |  12.363 |     15.831 |       760 |      463 |
| pnw_cms   | naip_r11.3-17.9m | height       | max_height_m              | 0.418 |      0.657 |  15.676 |     20.541 |       760 |      463 |
| pnw_cms   | naip_r11.3-17.9m | height       | lorey_height_m            | 0.391 |      0.646 |  13.474 |     17.27  |       727 |      440 |
| pnw_cms   | naip_r11.3-17.9m | height       | height_sd_m               | 0.364 |      0.643 |   5.769 |      7.232 |       689 |      411 |
