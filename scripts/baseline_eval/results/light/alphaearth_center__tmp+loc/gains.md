# alphaearth_center__tmp+loc: what the features add beyond location

Three linear probes per task on the same rows (those with features): location alone (192 random Fourier features), the features alone, and both (blocks scaled to equal total variance). `gain` = both - location, with a 95% cluster-bootstrap interval over 0.25-degree cells of test rows; `p_gain_le0` = share of bootstrap replicates with gain <= 0; `loc_adds` = both - features. Method: docstring of scripts/baseline_eval/02_linear_probe.py.

| task      | min_count   | metric   |   location |   features |   location+features |   gain | gain_ci          |   p_gain_le0 |   loc_adds | loc_adds_ci      |   n_train |   n_test |   n_test_cells |   n_no_embedding |
|:----------|:------------|:---------|-----------:|-----------:|--------------------:|-------:|:-----------------|-------------:|-----------:|:-----------------|----------:|---------:|---------------:|-----------------:|
| ofo_trees |             | mean_r2  |      0.208 |      0.269 |               0.367 |  0.158 | [+0.095, +0.503] |        0.012 |      0.097 | [-0.013, +0.709] |       117 |       49 |              8 |                0 |
| pnw_cms   |             | mean_r2  |      0.094 |      0.4   |               0.401 |  0.307 | [+0.273, +0.397] |        0     |      0.001 | [-0.022, +0.012] |       938 |      640 |             36 |                0 |
