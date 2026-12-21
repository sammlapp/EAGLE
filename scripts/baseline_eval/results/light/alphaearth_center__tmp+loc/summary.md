# alphaearth_center__tmp+loc: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## regression (score = mean_r2)

| task      |   score |   r2__basal_area |   r2__composition |   r2__size_density |   r2__height | r2 range (per target)   | min_count   | pooling    |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|-----------------:|------------------:|-------------------:|-------------:|:------------------------|:------------|:-----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| ofo_trees |     nan |            0.366 |             0.275 |              0.344 |        0.528 | 0.02 - 0.71             |             | center+loc |       117 |       49 |                0 |               0     |     0.367 |           0.604 |           7 |
| pnw_cms   |     nan |            0.294 |             0.257 |              0.33  |        0.562 | 0.08 - 0.62             |             | center+loc |       938 |      640 |                0 |               0.978 |     0.401 |           0.658 |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling    | group        | target                    |    r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:-----------|:-------------|:--------------------------|------:|-----------:|--------:|-----------:|----------:|---------:|
| ofo_trees | center+loc | basal_area   | live_ba_m2ha              | 0.713 |      0.869 |  15.331 |     28.621 |       109 |       47 |
| ofo_trees | center+loc | basal_area   | snag_ba_m2ha              | 0.018 |      0.165 |   9.265 |      9.351 |       107 |       47 |
| ofo_trees | center+loc | composition  | conifer_ba_fraction       | 0.275 |      0.563 |   0.333 |      0.391 |       106 |       40 |
| ofo_trees | center+loc | size_density | qmd_cm                    | 0.074 |      0.375 |  13.944 |     14.493 |       100 |       26 |
| ofo_trees | center+loc | size_density | large_tree_density_per_ha | 0.313 |      0.726 |  21.36  |     25.775 |       109 |       47 |
| ofo_trees | center+loc | size_density | live_tree_density_per_ha  | 0.645 |      0.8   |  76.62  |    128.548 |       109 |       47 |
| ofo_trees | center+loc | height       | top_height_m              | 0.528 |      0.729 |   6.414 |      9.34  |        88 |       42 |
| pnw_cms   | center+loc | basal_area   | live_ba_m2ha              | 0.506 |      0.774 |  27.732 |     39.445 |       938 |      640 |
| pnw_cms   | center+loc | basal_area   | snag_ba_m2ha              | 0.082 |      0.382 |  11.727 |     12.242 |       938 |      640 |
| pnw_cms   | center+loc | composition  | conifer_ba_fraction       | 0.257 |      0.592 |   0.201 |      0.233 |       912 |      611 |
| pnw_cms   | center+loc | size_density | live_tree_density_per_ha  | 0.2   |      0.545 | 235.676 |    263.443 |       938 |      640 |
| pnw_cms   | center+loc | size_density | qmd_cm                    | 0.451 |      0.689 |  16.679 |     22.52  |       871 |      586 |
| pnw_cms   | center+loc | size_density | large_tree_density_per_ha | 0.42  |      0.692 |  41.158 |     54.04  |       938 |      640 |
| pnw_cms   | center+loc | size_density | ba_gini                   | 0.248 |      0.502 |   0.144 |      0.166 |       829 |      553 |
| pnw_cms   | center+loc | height       | top_height_m              | 0.616 |      0.801 |   9.806 |     15.831 |       760 |      463 |
| pnw_cms   | center+loc | height       | max_height_m              | 0.589 |      0.774 |  13.175 |     20.541 |       760 |      463 |
| pnw_cms   | center+loc | height       | lorey_height_m            | 0.574 |      0.764 |  11.267 |     17.27  |       727 |      440 |
| pnw_cms   | center+loc | height       | height_sd_m               | 0.467 |      0.718 |   5.277 |      7.232 |       689 |      411 |
