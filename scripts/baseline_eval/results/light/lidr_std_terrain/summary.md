# lidr_std_terrain: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling            |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-------------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.332 | 0.07 - 0.55            |           1 | cookie_r15m        |       414 |      421 |               57 |               0.187 |     0.332 |      0.309 | 0.348 |    0.067 |          15 |
| nlcd_level1         |   0.47  | 0.14 - 0.75            |           1 | cookie_r15m        |       414 |      421 |               57 |               0.187 |     0.47  |      0.452 | 0.542 |    0.125 |           8 |
| nlcd_forest         |   0.894 | 0.81 - 0.93            |           1 | cookie_r15m        |       395 |      404 |               56 |               0.191 |     0.894 |      0.869 | 0.896 |    0.5   |           2 |
| pnw_cms_species     |   0.286 | 0.00 - 0.79            |           1 | cookie_r11.3-17.9m |       702 |      467 |                6 |               0.982 |     0.286 |      0.218 | 0.334 |    0.062 |          16 |
| lfrdb_ecosys        |   0.102 | 0.00 - 0.46            |           1 | cookie_r50m        |      3752 |     3558 |              717 |               0.996 |     0.102 |      0.053 | 0.069 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.09  | 0.00 - 0.46            |           1 | cookie_r50m        |      3752 |     3557 |              717 |               0.996 |     0.09  |      0.042 | 0.056 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.251 | 0.00 - 0.88            |           1 | cookie_r30m        |      3334 |     2425 |              349 |               0.624 |     0.251 |      0.154 | 0.194 |    0.018 |          55 |
| nps_vmi_group       |   0.161 | 0.00 - 0.88            |           1 | cookie_r30m        |      3334 |     2425 |              349 |               0.624 |     0.161 |      0.107 | 0.117 |    0.011 |          94 |
| vegbench_formation  |   0.185 | 0.00 - 0.41            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.185 |      0.146 | 0.219 |    0.062 |          16 |
| vegbench_division   |   0.209 | 0.00 - 0.41            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.209 |      0.148 | 0.206 |    0.048 |          21 |
| vegbench_macrogroup |   0.215 | 0.00 - 0.65            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.215 |      0.131 | 0.16  |    0.026 |          38 |
| vegbench_group      |   0.151 | 0.00 - 0.57            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.151 |      0.085 | 0.113 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling      |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.762 |     0.108 | 0.02 - 1.00                 | 0.00 - 0.87              |           1 | cookie_r100m |      1386 |     1402 |                0 |               0.17  |        0.762 |             0.037 |         346 |
| butterflies_occurrence   |   0.585 |     0.212 | 0.02 - 0.99                 | 0.01 - 0.88              |           1 | cookie_r50m  |       135 |      129 |                1 |               0.343 |        0.585 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.725 |     0.098 | 0.06 - 1.00                 | 0.00 - 0.89              |           1 | cookie_r100m |      1568 |     1721 |              120 |               0     |        0.725 |             0.035 |         148 |
| satbird_winter_occupancy |   0.808 |     0.203 | 0.21 - 1.00                 | 0.00 - 0.89              |           1 | cookie_r100m |     32887 |     5883 |             1744 |               0     |        0.808 |             0.087 |         584 |
| satbird_summer_occupancy |   0.83  |     0.184 | 0.11 - 1.00                 | 0.00 - 0.90              |           1 | cookie_r100m |     72669 |    15824 |             3928 |               0     |        0.83  |             0.074 |         612 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling            |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:-------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.185 |        0.267 |          0.139 |          nan     |            nan     |          nan     |           nan     | 0.07 - 0.56             |         nan | cookie_r22.9m      |      4511 |     4456 |              944 |               0.094 |     0.21  |           0.435 |           8 |
| ofo_trees |     nan |         nan     |        0.727 |        nan     |            0.321 |              0.386 |          nan     |            -0.018 | -0.02 - 0.73            |         nan | cookie_r11.1-30m   |       113 |       49 |                4 |               0     |     0.359 |           0.634 |           7 |
| neon_vst  |     nan |         nan     |        0.736 |        nan     |            0.386 |              0.384 |            0.195 |           nan     | 0.15 - 0.80             |         nan | cookie_r11.3m      |      1162 |      416 |                4 |               0.314 |     0.495 |           0.726 |          11 |
| pnw_cms   |     nan |         nan     |        0.804 |        nan     |            0.403 |              0.502 |          nan     |             0.075 | 0.08 - 0.83             |         nan | cookie_r11.3-17.9m |       931 |      638 |                9 |               0.978 |     0.555 |           0.753 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling            | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-------------------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m      | cover_gap    | TotalFoliarCover_pct      |  0.125 |      0.356 |  21.209 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m      | cover_gap    | AH_ShrubCover_pct         |  0.192 |      0.476 |  12.266 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m      | cover_gap    | AH_SagebrushCover_pct     |  0.246 |      0.557 |  10.578 |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m      | cover_gap    | GapCover_101_plus_pct     |  0.18  |      0.357 |  23.911 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m      | height       | Hgt_Woody_Avg_cm          |  0.558 |      0.614 |  48.403 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m      | height       | Hgt_Shrub_Avg_cm          |  0.175 |      0.45  |  23.597 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m      | height       | Hgt_Herbaceous_Avg_cm     |  0.068 |      0.278 |  11.921 |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m      | richness     | NumSpp_Total_n            |  0.139 |      0.396 |   7.249 |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r11.1-30m   | basal_area   | live_ba_m2ha              |  0.641 |      0.916 |  17.139 |     28.621 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m   | basal_area   | snag_ba_m2ha              | -0     |      0.07  |   9.351 |      9.351 |       103 |       47 |
| ofo_trees | cookie_r11.1-30m   | composition  | conifer_ba_fraction       | -0.018 |      0.497 |   0.395 |      0.391 |       102 |       40 |
| ofo_trees | cookie_r11.1-30m   | size_density | qmd_cm                    |  0.3   |      0.529 |  12.125 |     14.493 |        96 |       26 |
| ofo_trees | cookie_r11.1-30m   | size_density | large_tree_density_per_ha |  0.507 |      0.724 |  18.095 |     25.775 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m   | size_density | live_tree_density_per_ha  |  0.352 |      0.846 | 103.504 |    128.548 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m   | height       | top_height_m              |  0.727 |      0.854 |   4.878 |      9.34  |        87 |       42 |
| neon_vst  | cookie_r11.3m      | basal_area   | live_ba_m2ha              |  0.625 |      0.865 |  10.298 |     16.827 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | basal_area   | snag_ba_m2ha              |  0.146 |      0.5   |   3.801 |      4.113 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | size_density | live_tree_density_per_ha  |  0.468 |      0.809 | 244.322 |    335.069 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | size_density | qmd_cm                    |  0.412 |      0.683 |   8.283 |     10.797 |       803 |      270 |
| neon_vst  | cookie_r11.3m      | size_density | large_tree_density_per_ha |  0.406 |      0.605 |  18.882 |     24.498 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | size_density | ba_gini                   |  0.252 |      0.58  |   0.12  |      0.139 |       751 |      253 |
| neon_vst  | cookie_r11.3m      | understory   | small_stem_density_log    |  0.195 |      0.372 |   3.199 |      3.565 |      1154 |      416 |
| neon_vst  | cookie_r11.3m      | height       | top_height_m              |  0.78  |      0.899 |   3.346 |      7.136 |       873 |      232 |
| neon_vst  | cookie_r11.3m      | height       | max_height_m              |  0.785 |      0.918 |   3.796 |      8.196 |       873 |      232 |
| neon_vst  | cookie_r11.3m      | height       | lorey_height_m            |  0.795 |      0.929 |   3.236 |      7.154 |       783 |      216 |
| neon_vst  | cookie_r11.3m      | height       | height_sd_m               |  0.584 |      0.827 |   1.879 |      2.912 |       735 |      203 |
| pnw_cms   | cookie_r11.3-17.9m | basal_area   | live_ba_m2ha              |  0.722 |      0.884 |  20.837 |     39.495 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | basal_area   | snag_ba_m2ha              |  0.084 |      0.358 |  11.729 |     12.258 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | composition  | conifer_ba_fraction       |  0.075 |      0.446 |   0.225 |      0.234 |       906 |      609 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | live_tree_density_per_ha  |  0.366 |      0.699 | 209.955 |    263.599 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | qmd_cm                    |  0.696 |      0.861 |  12.422 |     22.529 |       866 |      584 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | large_tree_density_per_ha |  0.555 |      0.776 |  36.109 |     54.115 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | ba_gini                   |  0.39  |      0.665 |   0.13  |      0.166 |       824 |      552 |
| pnw_cms   | cookie_r11.3-17.9m | height       | top_height_m              |  0.821 |      0.91  |   6.704 |     15.861 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m | height       | max_height_m              |  0.815 |      0.901 |   8.861 |     20.584 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m | height       | lorey_height_m            |  0.832 |      0.908 |   7.093 |     17.303 |       727 |      438 |
| pnw_cms   | cookie_r11.3-17.9m | height       | height_sd_m               |  0.75  |      0.875 |   3.621 |      7.236 |       689 |      410 |
