# naip_clay: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling       |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:--------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.473 | 0.23 - 0.74            |           1 | naip_r15m+loc |       443 |      449 |                0 |               0.094 |     0.473 |      0.461 | 0.502 |    0.067 |          15 |
| lfrdb_ecosys        |   0.135 | 0.00 - 0.54            |           1 | naip_r50m+loc |      3966 |     3711 |              350 |               0.448 |     0.135 |      0.102 | 0.24  |    0.01  |          96 |
| lfrdb_nvc_group     |   0.13  | 0.00 - 0.79            |           1 | naip_r50m+loc |      3966 |     3710 |              350 |               0.448 |     0.13  |      0.101 | 0.22  |    0.01  |         100 |
| nps_vmi_macrogroup  |   0.257 | 0.00 - 0.91            |           1 | naip_r30m+loc |      3441 |     2661 |                6 |               0.084 |     0.257 |      0.225 | 0.327 |    0.018 |          57 |
| nps_vmi_group       |   0.213 | 0.00 - 0.94            |           1 | naip_r30m+loc |      3441 |     2661 |                6 |               0.084 |     0.213 |      0.186 | 0.298 |    0.01  |          96 |
| vegbench_formation  |   0.296 | 0.00 - 0.54            |           1 | naip_r50m+loc |      6163 |     3277 |                0 |               0.186 |     0.296 |      0.286 | 0.439 |    0.062 |          16 |
| vegbench_division   |   0.3   | 0.00 - 0.57            |           1 | naip_r50m+loc |      6163 |     3277 |                0 |               0.186 |     0.3   |      0.277 | 0.406 |    0.048 |          21 |
| vegbench_macrogroup |   0.266 | 0.00 - 0.56            |           1 | naip_r50m+loc |      6163 |     3277 |                0 |               0.186 |     0.266 |      0.229 | 0.323 |    0.026 |          38 |
| vegbench_group      |   0.197 | 0.00 - 0.56            |           1 | naip_r50m+loc |      6163 |     3277 |                0 |               0.186 |     0.197 |      0.164 | 0.245 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling        |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:---------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| butterflies_occurrence   |   0.79  |     0.451 | 0.22 - 1.00                 | 0.01 - 1.00              |           1 | naip_r50m+loc  |       136 |      129 |                0 |               0     |        0.79  |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.72  |     0.125 | 0.11 - 1.00                 | 0.00 - 1.00              |           1 | naip_r100m+loc |      1595 |     1783 |               31 |               0.396 |        0.72  |             0.035 |         150 |
| satbird_winter_occupancy |   0.93  |     0.478 | 0.17 - 1.00                 | 0.00 - 1.00              |           1 | naip_r300m+loc |     34327 |     6187 |                0 |               1     |        0.93  |             0.087 |         587 |
| bbs_occurrence           |   0.884 |     0.257 | 0.27 - 1.00                 | 0.00 - 1.00              |           1 | naip_r150m+loc |      1377 |     1389 |               22 |               0.164 |        0.884 |             0.038 |         342 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory | r2 range (per target)   |   min_count | pooling       |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|:------------------------|------------:|:--------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.522 |        0.326 |          0.278 |          nan     |            nan     |          nan     | 0.28 - 0.55             |         nan | naip_r50m+loc |      4648 |     4583 |              680 |               0.356 |     0.418 |           0.644 |           8 |
| ofo_trees |     nan |         nan     |        0.084 |        nan     |            0.068 |              0.009 |          nan     | -0.07 - 0.27            |         nan | naip_r30m+loc |        86 |       23 |                0 |               0.761 |     0.048 |           0.296 |           8 |
| neon_vst  |     nan |         nan     |        0.411 |        nan     |            0.197 |              0.252 |            0.018 | -0.26 - 0.49            |         nan | naip_r11m+loc |      1080 |      367 |              133 |               0.183 |     0.252 |           0.538 |          13 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling       | group        | target                    |     r2 |   spearman |     rmse |   test_std |   n_train |   n_test |
|:----------|:--------------|:-------------|:--------------------------|-------:|-----------:|---------:|-----------:|----------:|---------:|
| blm_aim   | naip_r50m+loc | cover_gap    | TotalFoliarCover_pct      |  0.55  |      0.734 |   15.199 |     22.651 |      4648 |     4583 |
| blm_aim   | naip_r50m+loc | cover_gap    | AH_ShrubCover_pct         |  0.512 |      0.734 |    9.569 |     13.702 |      4648 |     4583 |
| blm_aim   | naip_r50m+loc | cover_gap    | AH_SagebrushCover_pct     |  0.542 |      0.766 |    8.212 |     12.135 |      4648 |     4583 |
| blm_aim   | naip_r50m+loc | cover_gap    | GapCover_101_plus_pct     |  0.485 |      0.701 |   18.938 |     26.392 |      4174 |     4142 |
| blm_aim   | naip_r50m+loc | height       | Hgt_Woody_Avg_cm          |  0.413 |      0.552 |   55.852 |     72.87  |      4271 |     4223 |
| blm_aim   | naip_r50m+loc | height       | Hgt_Shrub_Avg_cm          |  0.285 |      0.553 |   22.367 |     26.448 |      4102 |     4011 |
| blm_aim   | naip_r50m+loc | height       | Hgt_Herbaceous_Avg_cm     |  0.28  |      0.542 |   10.452 |     12.318 |      4561 |     4497 |
| blm_aim   | naip_r50m+loc | richness     | NumSpp_Total_n            |  0.278 |      0.571 |    6.659 |      7.837 |      4648 |     4583 |
| ofo_trees | naip_r30m+loc | basal_area   | live_ba_m2ha              | -0.072 |      0.098 |   19.533 |     18.864 |        79 |       22 |
| ofo_trees | naip_r30m+loc | basal_area   | snag_ba_m2ha              | -0.06  |      0.177 |    6.986 |      6.785 |        77 |       22 |
| ofo_trees | naip_r30m+loc | basal_area   | conifer_ba_m2ha           |  0.137 |      0.414 |   20.924 |     22.528 |        79 |       22 |
| ofo_trees | naip_r30m+loc | basal_area   | hardwood_ba_m2ha          |  0.268 |      0.779 |    9.599 |     11.22  |        79 |       22 |
| ofo_trees | naip_r30m+loc | size_density | qmd_cm                    |  0.117 |      0.208 |   12.556 |     13.359 |        78 |       22 |
| ofo_trees | naip_r30m+loc | size_density | large_tree_density_per_ha | -0.028 |      0.201 |   23.005 |     22.69  |        79 |       22 |
| ofo_trees | naip_r30m+loc | size_density | live_tree_density_per_ha  | -0.062 |      0.056 |  112.686 |    109.35  |        79 |       22 |
| ofo_trees | naip_r30m+loc | height       | top_height_m              |  0.084 |      0.432 |    5.771 |      6.031 |        73 |       22 |
| neon_vst  | naip_r11m+loc | basal_area   | live_ba_m2ha              |  0.44  |      0.771 |   12.063 |     16.122 |      1079 |      367 |
| neon_vst  | naip_r11m+loc | basal_area   | snag_ba_m2ha              |  0.184 |      0.642 |    3.677 |      4.071 |      1079 |      367 |
| neon_vst  | naip_r11m+loc | basal_area   | dead_ba_fraction          | -0.033 |      0.036 |    0.137 |      0.135 |       817 |      246 |
| neon_vst  | naip_r11m+loc | size_density | live_tree_density_per_ha  |  0.46  |      0.754 |  234.708 |    319.377 |      1079 |      367 |
| neon_vst  | naip_r11m+loc | size_density | qmd_cm                    |  0.16  |      0.402 |    9.611 |     10.489 |       728 |      232 |
| neon_vst  | naip_r11m+loc | size_density | large_tree_density_per_ha |  0.217 |      0.562 |   22.389 |     25.296 |      1079 |      367 |
| neon_vst  | naip_r11m+loc | size_density | ba_gini                   |  0.171 |      0.382 |    0.116 |      0.127 |       681 |      220 |
| neon_vst  | naip_r11m+loc | understory   | small_stem_density_per_ha | -0.259 |      0.266 | 2643.03  |   2355.45  |      1073 |      367 |
| neon_vst  | naip_r11m+loc | understory   | small_stem_density_log    |  0.295 |      0.415 |    2.951 |      3.514 |      1073 |      367 |
| neon_vst  | naip_r11m+loc | height       | top_height_m              |  0.363 |      0.643 |    5.556 |      6.959 |       797 |      217 |
| neon_vst  | naip_r11m+loc | height       | max_height_m              |  0.489 |      0.728 |    5.735 |      8.024 |       797 |      217 |
| neon_vst  | naip_r11m+loc | height       | lorey_height_m            |  0.35  |      0.631 |    5.612 |      6.962 |       711 |      202 |
| neon_vst  | naip_r11m+loc | height       | height_sd_m               |  0.441 |      0.757 |    2.113 |      2.826 |       666 |      189 |
