# forpt: linear probe results

Test rows only (the datasets' spatial hold-out). `frac clipped` = share of rows whose survey year is outside the imagery years and uses the nearest available year. `score` is the macro average over classes / species / targets; the range columns give the lowest - highest per-class (F1), per-species (AUROC, AP) or per-target (R2) value.

## multiclass (score = bal_acc)

| task                |   score | f1 range (per class)   |   min_count | pooling                |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   bal_acc |   macro_f1 |   acc |   chance |   n_classes |
|:--------------------|--------:|:-----------------------|------------:|:-----------------------|----------:|---------:|-----------------:|--------------------:|----------:|-----------:|------:|---------:|------------:|
| nlcd                |   0.435 | 0.20 - 0.68            |          20 | cookie_s30m+loc        |       414 |      421 |               57 |               0.187 |     0.435 |      0.436 | 0.456 |    0.125 |           8 |
| nlcd                |   0.309 | 0.00 - 0.54            |           1 | cookie_s30m+loc        |       414 |      421 |               57 |               0.187 |     0.309 |      0.295 | 0.338 |    0.067 |          15 |
| nlcd_level1         |   0.551 | 0.42 - 0.74            |          20 | cookie_s30m+loc        |       414 |      421 |               57 |               0.187 |     0.551 |      0.546 | 0.579 |    0.167 |           6 |
| nlcd_level1         |   0.415 | 0.00 - 0.75            |           1 | cookie_s30m+loc        |       414 |      421 |               57 |               0.187 |     0.415 |      0.416 | 0.542 |    0.125 |           8 |
| nlcd_forest         |   0.901 | 0.82 - 0.93            |          20 | cookie_s30m+loc        |       395 |      404 |               56 |               0.191 |     0.901 |      0.875 | 0.901 |    0.5   |           2 |
| nlcd_forest         |   0.901 | 0.82 - 0.93            |           1 | cookie_s30m+loc        |       395 |      404 |               56 |               0.191 |     0.901 |      0.875 | 0.901 |    0.5   |           2 |
| pnw_cms_species     |   0.81  | 0.58 - 0.97            |          20 | cookie_r11.3-17.9m+loc |       702 |      467 |                6 |               0.982 |     0.81  |      0.789 | 0.908 |    0.333 |           3 |
| pnw_cms_species     |   0.275 | 0.00 - 0.82            |           1 | cookie_r11.3-17.9m+loc |       702 |      467 |                6 |               0.982 |     0.275 |      0.209 | 0.482 |    0.062 |          16 |
| lfrdb_ecosys        |   0.415 | 0.13 - 0.89            |          20 | cookie_r50m+loc        |      3752 |     3558 |              717 |               0.996 |     0.415 |      0.416 | 0.498 |    0.05  |          20 |
| lfrdb_ecosys        |   0.167 | 0.00 - 1.00            |           1 | cookie_r50m+loc        |      3752 |     3558 |              717 |               0.996 |     0.167 |      0.136 | 0.186 |    0.009 |         109 |
| lfrdb_nvc_group     |   0.3   | 0.00 - 0.74            |          20 | cookie_r50m+loc        |      3752 |     3557 |              717 |               0.996 |     0.3   |      0.284 | 0.345 |    0.04  |          25 |
| lfrdb_nvc_group     |   0.155 | 0.00 - 0.67            |           1 | cookie_r50m+loc        |      3752 |     3557 |              717 |               0.996 |     0.155 |      0.122 | 0.184 |    0.009 |         111 |
| nps_vmi_macrogroup  |   0.409 | 0.00 - 0.93            |          20 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.409 |      0.39  | 0.453 |    0.045 |          22 |
| nps_vmi_macrogroup  |   0.273 | 0.00 - 0.91            |           1 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.273 |      0.241 | 0.379 |    0.018 |          55 |
| nps_vmi_group       |   0.418 | 0.00 - 0.98            |          20 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.418 |      0.392 | 0.475 |    0.048 |          21 |
| nps_vmi_group       |   0.213 | 0.00 - 0.91            |           1 | cookie_r30m+loc        |      3334 |     2425 |              349 |               0.624 |     0.213 |      0.173 | 0.315 |    0.011 |          94 |
| vegbench_formation  |   0.402 | 0.13 - 0.61            |          20 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.402 |      0.384 | 0.471 |    0.091 |          11 |
| vegbench_formation  |   0.268 | 0.00 - 0.49            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.268 |      0.197 | 0.281 |    0.062 |          16 |
| vegbench_division   |   0.362 | 0.06 - 0.60            |          20 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.362 |      0.339 | 0.435 |    0.067 |          15 |
| vegbench_division   |   0.273 | 0.00 - 0.54            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.273 |      0.236 | 0.363 |    0.048 |          21 |
| vegbench_macrogroup |   0.319 | 0.00 - 0.50            |          20 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.319 |      0.263 | 0.334 |    0.04  |          25 |
| vegbench_macrogroup |   0.243 | 0.00 - 0.54            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.243 |      0.195 | 0.288 |    0.026 |          38 |
| vegbench_group      |   0.251 | 0.00 - 0.56            |          20 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.251 |      0.226 | 0.297 |    0.027 |          37 |
| vegbench_group      |   0.2   | 0.00 - 0.53            |           1 | cookie_r50m+loc        |      5843 |     3106 |              491 |               0.472 |     0.2   |      0.157 | 0.227 |    0.014 |          72 |

## multilabel (score = mean_auroc)

| task                     |   score |   mean_ap | auroc range (per species)   | ap range (per species)   |   min_count | pooling          |   n_train |   n_test |   n_no_embedding |   frac_year_clipped |   mean_auroc |   mean_prevalence |   n_species |
|:-------------------------|--------:|----------:|:----------------------------|:-------------------------|------------:|:-----------------|----------:|---------:|-----------------:|--------------------:|-------------:|------------------:|------------:|
| bbs_occurrence           |   0.874 |     0.201 | 0.61 - 0.99                 | 0.01 - 0.83              |          20 | cookie_r100m+loc |      6450 |     6484 |                0 |               0.215 |        0.874 |             0.036 |         164 |
| bbs_occurrence           |   0.881 |     0.129 | 0.31 - 1.00                 | 0.00 - 0.83              |           1 | cookie_r100m+loc |      6450 |     6484 |                0 |               0.215 |        0.881 |             0.017 |         358 |
| butterflies_occurrence   |   0.7   |     0.596 | 0.50 - 0.94                 | 0.18 - 0.93              |          20 | cookie_r50m+loc  |       135 |      129 |                1 |               0.343 |        0.7   |             0.413 |          50 |
| butterflies_occurrence   |   0.779 |     0.417 | 0.03 - 1.00                 | 0.01 - 1.00              |           1 | cookie_r50m+loc  |       135 |      129 |                1 |               0.343 |        0.779 |             0.136 |         214 |
| snapshot_usa_occurrence  |   0.791 |     0.308 | 0.55 - 0.98                 | 0.02 - 0.94              |          20 | cookie_r100m+loc |      1568 |     1721 |              120 |               0     |        0.791 |             0.127 |          37 |
| snapshot_usa_occurrence  |   0.758 |     0.137 | 0.21 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |      1568 |     1721 |              120 |               0     |        0.758 |             0.035 |         148 |
| satbird_winter_occupancy |   0.913 |     0.472 | 0.59 - 1.00                 | 0.02 - 0.95              |          20 | cookie_r100m+loc |     32887 |     5883 |             1744 |               0     |        0.913 |             0.109 |         465 |
| satbird_winter_occupancy |   0.909 |     0.402 | 0.29 - 1.00                 | 0.00 - 1.00              |           1 | cookie_r100m+loc |     32887 |     5883 |             1744 |               0     |        0.909 |             0.087 |         584 |
