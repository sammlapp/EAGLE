# satclip_l40: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.205 | 0.00 - 0.35            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.205 |      0.197 | 0.228 |    0.067 |          15 |
| nlcd_level1         |   0.276 | 0.00 - 0.42            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.276 |      0.274 | 0.321 |    0.125 |           8 |
| nlcd_forest         |   0.672 | 0.51 - 0.77            |           1 | location  |       424 |      431 |                0 |               0.191 |     0.672 |      0.64  | 0.687 |    0.5   |           2 |
| pnw_cms_species     |   0.224 | 0.00 - 0.85            |           1 | location  |       706 |      469 |                0 |               0.982 |     0.224 |      0.099 | 0.092 |    0.062 |          16 |
| lfrdb_ecosys        |   0.107 | 0.00 - 0.68            |           1 | location  |      4041 |     3986 |                0 |               0.996 |     0.107 |      0.045 | 0.125 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.098 | 0.00 - 0.67            |           1 | location  |      4041 |     3985 |                0 |               0.996 |     0.098 |      0.038 | 0.05  |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.18  | 0.00 - 0.53            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.18  |      0.094 | 0.205 |    0.018 |          57 |
| nps_vmi_group       |   0.111 | 0.00 - 0.58            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.111 |      0.047 | 0.091 |    0.01  |          96 |
| vegbench_formation  |   0.186 | 0.00 - 0.40            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.186 |      0.083 | 0.099 |    0.062 |          16 |
| vegbench_division   |   0.104 | 0.00 - 0.34            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.104 |      0.051 | 0.054 |    0.048 |          21 |
| vegbench_macrogroup |   0.125 | 0.00 - 0.29            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.125 |      0.055 | 0.051 |    0.026 |          38 |
| vegbench_group      |   0.132 | 0.00 - 0.37            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.132 |      0.043 | 0.059 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.862 |     0.229 | 0.10 - 1.00                 | 0.00 - 1.00              |           1 | location  |      1386 |     1402 |                0 |               0.17  |        0.862 |             0.037 |         346 |
| butterflies_occurrence   |   0.762 |     0.455 | 0.02 - 1.00                 | 0.01 - 1.00              |           1 | location  |       136 |      129 |                0 |               0.343 |        0.762 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.748 |     0.141 | 0.06 - 1.00                 | 0.00 - 1.00              |           1 | location  |      1595 |     1814 |                0 |               0     |        0.748 |             0.035 |         150 |
| satbird_winter_occupancy |   0.897 |     0.37  | 0.00 - 1.00                 | 0.00 - 1.00              |           1 | location  |     34327 |     6187 |                0 |               0     |        0.897 |             0.087 |         587 |
| satbird_summer_occupancy |   0.911 |     0.338 | 0.51 - 1.00                 | 0.00 - 1.00              |           1 | location  |     75846 |    16575 |                0 |               0     |        0.911 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__composition |   r2__size_density |   r2__understory | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|------------------:|-------------------:|-----------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.309 |        0.208 |          0.174 |          nan     |           nan     |            nan     |          nan     | 0.16 - 0.41             |         nan | location  |      4962 |     4949 |                0 |               0.094 |     0.254 |           0.516 |           8 |
| ofo_trees |     nan |         nan     |        0.412 |        nan     |            0.287 |             0.228 |              0.175 |          nan     | -0.16 - 0.57            |         nan | location  |       117 |       49 |                0 |               0     |     0.248 |           0.413 |           7 |
| neon_vst  |     nan |         nan     |       -0.228 |        nan     |           -0.623 |           nan     |             -0.254 |            0.329 | -0.88 - 0.33            |         nan | location  |      1163 |      417 |                0 |               0.328 |    -0.259 |           0.181 |          11 |
| pnw_cms   |     nan |         nan     |        0.075 |        nan     |            0.063 |             0.164 |             -0.019 |          nan     | -0.05 - 0.16            |         nan | location  |       938 |      640 |                0 |               0.978 |     0.047 |           0.235 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | location  | cover_gap    | TotalFoliarCover_pct      |  0.414 |      0.629 |  17.401 |     22.731 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_ShrubCover_pct         |  0.183 |      0.453 |  12.244 |     13.542 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_SagebrushCover_pct     |  0.257 |      0.566 |  10.367 |     12.029 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | GapCover_101_plus_pct     |  0.384 |      0.612 |  21.102 |     26.887 |      4473 |     4493 |
| blm_aim   | location  | height       | Hgt_Woody_Avg_cm          |  0.159 |      0.473 |  65.926 |     71.891 |      4553 |     4557 |
| blm_aim   | location  | height       | Hgt_Shrub_Avg_cm          |  0.206 |      0.471 |  23.524 |     26.396 |      4378 |     4335 |
| blm_aim   | location  | height       | Hgt_Herbaceous_Avg_cm     |  0.258 |      0.501 |  10.548 |     12.244 |      4868 |     4851 |
| blm_aim   | location  | richness     | NumSpp_Total_n            |  0.174 |      0.424 |   7.077 |      7.787 |      4962 |     4949 |
| ofo_trees | location  | basal_area   | live_ba_m2ha              |  0.566 |      0.74  |  18.847 |     28.621 |       109 |       47 |
| ofo_trees | location  | basal_area   | snag_ba_m2ha              |  0.007 |     -0.079 |   9.319 |      9.351 |       107 |       47 |
| ofo_trees | location  | composition  | conifer_ba_fraction       |  0.228 |      0.385 |   0.344 |      0.391 |       106 |       40 |
| ofo_trees | location  | size_density | qmd_cm                    | -0.164 |     -0.149 |  15.637 |     14.493 |       100 |       26 |
| ofo_trees | location  | size_density | large_tree_density_per_ha |  0.207 |      0.607 |  22.95  |     25.775 |       109 |       47 |
| ofo_trees | location  | size_density | live_tree_density_per_ha  |  0.482 |      0.774 |  92.494 |    128.548 |       109 |       47 |
| ofo_trees | location  | height       | top_height_m              |  0.412 |      0.615 |   7.16  |      9.34  |        88 |       42 |
| neon_vst  | location  | basal_area   | live_ba_m2ha              | -0.367 |      0.25  |  19.573 |     16.74  |      1162 |      417 |
| neon_vst  | location  | basal_area   | snag_ba_m2ha              | -0.879 |      0.018 |   5.68  |      4.143 |      1162 |      417 |
| neon_vst  | location  | size_density | live_tree_density_per_ha  |  0.004 |      0.249 | 334.673 |    335.281 |      1162 |      417 |
| neon_vst  | location  | size_density | qmd_cm                    | -0.579 |     -0.187 |  13.472 |     10.721 |       803 |      270 |
| neon_vst  | location  | size_density | large_tree_density_per_ha | -0.26  |      0.14  |  27.045 |     24.097 |      1162 |      417 |
| neon_vst  | location  | size_density | ba_gini                   | -0.18  |      0.074 |   0.151 |      0.139 |       749 |      253 |
| neon_vst  | location  | understory   | small_stem_density_log    |  0.329 |      0.6   |   2.924 |      3.57  |      1155 |      417 |
| neon_vst  | location  | height       | top_height_m              | -0.367 |      0.182 |   8.204 |      7.016 |       877 |      235 |
| neon_vst  | location  | height       | max_height_m              | -0.397 |      0.242 |   9.608 |      8.128 |       877 |      235 |
| neon_vst  | location  | height       | lorey_height_m            | -0.184 |      0.124 |   7.669 |      7.048 |       783 |      218 |
| neon_vst  | location  | height       | height_sd_m               |  0.034 |      0.298 |   2.785 |      2.834 |       733 |      205 |
| pnw_cms   | location  | basal_area   | live_ba_m2ha              |  0.112 |      0.355 |  37.175 |     39.445 |       938 |      640 |
| pnw_cms   | location  | basal_area   | snag_ba_m2ha              |  0.015 |      0.095 |  12.153 |     12.242 |       938 |      640 |
| pnw_cms   | location  | composition  | conifer_ba_fraction       |  0.164 |      0.538 |   0.213 |      0.233 |       912 |      611 |
| pnw_cms   | location  | size_density | live_tree_density_per_ha  | -0.022 |      0.045 | 266.283 |    263.443 |       938 |      640 |
| pnw_cms   | location  | size_density | qmd_cm                    |  0.044 |      0.169 |  22.024 |     22.52  |       871 |      586 |
| pnw_cms   | location  | size_density | large_tree_density_per_ha | -0.051 |      0.149 |  55.409 |     54.04  |       938 |      640 |
| pnw_cms   | location  | size_density | ba_gini                   | -0.048 |     -0.031 |   0.17  |      0.166 |       829 |      553 |
| pnw_cms   | location  | height       | top_height_m              |  0.098 |      0.402 |  15.032 |     15.831 |       760 |      463 |
| pnw_cms   | location  | height       | max_height_m              |  0.096 |      0.369 |  19.527 |     20.541 |       760 |      463 |
| pnw_cms   | location  | height       | lorey_height_m            |  0.127 |      0.469 |  16.14  |     17.27  |       727 |      440 |
| pnw_cms   | location  | height       | height_sd_m               | -0.02  |      0.024 |   7.304 |      7.232 |       689 |      411 |
