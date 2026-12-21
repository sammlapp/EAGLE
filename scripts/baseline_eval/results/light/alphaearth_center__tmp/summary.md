# alphaearth_center__tmp: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## regression (score = mean_r2)

| task      |   score |   r2__basal_area |   r2__composition |   r2__size_density |   r2__height | r2 range (per target)   | min_count   | pooling   |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_r2 |   mean_spearman |   n_targets |
|:----------|--------:|-----------------:|------------------:|-------------------:|-------------:|:------------------------|:------------|:----------|----------:|---------:|-----------------:|--------------------:|----------:|----------------:|------------:|
| ofo_trees |     nan |            0.276 |             0.081 |              0.277 |        0.42  | -0.02 - 0.57            |             | center    |       117 |       49 |                0 |               0     |     0.269 |           0.598 |           7 |
| pnw_cms   |     nan |            0.301 |             0.254 |              0.34  |        0.547 | 0.10 - 0.60             |             | center    |       938 |      640 |                0 |               0.978 |     0.4   |           0.66  |          11 |

## regression tasks with target groups: R2 per target (score blank above; the targets measure different things, so `r2__<group>` = mean R2 within a group is reported instead of one mean)

| task      | pooling   | group        | target                    |     r2 |   spearman |    rmse |   test_std |   n_train |   n_test |
|:----------|:----------|:-------------|:--------------------------|-------:|-----------:|--------:|-----------:|----------:|---------:|
| ofo_trees | center    | basal_area   | live_ba_m2ha              |  0.569 |      0.873 |  18.795 |     28.621 |       109 |       47 |
| ofo_trees | center    | basal_area   | snag_ba_m2ha              | -0.017 |      0.044 |   9.43  |      9.351 |       107 |       47 |
| ofo_trees | center    | composition  | conifer_ba_fraction       |  0.081 |      0.554 |   0.375 |      0.391 |       106 |       40 |
| ofo_trees | center    | size_density | qmd_cm                    |  0.074 |      0.466 |  13.95  |     14.493 |       100 |       26 |
| ofo_trees | center    | size_density | large_tree_density_per_ha |  0.259 |      0.712 |  22.188 |     25.775 |       109 |       47 |
| ofo_trees | center    | size_density | live_tree_density_per_ha  |  0.499 |      0.823 |  90.959 |    128.548 |       109 |       47 |
| ofo_trees | center    | height       | top_height_m              |  0.42  |      0.711 |   7.111 |      9.34  |        88 |       42 |
| pnw_cms   | center    | basal_area   | live_ba_m2ha              |  0.507 |      0.776 |  27.709 |     39.445 |       938 |      640 |
| pnw_cms   | center    | basal_area   | snag_ba_m2ha              |  0.096 |      0.401 |  11.642 |     12.242 |       938 |      640 |
| pnw_cms   | center    | composition  | conifer_ba_fraction       |  0.254 |      0.575 |   0.201 |      0.233 |       912 |      611 |
| pnw_cms   | center    | size_density | live_tree_density_per_ha  |  0.244 |      0.588 | 229.085 |    263.443 |       938 |      640 |
| pnw_cms   | center    | size_density | qmd_cm                    |  0.457 |      0.702 |  16.593 |     22.52  |       871 |      586 |
| pnw_cms   | center    | size_density | large_tree_density_per_ha |  0.429 |      0.699 |  40.853 |     54.04  |       938 |      640 |
| pnw_cms   | center    | size_density | ba_gini                   |  0.229 |      0.485 |   0.146 |      0.166 |       829 |      553 |
| pnw_cms   | center    | height       | top_height_m              |  0.598 |      0.794 |  10.042 |     15.831 |       760 |      463 |
| pnw_cms   | center    | height       | max_height_m              |  0.574 |      0.77  |  13.405 |     20.541 |       760 |      463 |
| pnw_cms   | center    | height       | lorey_height_m            |  0.554 |      0.757 |  11.534 |     17.27  |       727 |      440 |
| pnw_cms   | center    | height       | height_sd_m               |  0.464 |      0.715 |   5.294 |      7.232 |       689 |      411 |
