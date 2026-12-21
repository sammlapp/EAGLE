# lidr_std_terrain: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling         |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.255 | 0.00 - 0.54            |           1 | cookie_r15m+loc |       414 |      421 |               57 |               0.187 |     0.255 |      0.255 | 0.312 |    0.067 |          15 |
| nlcd_level1         |   0.37  | 0.00 - 0.70            |           1 | cookie_r15m+loc |       414 |      421 |               57 |               0.187 |     0.37  |      0.376 | 0.492 |    0.125 |           8 |
| nlcd_forest         |   0.839 | 0.76 - 0.92            |           1 | cookie_r15m+loc |       395 |      404 |               56 |               0.191 |     0.839 |      0.842 | 0.884 |    0.5   |           2 |
| lfrdb_ecosys        |   0.173 | 0.00 - 0.75            |           1 | cookie_r50m+loc |      3752 |     3558 |              717 |               0.996 |     0.173 |      0.121 | 0.166 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.185 | 0.00 - 1.00            |           1 | cookie_r50m+loc |      3752 |     3557 |              717 |               0.996 |     0.185 |      0.126 | 0.162 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.295 | 0.00 - 0.94            |           1 | cookie_r30m+loc |      3334 |     2425 |              349 |               0.624 |     0.295 |      0.249 | 0.359 |    0.018 |          55 |
| nps_vmi_group       |   0.23  | 0.00 - 0.94            |           1 | cookie_r30m+loc |      3334 |     2425 |              349 |               0.624 |     0.23  |      0.181 | 0.254 |    0.011 |          94 |
| vegbench_formation  |   0.265 | 0.00 - 0.50            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.265 |      0.207 | 0.322 |    0.062 |          16 |
| vegbench_division   |   0.276 | 0.00 - 0.50            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.276 |      0.213 | 0.295 |    0.048 |          21 |
| vegbench_macrogroup |   0.238 | 0.00 - 0.52            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.238 |      0.162 | 0.2   |    0.026 |          38 |
| vegbench_group      |   0.21  | 0.00 - 0.53            |           1 | cookie_r50m+loc |      5843 |     3106 |              491 |               0.472 |     0.21  |      0.134 | 0.182 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.868 |     0.223 | 0.08 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1386 |     1402 |                0 |               0.17  |        0.868 |             0.037 |         346 |
| butterflies_occurrence   |   0.754 |     0.39  | 0.03 - 1.00                 | 0.01 - 1.00              |           1 | cookie_r50m+loc  |       135 |      129 |                1 |               0.343 |        0.754 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.756 |     0.114 | 0.02 - 1.00                 | 0.00 - 0.86              |           1 | cookie_r100m+loc |      1568 |     1721 |              120 |               0     |        0.756 |             0.035 |         148 |
| satbird_winter_occupancy |   0.911 |     0.408 | 0.17 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     32887 |     5883 |             1744 |               0     |        0.911 |             0.087 |         584 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling           |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:------------------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.363 |        0.352 |          0.302 |          nan     |            nan     |          nan     |           nan     | 0.23 - 0.56             |         nan | cookie_r22.9m+loc |      4511 |     4456 |              944 |               0.094 |     0.351 |           0.584 |           8 |
| ofo_trees |     nan |         nan     |        0.83  |        nan     |            0.275 |              0.448 |          nan     |             0.495 | 0.06 - 0.83             |         nan | cookie_r30m+loc   |        82 |       23 |                4 |               0     |     0.46  |           0.722 |           7 |
| neon_vst  |     nan |         nan     |        0.772 |        nan     |            0.402 |              0.385 |            0.201 |           nan     | 0.09 - 0.82             |         nan | cookie_r11.3m+loc |      1081 |      397 |              102 |               0.328 |     0.486 |           0.709 |          12 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling           | group        | target                    |    r2 |   spearman |     rmse |   test_std |   n_train |   n_test |
|:----------|:------------------|:-------------|:--------------------------|------:|-----------:|---------:|-----------:|----------:|---------:|
| blm_aim   | cookie_r22.9m+loc | cover_gap    | TotalFoliarCover_pct      | 0.427 |      0.643 |   17.159 |     22.668 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc | cover_gap    | AH_ShrubCover_pct         | 0.275 |      0.544 |   11.621 |     13.645 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc | cover_gap    | AH_SagebrushCover_pct     | 0.318 |      0.621 |   10.062 |     12.181 |      4511 |     4456 |
| blm_aim   | cookie_r22.9m+loc | cover_gap    | GapCover_101_plus_pct     | 0.433 |      0.653 |   19.884 |     26.399 |      4057 |     4026 |
| blm_aim   | cookie_r22.9m+loc | height       | Hgt_Woody_Avg_cm          | 0.565 |      0.645 |   48.014 |     72.772 |      4139 |     4112 |
| blm_aim   | cookie_r22.9m+loc | height       | Hgt_Shrub_Avg_cm          | 0.234 |      0.512 |   22.727 |     25.975 |      3976 |     3910 |
| blm_aim   | cookie_r22.9m+loc | height       | Hgt_Herbaceous_Avg_cm     | 0.257 |      0.491 |   10.647 |     12.347 |      4426 |     4371 |
| blm_aim   | cookie_r22.9m+loc | richness     | NumSpp_Total_n            | 0.302 |      0.567 |    6.53  |      7.814 |      4511 |     4456 |
| ofo_trees | cookie_r30m+loc   | basal_area   | live_ba_m2ha              | 0.492 |      0.77  |   13.445 |     18.864 |        75 |       22 |
| ofo_trees | cookie_r30m+loc   | basal_area   | snag_ba_m2ha              | 0.058 |      0.609 |    6.587 |      6.785 |        73 |       22 |
| ofo_trees | cookie_r30m+loc   | composition  | conifer_ba_fraction       | 0.495 |      0.776 |    0.157 |      0.221 |        74 |       22 |
| ofo_trees | cookie_r30m+loc   | size_density | qmd_cm                    | 0.617 |      0.828 |    8.263 |     13.359 |        74 |       22 |
| ofo_trees | cookie_r30m+loc   | size_density | large_tree_density_per_ha | 0.524 |      0.509 |   15.654 |     22.69  |        75 |       22 |
| ofo_trees | cookie_r30m+loc   | size_density | live_tree_density_per_ha  | 0.201 |      0.6   |   97.725 |    109.35  |        75 |       22 |
| ofo_trees | cookie_r30m+loc   | height       | top_height_m              | 0.83  |      0.963 |    2.489 |      6.031 |        72 |       22 |
| neon_vst  | cookie_r11.3m+loc | basal_area   | live_ba_m2ha              | 0.617 |      0.865 |   10.442 |     16.88  |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | basal_area   | snag_ba_m2ha              | 0.186 |      0.643 |    3.731 |      4.135 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | size_density | live_tree_density_per_ha  | 0.477 |      0.753 |  245.574 |    339.619 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | size_density | qmd_cm                    | 0.388 |      0.586 |    8.544 |     10.926 |       764 |      254 |
| neon_vst  | cookie_r11.3m+loc | size_density | large_tree_density_per_ha | 0.408 |      0.606 |   18.411 |     23.938 |      1080 |      397 |
| neon_vst  | cookie_r11.3m+loc | size_density | ba_gini                   | 0.267 |      0.543 |    0.12  |      0.14  |       718 |      237 |
| neon_vst  | cookie_r11.3m+loc | understory   | small_stem_density_per_ha | 0.086 |      0.499 | 2952.18  |   3087.89  |      1073 |      397 |
| neon_vst  | cookie_r11.3m+loc | understory   | small_stem_density_log    | 0.316 |      0.397 |    2.973 |      3.594 |      1073 |      397 |
| neon_vst  | cookie_r11.3m+loc | height       | top_height_m              | 0.785 |      0.902 |    3.295 |      7.107 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc | height       | max_height_m              | 0.818 |      0.924 |    3.515 |      8.245 |       821 |      218 |
| neon_vst  | cookie_r11.3m+loc | height       | lorey_height_m            | 0.821 |      0.932 |    3.022 |      7.148 |       744 |      202 |
| neon_vst  | cookie_r11.3m+loc | height       | height_sd_m               | 0.663 |      0.859 |    1.688 |      2.91  |       702 |      189 |
