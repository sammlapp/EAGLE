# location_rff: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.188 | 0.05 - 0.37            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.188 |      0.181 | 0.217 |    0.067 |          15 |
| nlcd_level1         |   0.271 | 0.05 - 0.43            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.271 |      0.263 | 0.318 |    0.125 |           8 |
| nlcd_forest         |   0.653 | 0.48 - 0.80            |           1 | location  |       424 |      431 |                0 |               0.191 |     0.653 |      0.64  | 0.708 |    0.5   |           2 |
| lfrdb_ecosys        |   0.106 | 0.00 - 0.67            |           1 | location  |      4041 |     3986 |                0 |               0.996 |     0.106 |      0.053 | 0.064 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.114 | 0.00 - 0.67            |           1 | location  |      4041 |     3985 |                0 |               0.996 |     0.114 |      0.063 | 0.08  |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.173 | 0.00 - 0.94            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.173 |      0.127 | 0.224 |    0.018 |          57 |
| nps_vmi_group       |   0.113 | 0.00 - 0.89            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.113 |      0.072 | 0.131 |    0.01  |          96 |
| vegbench_formation  |   0.162 | 0.00 - 0.43            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.162 |      0.091 | 0.119 |    0.062 |          16 |
| vegbench_division   |   0.169 | 0.00 - 0.41            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.169 |      0.115 | 0.122 |    0.048 |          21 |
| vegbench_macrogroup |   0.181 | 0.00 - 0.40            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.181 |      0.09  | 0.072 |    0.026 |          38 |
| vegbench_group      |   0.125 | 0.00 - 0.40            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.125 |      0.052 | 0.061 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.857 |     0.208 | 0.03 - 1.00                 | 0.00 - 1.00              |           1 | location  |      1386 |     1402 |                0 |               0.17  |        0.857 |             0.037 |         346 |
| butterflies_occurrence   |   0.779 |     0.451 | 0.04 - 1.00                 | 0.01 - 1.00              |           1 | location  |       136 |      129 |                0 |               0.343 |        0.779 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.746 |     0.118 | 0.09 - 1.00                 | 0.00 - 0.92              |           1 | location  |      1595 |     1814 |                0 |               0     |        0.746 |             0.035 |         150 |
| satbird_winter_occupancy |   0.893 |     0.357 | 0.12 - 1.00                 | 0.00 - 1.00              |           1 | location  |     34327 |     6187 |                0 |               0     |        0.893 |             0.087 |         587 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__size_density |   r2__understory |   r2__composition | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|-------------------:|-----------------:|------------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.288 |        0.172 |          0.145 |          nan     |            nan     |          nan     |            nan    | 0.12 - 0.38             |         nan | location  |      4962 |     4949 |                0 |               0.094 |     0.227 |           0.482 |           8 |
| ofo_trees |     nan |         nan     |        0.039 |        nan     |           -0.014 |             -0.104 |          nan     |              0.23 | -0.11 - 0.23            |         nan | location  |        86 |       23 |                0 |               0     |    -0.01  |           0.214 |           7 |
| neon_vst  |     nan |         nan     |        0.199 |        nan     |            0.022 |              0.067 |            0.198 |            nan    | 0.01 - 0.27             |         nan | location  |      1163 |      417 |                0 |               0.328 |     0.125 |           0.378 |          12 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |     rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|---------:|-----------:|----------:|---------:|
| blm_aim   | location  | cover_gap    | TotalFoliarCover_pct      |  0.378 |      0.605 |   17.927 |     22.731 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_ShrubCover_pct         |  0.161 |      0.429 |   12.405 |     13.542 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_SagebrushCover_pct     |  0.245 |      0.553 |   10.452 |     12.029 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | GapCover_101_plus_pct     |  0.369 |      0.604 |   21.365 |     26.887 |      4473 |     4493 |
| blm_aim   | location  | height       | Hgt_Woody_Avg_cm          |  0.122 |      0.381 |   67.35  |     71.891 |      4553 |     4557 |
| blm_aim   | location  | height       | Hgt_Shrub_Avg_cm          |  0.169 |      0.425 |   24.056 |     26.396 |      4378 |     4335 |
| blm_aim   | location  | height       | Hgt_Herbaceous_Avg_cm     |  0.224 |      0.459 |   10.789 |     12.244 |      4868 |     4851 |
| blm_aim   | location  | richness     | NumSpp_Total_n            |  0.145 |      0.402 |    7.2   |      7.787 |      4962 |     4949 |
| ofo_trees | location  | basal_area   | live_ba_m2ha              | -0.052 |     -0.169 |   19.346 |     18.864 |        79 |       22 |
| ofo_trees | location  | basal_area   | snag_ba_m2ha              |  0.023 |      0.735 |    6.706 |      6.785 |        77 |       22 |
| ofo_trees | location  | composition  | conifer_ba_fraction       |  0.23  |      0.773 |    0.194 |      0.221 |        78 |       22 |
| ofo_trees | location  | size_density | qmd_cm                    | -0.102 |     -0.119 |   14.027 |     13.359 |        78 |       22 |
| ofo_trees | location  | size_density | large_tree_density_per_ha | -0.115 |     -0.101 |   23.956 |     22.69  |        79 |       22 |
| ofo_trees | location  | size_density | live_tree_density_per_ha  | -0.094 |     -0.08  |  114.392 |    109.35  |        79 |       22 |
| ofo_trees | location  | height       | top_height_m              |  0.039 |      0.457 |    5.913 |      6.031 |        73 |       22 |
| neon_vst  | location  | basal_area   | live_ba_m2ha              |  0.035 |      0.368 |   16.449 |     16.74  |      1162 |      417 |
| neon_vst  | location  | basal_area   | snag_ba_m2ha              |  0.009 |      0.247 |    4.125 |      4.143 |      1162 |      417 |
| neon_vst  | location  | size_density | live_tree_density_per_ha  |  0.019 |      0.355 |  332.117 |    335.281 |      1162 |      417 |
| neon_vst  | location  | size_density | qmd_cm                    |  0.036 |      0.234 |   10.526 |     10.721 |       803 |      270 |
| neon_vst  | location  | size_density | large_tree_density_per_ha |  0.085 |      0.286 |   23.048 |     24.097 |      1162 |      417 |
| neon_vst  | location  | size_density | ba_gini                   |  0.128 |      0.358 |    0.129 |      0.139 |       749 |      253 |
| neon_vst  | location  | understory   | small_stem_density_per_ha |  0.121 |      0.502 | 2836.95  |   3025.61  |      1155 |      417 |
| neon_vst  | location  | understory   | small_stem_density_log    |  0.275 |      0.479 |    3.04  |      3.57  |      1155 |      417 |
| neon_vst  | location  | height       | top_height_m              |  0.15  |      0.258 |    6.47  |      7.016 |       877 |      235 |
| neon_vst  | location  | height       | max_height_m              |  0.225 |      0.476 |    7.156 |      8.128 |       877 |      235 |
| neon_vst  | location  | height       | lorey_height_m            |  0.169 |      0.366 |    6.425 |      7.048 |       783 |      218 |
| neon_vst  | location  | height       | height_sd_m               |  0.251 |      0.607 |    2.453 |      2.834 |       733 |      205 |
