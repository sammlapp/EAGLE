# satclip_l10: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.198 | 0.00 - 0.40            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.198 |      0.185 | 0.228 |    0.067 |          15 |
| nlcd_level1         |   0.283 | 0.00 - 0.43            |           1 | location  |       443 |      449 |                0 |               0.187 |     0.283 |      0.271 | 0.321 |    0.125 |           8 |
| nlcd_forest         |   0.692 | 0.53 - 0.75            |           1 | location  |       424 |      431 |                0 |               0.191 |     0.692 |      0.641 | 0.675 |    0.5   |           2 |
| pnw_cms_species     |   0.188 | 0.00 - 0.22            |           1 | location  |       706 |      469 |                0 |               0.982 |     0.188 |      0.04  | 0.049 |    0.062 |          16 |
| lfrdb_ecosys        |   0.087 | 0.00 - 0.67            |           1 | location  |      4041 |     3986 |                0 |               0.996 |     0.087 |      0.033 | 0.043 |    0.009 |         112 |
| lfrdb_nvc_group     |   0.113 | 0.00 - 0.67            |           1 | location  |      4041 |     3985 |                0 |               0.996 |     0.113 |      0.042 | 0.035 |    0.009 |         114 |
| nps_vmi_macrogroup  |   0.213 | 0.00 - 0.58            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.213 |      0.073 | 0.134 |    0.018 |          57 |
| nps_vmi_group       |   0.108 | 0.00 - 0.61            |           1 | location  |      3441 |     2667 |                0 |               0.624 |     0.108 |      0.044 | 0.073 |    0.01  |          96 |
| vegbench_formation  |   0.142 | 0.00 - 0.46            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.142 |      0.081 | 0.131 |    0.062 |          16 |
| vegbench_division   |   0.113 | 0.00 - 0.44            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.113 |      0.082 | 0.123 |    0.048 |          21 |
| vegbench_macrogroup |   0.124 | 0.00 - 0.35            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.124 |      0.047 | 0.054 |    0.026 |          38 |
| vegbench_group      |   0.118 | 0.00 - 0.53            |           1 | location  |      6163 |     3277 |                0 |               0.472 |     0.118 |      0.024 | 0.032 |    0.014 |          73 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.879 |     0.227 | 0.21 - 1.00                 | 0.00 - 1.00              |           1 | location  |      1386 |     1402 |                0 |               0.17  |        0.879 |             0.037 |         346 |
| butterflies_occurrence   |   0.771 |     0.427 | 0.03 - 1.00                 | 0.01 - 1.00              |           1 | location  |       136 |      129 |                0 |               0.343 |        0.771 |             0.136 |         215 |
| snapshot_usa_occurrence  |   0.767 |     0.132 | 0.05 - 1.00                 | 0.00 - 0.98              |           1 | location  |      1595 |     1814 |                0 |               0     |        0.767 |             0.035 |         150 |
| satbird_winter_occupancy |   0.899 |     0.353 | 0.04 - 1.00                 | 0.00 - 1.00              |           1 | location  |     34327 |     6187 |                0 |               0     |        0.899 |             0.087 |         587 |
| satbird_summer_occupancy |   0.904 |     0.314 | 0.56 - 1.00                 | 0.00 - 1.00              |           1 | location  |     75846 |    16575 |                0 |               0     |        0.904 |             0.074 |         614 |

## regression (score = mean_r2)

| task      |   score |   r2__cover_gap |   r2__height |   r2__richness |   r2__basal_area |   r2__composition |   r2__size_density |   r2__understory | r2 range (per target)   |   min_count | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|----------------:|-------------:|---------------:|-----------------:|------------------:|-------------------:|-----------------:|:------------------------|------------:|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| blm_aim   |     nan |           0.251 |        0.162 |            0.1 |          nan     |           nan     |            nan     |          nan     | 0.10 - 0.36             |         nan | location  |      4962 |     4949 |                0 |               0.094 |     0.199 |           0.444 |           8 |
| ofo_trees |     nan |         nan     |        0.349 |          nan   |            0.254 |             0.143 |              0.171 |          nan     | -0.11 - 0.51            |         nan | location  |       117 |       49 |                0 |               0     |     0.216 |           0.422 |           7 |
| neon_vst  |     nan |         nan     |        0.171 |          nan   |            0.031 |           nan     |              0.11  |            0.278 | -0.04 - 0.28            |         nan | location  |      1163 |      419 |                0 |               0.314 |     0.133 |           0.479 |          11 |
| pnw_cms   |     nan |         nan     |        0.063 |          nan   |            0.08  |             0.126 |              0.048 |          nan     | -0.00 - 0.16            |         nan | location  |       938 |      640 |                0 |               0.978 |     0.066 |           0.199 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| blm_aim   | location  | cover_gap    | TotalFoliarCover_pct      |  0.36  |      0.581 |  18.185 |     22.731 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_ShrubCover_pct         |  0.109 |      0.344 |  12.783 |     13.542 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | AH_SagebrushCover_pct     |  0.19  |      0.492 |  10.826 |     12.029 |      4962 |     4949 |
| blm_aim   | location  | cover_gap    | GapCover_101_plus_pct     |  0.347 |      0.577 |  21.728 |     26.887 |      4473 |     4493 |
| blm_aim   | location  | height       | Hgt_Woody_Avg_cm          |  0.112 |      0.385 |  67.74  |     71.891 |      4553 |     4557 |
| blm_aim   | location  | height       | Hgt_Shrub_Avg_cm          |  0.17  |      0.408 |  24.053 |     26.396 |      4378 |     4335 |
| blm_aim   | location  | height       | Hgt_Herbaceous_Avg_cm     |  0.203 |      0.443 |  10.93  |     12.244 |      4868 |     4851 |
| blm_aim   | location  | richness     | NumSpp_Total_n            |  0.1   |      0.324 |   7.386 |      7.787 |      4962 |     4949 |
| ofo_trees | location  | basal_area   | live_ba_m2ha              |  0.51  |      0.737 |  20.03  |     28.621 |       109 |       47 |
| ofo_trees | location  | basal_area   | snag_ba_m2ha              | -0.001 |     -0.09  |   9.357 |      9.351 |       107 |       47 |
| ofo_trees | location  | composition  | conifer_ba_fraction       |  0.143 |      0.348 |   0.362 |      0.391 |       106 |       40 |
| ofo_trees | location  | size_density | qmd_cm                    | -0.106 |     -0.024 |  15.243 |     14.493 |       100 |       26 |
| ofo_trees | location  | size_density | large_tree_density_per_ha |  0.187 |      0.698 |  23.246 |     25.775 |       109 |       47 |
| ofo_trees | location  | size_density | live_tree_density_per_ha  |  0.433 |      0.707 |  96.798 |    128.548 |       109 |       47 |
| ofo_trees | location  | height       | top_height_m              |  0.349 |      0.581 |   7.535 |      9.34  |        88 |       42 |
| neon_vst  | location  | basal_area   | live_ba_m2ha              |  0.107 |      0.444 |  15.868 |     16.791 |      1162 |      419 |
| neon_vst  | location  | basal_area   | snag_ba_m2ha              | -0.045 |      0.27  |   4.19  |      4.099 |      1162 |      419 |
| neon_vst  | location  | size_density | live_tree_density_per_ha  |  0.004 |      0.273 | 333.673 |    334.326 |      1162 |      419 |
| neon_vst  | location  | size_density | qmd_cm                    |  0.109 |      0.604 |  10.157 |     10.758 |       803 |      273 |
| neon_vst  | location  | size_density | large_tree_density_per_ha |  0.158 |      0.513 |  22.48  |     24.499 |      1162 |      419 |
| neon_vst  | location  | size_density | ba_gini                   |  0.17  |      0.494 |   0.126 |      0.139 |       751 |      256 |
| neon_vst  | location  | understory   | small_stem_density_log    |  0.278 |      0.511 |   3.024 |      3.558 |      1155 |      419 |
| neon_vst  | location  | height       | top_height_m              |  0.091 |      0.43  |   6.78  |      7.112 |       873 |      235 |
| neon_vst  | location  | height       | max_height_m              |  0.165 |      0.495 |   7.465 |      8.17  |       873 |      235 |
| neon_vst  | location  | height       | lorey_height_m            |  0.214 |      0.603 |   6.312 |      7.118 |       783 |      219 |
| neon_vst  | location  | height       | height_sd_m               |  0.214 |      0.629 |   2.563 |      2.892 |       735 |      206 |
| pnw_cms   | location  | basal_area   | live_ba_m2ha              |  0.157 |      0.357 |  36.222 |     39.445 |       938 |      640 |
| pnw_cms   | location  | basal_area   | snag_ba_m2ha              |  0.003 |      0.076 |  12.222 |     12.242 |       938 |      640 |
| pnw_cms   | location  | composition  | conifer_ba_fraction       |  0.126 |      0.534 |   0.218 |      0.233 |       912 |      611 |
| pnw_cms   | location  | size_density | live_tree_density_per_ha  |  0.018 |      0.091 | 261.096 |    263.443 |       938 |      640 |
| pnw_cms   | location  | size_density | qmd_cm                    |  0.086 |      0.184 |  21.525 |     22.52  |       871 |      586 |
| pnw_cms   | location  | size_density | large_tree_density_per_ha |  0.064 |      0.205 |  52.278 |     54.04  |       938 |      640 |
| pnw_cms   | location  | size_density | ba_gini                   |  0.024 |      0.205 |   0.164 |      0.166 |       829 |      553 |
| pnw_cms   | location  | height       | top_height_m              |  0.078 |      0.182 |  15.202 |     15.831 |       760 |      463 |
| pnw_cms   | location  | height       | max_height_m              |  0.091 |      0.173 |  19.58  |     20.541 |       760 |      463 |
| pnw_cms   | location  | height       | lorey_height_m            |  0.085 |      0.153 |  16.519 |     17.27  |       727 |      440 |
| pnw_cms   | location  | height       | height_sd_m               | -0.002 |      0.03  |   7.241 |      7.232 |       689 |      411 |
