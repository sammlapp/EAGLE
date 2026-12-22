# Do the spatial hold-outs remove the location signal?

Experiment of 2026-12-21, all 21 benchmark tasks. **Short answer: they weaken it, but on most tasks a good part remains.**
Copying the labels of the nearest training locations still scores well above chance on nearly every classification and
species task.

## Question

The test rows of most tasks are spatially separated from the train rows, so that a model cannot score well just by recognising a
place. Is the separation large enough to remove the useful spatial information, or does it persist at broader scales? The
existing location baseline (a linear probe on random Fourier features of position, "RFF") is trained, so it mixes this
question with how well the model fits. Nearest neighbours need no training and test it directly.

## Method

- **Predictor:** a test row gets the labels of its k = 1 or 10 nearest train rows: majority vote (classes), share of
  neighbours with the species, or mean value (regression). k is fixed, not tuned.
- **Distance:** Euclidean in latitude, longitude and elevation (USGS 3DEP 10 m), each standardized to unit variance on the
  train rows. A variant leaves elevation out.
- **Splits:** *real* = the dataset's own split. *Random* = the same train / test flags shuffled once over the rows, so the
  sizes are equal but test rows can sit right next to train rows. Real minus random is what the hold-out removes.
- **Scoring:** as for the linear probes, with all classes that occur in both train and test: balanced accuracy, mean AUROC over
  species, mean R2 over targets.

Reproduce (under a minute on 4 CPUs): `PYTHONPATH=src python scripts/baseline_eval/18_spatial_holdout_check.py`, which writes
[`results/spatial_holdout_check.csv`](results/spatial_holdout_check.csv). The k-NN baselines themselves
(`06_location_baseline.py --knn K`) are in the normal results as `location_knn1` and `location_knn10`.

## Results

"km" = distance from a test row to the nearest train row. RFF probe = the light location probe on the real split. For R2, "chance" is
0, the score of predicting the test mean.

| task | km to nearest train row, real (median / p90) | km, random (median) | chance | k=1 real | k=1 random | k=10 real | k=10 random | k=1 no elev. | k=10 no elev. | RFF probe |
|---|---|---|---|---|---|---|---|---|---|---|
| **balanced accuracy** | | | | | | | | | | |
| nlcd | 53 / 123 | 45 | 0.067 | 0.153 | 0.217 | 0.199 | 0.222 | 0.160 | 0.195 | 0.188 |
| nlcd_level1 | 53 / 123 | 45 | 0.125 | 0.261 | 0.313 | 0.286 | 0.317 | 0.250 | 0.270 | 0.271 |
| nlcd_forest | 57 / 130 | 50 | 0.500 | 0.591 | 0.592 | 0.544 | 0.580 | 0.558 | 0.529 | 0.653 |
| pnw_cms_species | 8.4 / 126 | 0.9 | 0.062 | 0.197 | 0.293 | 0.166 | 0.231 | 0.167 | 0.133 | 0.207 |
| lfrdb_ecosys | 111 / 892 | 0.2 | 0.009 | 0.127 | 0.226 | 0.119 | 0.196 | 0.108 | 0.091 | 0.106 |
| lfrdb_nvc_group | 111 / 892 | 0.2 | 0.009 | 0.124 | 0.226 | 0.095 | 0.183 | 0.111 | 0.085 | 0.114 |
| nps_vmi_macrogroup | 10 / 187 | 0.2 | 0.018 | 0.213 | 0.325 | 0.167 | 0.266 | 0.134 | 0.133 | 0.173 |
| nps_vmi_group | 10 / 187 | 0.2 | 0.010 | 0.157 | 0.293 | 0.129 | 0.228 | 0.100 | 0.110 | 0.113 |
| vegbench_formation | 7.9 / 31 | 0.3 | 0.062 | 0.149 | 0.297 | 0.176 | 0.307 | 0.149 | 0.159 | 0.162 |
| vegbench_division | 7.9 / 31 | 0.3 | 0.048 | 0.142 | 0.282 | 0.164 | 0.273 | 0.133 | 0.131 | 0.169 |
| vegbench_macrogroup | 7.9 / 31 | 0.3 | 0.026 | 0.114 | 0.229 | 0.144 | 0.234 | 0.100 | 0.123 | 0.181 |
| vegbench_group | 7.9 / 31 | 0.3 | 0.014 | 0.093 | 0.179 | 0.102 | 0.191 | 0.066 | 0.086 | 0.125 |
| **mean AUROC** | | | | | | | | | | |
| bbs_occurrence | 36 / 69 | 35 | 0.500 | 0.592 | 0.579 | 0.755 | 0.748 | 0.589 | 0.748 | 0.857 |
| butterflies_occurrence | 18 / 37 | 7.7 | 0.500 | 0.632 | 0.703 | 0.750 | 0.799 | 0.618 | 0.756 | 0.779 |
| snapshot_usa_occurrence | 67 / 230 | 0.3 | 0.500 | 0.538 | 0.607 | 0.606 | 0.764 | 0.542 | 0.601 | 0.746 |
| satbird_winter_occupancy | 13 / 26 | 1.3 | 0.500 | 0.642 | 0.693 | 0.802 | 0.854 | 0.647 | 0.792 | 0.893 |
| satbird_summer_occupancy | 12 / 21 | 1.0 | 0.500 | 0.651 | 0.696 | 0.813 | 0.875 | 0.645 | 0.807 | 0.904 |
| **mean R2** | | | | | | | | | | |
| blm_aim | 7.8 / 19 | 2.0 | 0.000 | -0.130 | 0.019 | 0.286 | 0.330 | -0.167 | 0.261 | 0.227 |
| ofo_trees | 1.0 / 6.4 | 0.2 | 0.000 | -0.216 | -0.369 | 0.210 | 0.033 | -0.314 | 0.131 | 0.208 |
| neon_vst | 52 / 3166 | 0.1 | 0.000 | -0.643 | 0.061 | -0.329 | 0.432 | -1.083 | -0.307 | 0.127 |
| pnw_cms | 8.9 / 101 | 0.8 | 0.000 | -0.655 | -0.549 | 0.005 | 0.099 | -0.623 | 0.032 | 0.094 |

Spearman (regression tasks, mean over targets):

| task | k=1 real | k=1 random | k=10 real | k=10 random |
|---|---|---|---|---|
| blm_aim | 0.432 | 0.550 | 0.561 | 0.598 |
| ofo_trees | 0.262 | 0.472 | 0.444 | 0.477 |
| neon_vst | 0.408 | 0.568 | 0.192 | 0.679 |
| pnw_cms | 0.155 | 0.282 | 0.239 | 0.375 |

## Interpretation

1. **Vegetation classes: about half of the signal survives.** On LFRDB, NPS, VegBench and the PNW CMS species, the hold-out moves the
   nearest train row from under 1 km to a median of 8-111 km. The k = 1 score above chance falls to 37-64% of its random-split value,
   but stays 2 to 15 times chance. Vegetation types follow regions and elevation, and that information reaches
   further than the hold-out.
2. **SatBird keeps most of it.** The nearest train hotspot moves from about 1 km to 12-13 km, and k = 10 keeps 83-85% of its AUROC
   above 0.5. Bird ranges are far wider than 12 km.
3. **BBS and NLCD: the split hardly changes the distance.** Locations are so sparse that a random split already leaves a
   median of 35 km (BBS) and 45-50 km (NLCD), against 36 and 53-57 km in the real split. Similar scores are therefore expected and
   say little about the hold-out.
4. **SnapShot USA and NEON lose the most.** SnapShot USA keeps 35-40% of its AUROC above 0.5. For NEON, which is split by site, averaging 10
   neighbours goes from R2 0.43 to -0.33. Some ranking information survives at k = 1 (Spearman 0.41, random 0.57), but only with
   elevation (-0.05 without it).
5. **BLM AIM keeps most of it at k = 10** (R2 0.29, random 0.33) and beats the light RFF probe (0.23).
6. **Elevation helps on most tasks**, most clearly on NPS (macrogroup, k = 1: 0.134 without, 0.213 with).

**What this means for the benchmark.** A score above chance is not evidence that a feature set sees the vegetation: location alone
gets part of the way. Compare every model with the location baselines, and use the gain beyond location (`--with-location`,
`results/<model>+loc/gains.md`) as the direct measure. A wider hold-out would lower the location signal, but where labels
follow regions it would also turn the task into extrapolation to unseen regions, which is a different question.

## Caveats

- One random shuffle, no intervals. ofo_trees has 49 test plots, and its random split even scores below the real one at some k: read
  nothing into it.
- The set of scored classes can differ slightly between the splits, because rare classes fall differently.
- k = 1 R2 is usually negative even when neighbours are informative, because the neighbour's own noise adds to the error; use Spearman.
- AUROC from 1 or 10 votes is coarse, so k-NN below RFF on species tasks does not show that less spatial information is left.
- Votes are not class-balanced, while the linear probes are. This lowers k = 10 on tasks with rare classes.
- Standardizing latitude and longitude separately means a kilometre north-south and one east-west do not count the same. The km
  columns are true surface distances and ignore elevation, so the neighbour used is not always the closest one in km.
