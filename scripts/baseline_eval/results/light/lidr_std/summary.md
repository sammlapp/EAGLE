# lidr_std: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling            |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-------------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.28  | 0.04 - 0.50            |           1 | cookie_r15m        |       414 |      421 |               57 |               0.187 |     0.28  |      0.259 | 0.298 |    0.067 |          15 |
| nlcd_level1         |   0.413 | 0.13 - 0.79            |           1 | cookie_r15m        |       414 |      421 |               57 |               0.187 |     0.413 |      0.391 | 0.492 |    0.125 |           8 |
| nlcd_forest         |   0.909 | 0.83 - 0.93            |           1 | cookie_r15m        |       395 |      404 |               56 |               0.191 |     0.909 |      0.879 | 0.903 |    0.5   |           2 |
| pnw_cms_species     |   0.25  | 0.00 - 0.64            |           1 | cookie_r11.3-17.9m |       702 |      467 |                6 |               0.982 |     0.25  |      0.191 | 0.321 |    0.062 |          16 |
| lfrdb_ecosys        |   0.062 | 0.00 - 0.46            |           1 | cookie_r50m        |      3752 |     3558 |              717 |               0.996 |     0.062 |      0.03  | 0.047 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.063 | 0.00 - 0.42            |           1 | cookie_r50m        |      3752 |     3557 |              717 |               0.996 |     0.063 |      0.027 | 0.034 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.136 | 0.00 - 0.40            |           1 | cookie_r30m        |      3334 |     2425 |              349 |               0.624 |     0.136 |      0.075 | 0.083 |    0.018 |          55 |
| nps_vmi_group       |   0.117 | 0.00 - 0.56            |           1 | cookie_r30m        |      3334 |     2425 |              349 |               0.624 |     0.117 |      0.067 | 0.071 |    0.011 |          94 |
| vegbench_formation  |   0.146 | 0.00 - 0.30            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.146 |      0.093 | 0.171 |    0.062 |          16 |
| vegbench_division   |   0.143 | 0.00 - 0.31            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.143 |      0.086 | 0.153 |    0.048 |          21 |
| vegbench_macrogroup |   0.122 | 0.00 - 0.66            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.122 |      0.07  | 0.119 |    0.026 |          38 |
| vegbench_group      |   0.084 | 0.00 - 0.52            |           1 | cookie_r50m        |      5843 |     3106 |              491 |               0.472 |     0.084 |      0.04  | 0.066 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling      |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.718 |     0.089 | 0.00 - 1.00                 | 0.00 - 0.75              |           1 | cookie_r100m |      1386 |     1402 |                0 |               0.17  |        0.718 |             0.037 |         346 |
| butterflies_occurrence   |   0.531 |     0.179 | 0.03 - 0.97                 | 0.01 - 0.85              |           1 | cookie_r50m  |       135 |      129 |                1 |               0.343 |        0.531 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.696 |     0.078 | 0.08 - 1.00                 | 0.00 - 0.90              |           1 | cookie_r100m |      1568 |     1721 |              120 |               0     |        0.696 |             0.035 |         148 |
| satbird_winter_occupancy |   0.724 |     0.145 | 0.07 - 1.00                 | 0.00 - 0.87              |           1 | cookie_r100m |     32887 |     5883 |             1744 |               0     |        0.724 |             0.087 |         584 |
| satbird_summer_occupancy |   0.745 |     0.132 | 0.02 - 1.00                 | 0.00 - 0.86              |           1 | cookie_r100m |     72669 |    15824 |             3928 |               0     |        0.745 |             0.074 |         612 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling            |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:-------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.042 |        0.233 |          0.047 |          nan     |            nan     |          nan     |           nan     | 0.02 - 0.55             |         nan | cookie_r22.9m      |      4511 |     4456 |              944 |               0.094 |     0.114 |           0.283 |           8 |
| ofo_trees |     nan |         nan     |        0.724 |        nan     |            0.309 |              0.379 |          nan     |            -0.059 | -0.06 - 0.72            |         nan | cookie_r11.1-30m   |       113 |       49 |                4 |               0     |     0.346 |           0.606 |           7 |
| neon_vst  |     nan |         nan     |        0.739 |        nan     |            0.379 |              0.39  |            0.193 |           nan     | 0.14 - 0.79             |         nan | cookie_r11.3m      |      1162 |      416 |                4 |               0.314 |     0.497 |           0.745 |          11 |
| pnw_cms   |     nan |         nan     |        0.805 |        nan     |            0.402 |              0.497 |          nan     |             0.045 | 0.04 - 0.83             |         nan | cookie_r11.3-17.9m |       931 |      638 |                9 |               0.978 |     0.55  |           0.748 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling            | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-------------------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m      | cover_gap    | TotalFoliarCover_pct      |  0.038 |      0.196 |  22.228 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m      | cover_gap    | AH_ShrubCover_pct         |  0.046 |      0.254 |  13.325 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m      | cover_gap    | AH_SagebrushCover_pct     |  0.053 |      0.221 |  11.856 |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m      | cover_gap    | GapCover_101_plus_pct     |  0.029 |      0.189 |  26.017 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m      | height       | Hgt_Woody_Avg_cm          |  0.553 |      0.639 |  48.672 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m      | height       | Hgt_Shrub_Avg_cm          |  0.129 |      0.443 |  24.243 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m      | height       | Hgt_Herbaceous_Avg_cm     |  0.017 |      0.121 |  12.241 |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m      | richness     | NumSpp_Total_n            |  0.047 |      0.204 |   7.63  |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r11.1-30m   | basal_area   | live_ba_m2ha              |  0.62  |      0.911 |  17.635 |     28.621 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m   | basal_area   | snag_ba_m2ha              | -0.003 |      0.112 |   9.364 |      9.351 |       103 |       47 |
| ofo_trees | cookie_r11.1-30m   | composition  | conifer_ba_fraction       | -0.059 |      0.329 |   0.403 |      0.391 |       102 |       40 |
| ofo_trees | cookie_r11.1-30m   | size_density | qmd_cm                    |  0.302 |      0.472 |  12.11  |     14.493 |        96 |       26 |
| ofo_trees | cookie_r11.1-30m   | size_density | large_tree_density_per_ha |  0.508 |      0.717 |  18.086 |     25.775 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m   | size_density | live_tree_density_per_ha  |  0.327 |      0.829 | 105.482 |    128.548 |       105 |       47 |
| ofo_trees | cookie_r11.1-30m   | height       | top_height_m              |  0.724 |      0.87  |   4.908 |      9.34  |        87 |       42 |
| neon_vst  | cookie_r11.3m      | basal_area   | live_ba_m2ha              |  0.621 |      0.873 |  10.359 |     16.827 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | basal_area   | snag_ba_m2ha              |  0.137 |      0.59  |   3.821 |      4.113 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | size_density | live_tree_density_per_ha  |  0.474 |      0.824 | 243.033 |    335.069 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | size_density | qmd_cm                    |  0.42  |      0.731 |   8.224 |     10.797 |       803 |      270 |
| neon_vst  | cookie_r11.3m      | size_density | large_tree_density_per_ha |  0.403 |      0.617 |  18.933 |     24.498 |      1161 |      416 |
| neon_vst  | cookie_r11.3m      | size_density | ba_gini                   |  0.265 |      0.587 |   0.119 |      0.139 |       751 |      253 |
| neon_vst  | cookie_r11.3m      | understory   | small_stem_density_log    |  0.193 |      0.382 |   3.203 |      3.565 |      1154 |      416 |
| neon_vst  | cookie_r11.3m      | height       | top_height_m              |  0.78  |      0.903 |   3.35  |      7.136 |       873 |      232 |
| neon_vst  | cookie_r11.3m      | height       | max_height_m              |  0.788 |      0.92  |   3.777 |      8.196 |       873 |      232 |
| neon_vst  | cookie_r11.3m      | height       | lorey_height_m            |  0.794 |      0.932 |   3.246 |      7.154 |       783 |      216 |
| neon_vst  | cookie_r11.3m      | height       | height_sd_m               |  0.596 |      0.834 |   1.85  |      2.912 |       735 |      203 |
| pnw_cms   | cookie_r11.3-17.9m | basal_area   | live_ba_m2ha              |  0.713 |      0.878 |  21.16  |     39.495 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | basal_area   | snag_ba_m2ha              |  0.091 |      0.364 |  11.688 |     12.258 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | composition  | conifer_ba_fraction       |  0.045 |      0.408 |   0.228 |      0.234 |       906 |      609 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | live_tree_density_per_ha  |  0.364 |      0.702 | 210.159 |    263.599 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | qmd_cm                    |  0.695 |      0.859 |  12.448 |     22.529 |       866 |      584 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | large_tree_density_per_ha |  0.544 |      0.766 |  36.529 |     54.115 |       931 |      638 |
| pnw_cms   | cookie_r11.3-17.9m | size_density | ba_gini                   |  0.383 |      0.661 |   0.13  |      0.166 |       824 |      552 |
| pnw_cms   | cookie_r11.3-17.9m | height       | top_height_m              |  0.82  |      0.909 |   6.724 |     15.861 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m | height       | max_height_m              |  0.815 |      0.901 |   8.847 |     20.584 |       760 |      461 |
| pnw_cms   | cookie_r11.3-17.9m | height       | lorey_height_m            |  0.832 |      0.908 |   7.087 |     17.303 |       727 |      438 |
| pnw_cms   | cookie_r11.3-17.9m | height       | height_sd_m               |  0.751 |      0.875 |   3.61  |      7.236 |       689 |      410 |
