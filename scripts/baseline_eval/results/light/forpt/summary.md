# forpt: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling     |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.233 | 0.00 - 0.54            |           1 | cookie_r15m |       414 |      421 |               57 |               0.187 |     0.233 |      0.244 | 0.283 |    0.067 |          15 |
| lfrdb_ecosys        |   0.106 | 0.00 - 0.67            |           1 | cookie_r50m |      3752 |     3558 |              717 |               0.996 |     0.106 |      0.078 | 0.127 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.105 | 0.00 - 0.67            |           1 | cookie_r50m |      3752 |     3557 |              717 |               0.996 |     0.105 |      0.08  | 0.126 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.209 | 0.00 - 0.60            |           1 | cookie_r30m |      3334 |     2425 |              349 |               0.624 |     0.209 |      0.161 | 0.265 |    0.018 |          55 |
| nps_vmi_group       |   0.164 | 0.00 - 0.60            |           1 | cookie_r30m |      3334 |     2425 |              349 |               0.624 |     0.164 |      0.119 | 0.192 |    0.011 |          94 |
| vegbench_formation  |   0.239 | 0.00 - 0.58            |           1 | cookie_r50m |      5843 |     3106 |              491 |               0.472 |     0.239 |      0.218 | 0.374 |    0.062 |          16 |
| vegbench_division   |   0.257 | 0.00 - 0.58            |           1 | cookie_r50m |      5843 |     3106 |              491 |               0.472 |     0.257 |      0.212 | 0.326 |    0.048 |          21 |
| vegbench_macrogroup |   0.191 | 0.00 - 0.53            |           1 | cookie_r50m |      5843 |     3106 |              491 |               0.472 |     0.191 |      0.152 | 0.239 |    0.026 |          38 |
| vegbench_group      |   0.15  | 0.00 - 0.65            |           1 | cookie_r50m |      5843 |     3106 |              491 |               0.472 |     0.15  |      0.122 | 0.195 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling      |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| butterflies_occurrence   |   0.529 |     0.19  | 0.00 - 1.00                 | 0.01 - 1.00              |           1 | cookie_r50m  |       135 |      129 |                1 |               0.343 |        0.529 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.655 |     0.086 | 0.00 - 1.00                 | 0.00 - 0.91              |           1 | cookie_r100m |      1568 |     1721 |              120 |               0     |        0.655 |             0.035 |         148 |
| satbird_winter_occupancy |   0.791 |     0.207 | 0.20 - 1.00                 | 0.00 - 0.88              |           1 | cookie_r100m |     32887 |     5883 |             1744 |               0     |        0.791 |             0.087 |         584 |
| bbs_occurrence           |   0.698 |     0.096 | 0.01 - 1.00                 | 0.00 - 0.78              |           1 | cookie_r100m |      1386 |     1402 |                0 |               0.17  |        0.698 |             0.037 |         346 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory | r2 range (per target)   |   min_count | pooling       |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|:------------------------|------------:|:--------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.118 |        0.249 |           0.17 |          nan     |            nan     |          nan     | 0.02 - 0.55             |         nan | cookie_r22.9m |      4511 |     4456 |              944 |               0.094 |     0.173 |           0.391 |           8 |
| ofo_trees |     nan |         nan     |        0.816 |         nan    |            0.532 |              0.583 |          nan     | 0.17 - 0.82             |         nan | cookie_r30m   |        82 |       23 |                4 |               0     |     0.587 |           0.8   |           8 |
| neon_vst  |     nan |         nan     |        0.643 |         nan    |            0.235 |              0.365 |            0.142 | -0.00 - 0.72            |         nan | cookie_r11.3m |      1081 |      397 |              102 |               0.328 |     0.386 |           0.623 |          13 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling       | group        | target                    |     r2 |   spearman |     rmse |   test_std |   n_train |   n_test |
|:----------|:--------------|:-------------|:--------------------------|-------:|-----------:|---------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m | cover_gap    | TotalFoliarCover_pct      |  0.086 |      0.302 |   21.666 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m | cover_gap    | AH_ShrubCover_pct         |  0.169 |      0.444 |   12.441 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m | cover_gap    | AH_SagebrushCover_pct     |  0.152 |      0.43  |   11.218 |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m | cover_gap    | GapCover_101_plus_pct     |  0.063 |      0.285 |   25.551 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m | height       | Hgt_Woody_Avg_cm          |  0.547 |      0.548 |   48.987 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m | height       | Hgt_Shrub_Avg_cm          |  0.182 |      0.441 |   23.497 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m | height       | Hgt_Herbaceous_Avg_cm     |  0.019 |      0.231 |   12.23  |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m | richness     | NumSpp_Total_n            |  0.17  |      0.446 |    7.12  |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r30m   | basal_area   | live_ba_m2ha              |  0.596 |      0.816 |   11.986 |     18.864 |        75 |       22 |
| ofo_trees | cookie_r30m   | basal_area   | snag_ba_m2ha              |  0.174 |      0.635 |    6.167 |      6.785 |        73 |       22 |
| ofo_trees | cookie_r30m   | basal_area   | conifer_ba_m2ha           |  0.635 |      0.881 |   13.606 |     22.528 |        75 |       22 |
| ofo_trees | cookie_r30m   | basal_area   | hardwood_ba_m2ha          |  0.722 |      0.8   |    5.918 |     11.22  |        75 |       22 |
| ofo_trees | cookie_r30m   | size_density | qmd_cm                    |  0.65  |      0.811 |    7.909 |     13.359 |        74 |       22 |
| ofo_trees | cookie_r30m   | size_density | large_tree_density_per_ha |  0.522 |      0.635 |   15.691 |     22.69  |        75 |       22 |
| ofo_trees | cookie_r30m   | size_density | live_tree_density_per_ha  |  0.579 |      0.872 |   70.991 |    109.35  |        75 |       22 |
| ofo_trees | cookie_r30m   | height       | top_height_m              |  0.816 |      0.946 |    2.586 |      6.031 |        72 |       22 |
| neon_vst  | cookie_r11.3m | basal_area   | live_ba_m2ha              |  0.601 |      0.857 |   10.663 |     16.88  |      1080 |      397 |
| neon_vst  | cookie_r11.3m | basal_area   | snag_ba_m2ha              |  0.065 |      0.455 |    3.999 |      4.135 |      1080 |      397 |
| neon_vst  | cookie_r11.3m | basal_area   | dead_ba_fraction          |  0.04  |      0.185 |    0.181 |      0.185 |       840 |      275 |
| neon_vst  | cookie_r11.3m | size_density | live_tree_density_per_ha  |  0.498 |      0.811 |  240.746 |    339.619 |      1080 |      397 |
| neon_vst  | cookie_r11.3m | size_density | qmd_cm                    |  0.357 |      0.571 |    8.761 |     10.926 |       764 |      254 |
| neon_vst  | cookie_r11.3m | size_density | large_tree_density_per_ha |  0.391 |      0.554 |   18.687 |     23.938 |      1080 |      397 |
| neon_vst  | cookie_r11.3m | size_density | ba_gini                   |  0.215 |      0.503 |    0.124 |      0.14  |       718 |      237 |
| neon_vst  | cookie_r11.3m | understory   | small_stem_density_per_ha | -0.001 |      0.374 | 3089.98  |   3087.89  |      1073 |      397 |
| neon_vst  | cookie_r11.3m | understory   | small_stem_density_log    |  0.286 |      0.407 |    3.037 |      3.594 |      1073 |      397 |
| neon_vst  | cookie_r11.3m | height       | top_height_m              |  0.68  |      0.873 |    4.02  |      7.107 |       821 |      218 |
| neon_vst  | cookie_r11.3m | height       | max_height_m              |  0.676 |      0.866 |    4.691 |      8.245 |       821 |      218 |
| neon_vst  | cookie_r11.3m | height       | lorey_height_m            |  0.715 |      0.893 |    3.816 |      7.148 |       744 |      202 |
| neon_vst  | cookie_r11.3m | height       | height_sd_m               |  0.502 |      0.749 |    2.053 |      2.91  |       702 |      189 |
