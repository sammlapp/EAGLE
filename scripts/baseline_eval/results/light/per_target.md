# Per-target results

**Light probe** (one fit per task at a fixed l2, all classes, features only); not final numbers. Test rows of the spatial hold-out, all-classes scenario (min_count 1). Multiclass: one-vs-rest F1 per class; multilabel: AUROC per species; regression: R2 per target. `n_test` = positive (or, for regression, all) test rows. Task-level scores: `summary.md`.

## nlcd

Per-target metric: **f1**; 15 targets.

| target                       |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-----------------------------|---------:|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Barren Land                  |        8 |               0.414 |                   0.435 |   0     |       0     |      0     |          0     |              0.105 |                  0     |           0     |            0     |          0.069 |       0.5   |           0.364 |         0     |         0     |
| Cultivated Crops             |       46 |               0.768 |                   0.792 |   0.436 |       0.413 |      0.485 |          0.382 |              0.495 |                  0.372 |           0.329 |            0.364 |          0.233 |       0.781 |           0.742 |         0.4   |         0.326 |
| Deciduous Forest             |       29 |               0.542 |                   0.603 |   0.471 |       0.379 |      0.5   |          0.281 |              0.448 |                  0.387 |           0.226 |            0.205 |          0.239 |       0.339 |           0.448 |         0.228 |         0.235 |
| Developed, High Intensity    |       11 |               0.636 |                   0.6   |   0.125 |       0.143 |      0.267 |          0.125 |              0.235 |                  0.133 |           0     |            0     |          0.083 |       0.444 |           0.467 |         0     |         0.056 |
| Developed, Low Intensity     |       19 |               0.364 |                   0.24  |   0     |       0.261 |      0     |          0.091 |              0.125 |                  0.095 |           0.071 |            0.154 |          0.138 |       0.071 |           0.24  |         0.163 |         0.138 |
| Developed, Medium Intensity  |       20 |               0.545 |                   0.513 |   0.323 |       0.55  |      0.464 |          0.368 |              0.449 |                  0.368 |           0.19  |            0.154 |          0.261 |       0.312 |           0.529 |         0.16  |         0.275 |
| Developed, Open Space        |       40 |               0.568 |                   0.424 |   0.182 |       0.289 |      0.041 |          0.217 |              0.113 |                  0.275 |           0.163 |            0.158 |          0.129 |       0.37  |           0.371 |         0.033 |         0.094 |
| Emergent Herbaceous Wetlands |       31 |               0.618 |                   0.49  |   0.192 |       0.157 |      0.258 |          0.237 |              0.243 |                  0.214 |           0.062 |            0.185 |          0.12  |       0.549 |           0.458 |         0.241 |         0.164 |
| Evergreen Forest             |       53 |               0.782 |                   0.707 |   0.569 |       0.557 |      0.468 |          0.495 |              0.547 |                  0.549 |           0.286 |            0.364 |          0.308 |       0.58  |           0.62  |         0.375 |         0.327 |
| Grassland/Herbaceous         |       57 |               0.696 |                   0.651 |   0.28  |       0.422 |      0.308 |          0.439 |              0.429 |                  0.397 |           0.278 |            0.393 |          0.374 |       0.595 |           0.655 |         0.311 |         0.267 |
| Mixed Forest                 |       27 |               0.304 |                   0.381 |   0.476 |       0.429 |      0.255 |          0.293 |              0.286 |                  0.227 |           0.171 |            0.1   |          0.053 |       0.367 |           0.304 |         0.188 |         0.261 |
| Open Water                   |       19 |               0.757 |                   0.778 |   0.286 |       0.222 |      0.4   |          0.2   |              0.424 |                  0.364 |           0.176 |            0.087 |          0.053 |       0.595 |           0.513 |         0.077 |         0.133 |
| Pasture/Hay                  |       24 |               0.423 |                   0.364 |   0.185 |       0.157 |      0.127 |          0.182 |              0.129 |                  0.246 |           0.035 |            0.062 |          0.182 |       0.356 |           0.415 |         0.114 |         0.07  |
| Shrub/Scrub                  |       46 |               0.575 |                   0.543 |   0.422 |       0.435 |      0.171 |          0.3   |              0.258 |                  0.286 |           0.265 |            0.295 |          0.264 |       0.577 |           0.479 |         0.276 |         0.349 |
| Woody Wetlands               |       18 |               0.545 |                   0.55  |   0.25  |       0.294 |      0.233 |          0.278 |              0.339 |                  0.195 |           0.103 |            0.308 |          0.213 |       0.421 |           0.316 |         0.206 |         0.255 |

## nlcd_level1

Per-target metric: **f1**; 8 targets.

| target             |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-------------------|---------:|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Barren             |        8 |               0.353 |                   0.357 |   0     |       0     |      0.051 |          0     |              0.08  |                  0     |           0     |            0     |          0.057 |       0.5   |           0.4   |         0     |         0     |
| Developed          |       90 |               0.849 |                   0.814 |   0.506 |       0.514 |      0.548 |          0.479 |              0.583 |                  0.534 |           0.37  |            0.452 |          0.311 |       0.718 |           0.739 |         0.224 |         0.269 |
| Forest             |      109 |               0.79  |                   0.804 |   0.732 |       0.718 |      0.769 |          0.708 |              0.755 |                  0.695 |           0.383 |            0.463 |          0.4   |       0.641 |           0.731 |         0.356 |         0.392 |
| Herbaceous         |       57 |               0.684 |                   0.614 |   0.308 |       0.44  |      0.393 |          0.456 |              0.463 |                  0.414 |           0.278 |            0.364 |          0.32  |       0.61  |           0.621 |         0.431 |         0.357 |
| Planted/Cultivated |       70 |               0.841 |                   0.752 |   0.522 |       0.526 |      0.528 |          0.607 |              0.621 |                  0.613 |           0.366 |            0.389 |          0.435 |       0.77  |           0.75  |         0.42  |         0.425 |
| Shrubland          |       46 |               0.533 |                   0.549 |   0.426 |       0.468 |      0.308 |          0.293 |              0.384 |                  0.27  |           0.265 |            0.3   |          0.182 |       0.529 |           0.484 |         0.324 |         0.312 |
| Water              |       20 |               0.778 |                   0.778 |   0.273 |       0.19  |      0.421 |          0.19  |              0.421 |                  0.273 |           0.171 |            0.083 |          0.05  |       0.571 |           0.595 |         0.038 |         0.107 |
| Wetlands           |       49 |               0.706 |                   0.681 |   0.256 |       0.295 |      0.219 |          0.292 |              0.35  |                  0.286 |           0.272 |            0.247 |          0.349 |       0.561 |           0.644 |         0.379 |         0.327 |

## nlcd_forest

Per-target metric: **f1**; 2 targets.

| target     |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-----------|---------:|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Forest     |      109 |               0.851 |                   0.858 |   0.773 |       0.746 |      0.805 |          0.784 |              0.811 |                  0.763 |           0.376 |            0.206 |          0.484 |       0.676 |           0.718 |         0.53  |         0.509 |
| Non-forest |      322 |               0.946 |                   0.952 |   0.928 |       0.92  |      0.924 |          0.927 |              0.926 |                  0.925 |           0.815 |            0.851 |          0.796 |       0.898 |           0.912 |         0.752 |         0.77  |

## pnw_cms_species

Per-target metric: **f1**; 16 targets.

| target                   |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-------------------------|---------:|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Abies concolor           |        4 |               0.333 |                   0.267 |   0.333 |       0.231 |      0.235 |          0.133 |              0.333 |                  0.143 |           0.2   |            0.571 |          0     |       0.333 |           0.286 |         0.048 |         0.148 |
| Abies grandis            |       26 |               0.075 |                   0.204 |   0.1   |       0.05  |      0.323 |          0.361 |              0.327 |                  0.379 |           0.048 |            0.171 |          0.383 |       0.049 |           0.098 |         0.048 |         0.062 |
| Abies lasiocarpa         |        2 |               0     |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Acer macrophyllum        |        7 |               0.24  |                   0.417 |   0     |       0.231 |      0.263 |          0.17  |              0.231 |                  0.167 |           0.087 |            0     |          0.08  |       0.08  |           0.171 |         0.085 |         0.085 |
| Alnus rubra              |        8 |               0.267 |                   0.214 |   0.37  |       0.32  |      0     |          0.086 |              0.108 |                  0.11  |           0     |            0     |          0.087 |       0.167 |           0.128 |         0     |         0     |
| Chamaecyparis lawsoniana |        2 |               0     |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0     |       0.222 |           0     |         0     |         0     |
| Juniperus occidentalis   |       27 |               0.812 |                   0.833 |   0.792 |       0.836 |      0.6   |          0.816 |              0.787 |                  0.769 |           0.857 |            0.108 |          0.769 |       0.877 |           0.881 |         0.071 |         0.851 |
| Larix occidentalis       |        3 |               0.286 |                   0.5   |   0     |       0     |      0.143 |          0     |              0.133 |                  0     |           0     |            0.333 |          0     |       0     |           0     |         0     |         0     |
| Lithocarpus densiflorus  |        9 |               0     |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0     |       0     |           0     |         0.217 |         0.231 |
| Picea engelmannii        |        4 |               0.25  |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0.154 |       0.5   |           0     |         0.061 |         0     |
| Pinus contorta           |       15 |               0.381 |                   0.476 |   0.435 |       0.143 |      0.222 |          0.353 |              0.24  |                  0.367 |           0.333 |            0     |          0.2   |       0.19  |           0.267 |         0     |         0.143 |
| Pinus ponderosa          |       64 |               0.667 |                   0.649 |   0.565 |       0.495 |      0.636 |          0.444 |              0.585 |                  0.458 |           0.617 |            0.614 |          0.305 |       0.623 |           0.61  |         0     |         0.061 |
| Pseudotsuga menziesii    |      259 |               0.67  |                   0.616 |   0.818 |       0.766 |      0.412 |          0.474 |              0.414 |                  0.486 |           0.735 |            0.811 |          0.129 |       0.718 |           0.604 |         0     |         0     |
| Thuja plicata            |       22 |               0.182 |                   0.114 |   0.069 |       0.093 |      0.14  |          0.071 |              0.148 |                  0.087 |           0     |            0     |          0.032 |       0     |           0.075 |         0     |         0     |
| Tsuga heterophylla       |       14 |               0.151 |                   0.237 |   0.261 |       0.133 |      0.077 |          0.091 |              0.182 |                  0.151 |           0.105 |            0     |          0.114 |       0.057 |           0.115 |         0.115 |         0     |
| Umbellularia californica |        3 |               0     |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |

## lfrdb_ecosys

Per-target metric: **f1**; 112 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         112 |  0.167 |     0 |     0 |    0.071 | 0.304 | 0.463 |                 50 |                 0.231 |
| alphaearth_center+loc |         112 |  0.2   |     0 |     0 |    0.117 | 0.302 | 0.616 |                 50 |                 0.245 |
| forpt                 |         109 |  0.078 |     0 |     0 |    0     | 0.125 | 0.267 |                 45 |                 0.125 |
| forpt+loc             |         109 |  0.136 |     0 |     0 |    0     | 0.213 | 0.46  |                 45 |                 0.153 |
| lidr_std              |         109 |  0.03  |     0 |     0 |    0     | 0.012 | 0.101 |                 45 |                 0.056 |
| lidr_std+loc          |         109 |  0.113 |     0 |     0 |    0     | 0.182 | 0.4   |                 45 |                 0.141 |
| lidr_std_terrain      |         109 |  0.053 |     0 |     0 |    0     | 0.069 | 0.188 |                 45 |                 0.095 |
| lidr_std_terrain+loc  |         109 |  0.121 |     0 |     0 |    0     | 0.211 | 0.417 |                 45 |                 0.164 |
| location_knn1         |         112 |  0.087 |     0 |     0 |    0     | 0.102 | 0.333 |                 50 |                 0.098 |
| location_knn10        |         112 |  0.069 |     0 |     0 |    0     | 0.042 | 0.285 |                 50 |                 0.122 |
| location_rff          |         112 |  0.053 |     0 |     0 |    0     | 0.041 | 0.198 |                 50 |                 0.055 |
| naip_clay             |          96 |  0.105 |     0 |     0 |    0     | 0.14  | 0.362 |                 50 |                 0.154 |
| naip_clay+loc         |          96 |  0.102 |     0 |     0 |    0     | 0.148 | 0.364 |                 50 |                 0.154 |
| satclip_l10           |         112 |  0.033 |     0 |     0 |    0     | 0     | 0.119 |                 50 |                 0.03  |
| satclip_l40           |         112 |  0.045 |     0 |     0 |    0     | 0     | 0.166 |                 50 |                 0.051 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                                    | lowest                                                                                                                                                                                                                 |
|:----------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Temperate Pacific Tidal Salt and Brackish Marsh 0.71 (64); Southeastern Ruderal Grassland & Shrubland 0.67 (87); California Coastal Redwood Forest 0.64 (89)                               | California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (89); Great Basin & Intermountain Introduced Annual and Biennial Forbland 0.00 (13) |
| alphaearth_center+loc | Temperate Pacific Tidal Salt and Brackish Marsh 0.78 (64); Ozark-Ouachita Shortleaf Pine-Oak Forest and Woodland 0.74 (13); Southeastern Ruderal Grassland & Shrubland 0.67 (87)           | California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (89); Great Basin & Intermountain Introduced Annual and Biennial Forbland 0.00 (13) |
| forpt                 | California Coastal Redwood Forest 0.47 (86); Central Interior Highlands Calcareous Glade and Barrens 0.37 (24); Ozark-Ouachita Dry-Mesic Oak Forest 0.31 (68)                              | California Annual Grassland 0.00 (12); California Northern Coastal Grassland 0.00 (11); Inter-Mountain Basins Montane Sagebrush Steppe 0.00 (40)                                                                       |
| forpt+loc             | California Coastal Redwood Forest 0.49 (86); Southern Atlantic Coastal Plain Maritime Forest 0.48 (16); North-Central Interior Dry-Mesic Oak Forest and Woodland 0.47 (35)                 | California Northern Coastal Grassland 0.00 (11); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (88); Inter-Mountain Basins Montane Sagebrush Steppe 0.00 (40)                                                     |
| lidr_std              | California Coastal Redwood Forest 0.46 (86); Laurentian-Acadian Northern Hardwood Forest 0.27 (36); North Pacific Oak Woodland 0.25 (14)                                                   | California Annual Grassland 0.00 (12); California Mesic Chaparral 0.00 (36); California Ruderal Grassland, Meadow & Scrub 0.00 (91)                                                                                    |
| lidr_std+loc          | Southeastern Ruderal Grassland & Shrubland 0.63 (65); Ozark-Ouachita Shortleaf Pine-Oak Forest and Woodland 0.55 (13); California Coastal Redwood Forest 0.48 (86)                         | California Northern Coastal Grassland 0.00 (11); California Ruderal Grassland, Meadow & Scrub 0.00 (91); Inter-Mountain Basins Montane Sagebrush Steppe 0.00 (40)                                                      |
| lidr_std_terrain      | California Coastal Redwood Forest 0.46 (86); Ozark-Ouachita Shortleaf Pine-Oak Forest and Woodland 0.40 (13); Laurentian-Acadian Northern Hardwood Forest 0.31 (36)                        | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Ruderal Grassland, Meadow & Scrub 0.00 (91)                                                              |
| lidr_std_terrain+loc  | Southeastern Ruderal Grassland & Shrubland 0.66 (65); Ozark-Ouachita Shortleaf Pine-Oak Forest and Woodland 0.52 (13); California Coastal Redwood Forest 0.51 (86)                         | California Northern Coastal Grassland 0.00 (11); California Ruderal Grassland, Meadow & Scrub 0.00 (91); Inter-Mountain Basins Montane Sagebrush Steppe 0.00 (40)                                                      |
| location_knn1         | Ozark-Ouachita Dry-Mesic Oak Forest 0.54 (68); Southern Atlantic Coastal Plain Maritime Forest 0.50 (16); Temperate Pacific Tidal Salt and Brackish Marsh 0.45 (64)                        | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Mesic Chaparral 0.00 (41)                                                                                |
| location_knn10        | Temperate Pacific Tidal Salt and Brackish Marsh 0.81 (64); Southern California Coastal Scrub 0.57 (163); Ozark-Ouachita Dry-Mesic Oak Forest 0.50 (68)                                     | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Maritime Chaparral 0.00 (10)                                                                             |
| location_rff          | Temperate Pacific Tidal Salt and Brackish Marsh 0.49 (64); Southeastern Ruderal Grassland & Shrubland 0.35 (87); Atlantic Coastal Plain Streamhead Seepage Swamp-Pocosin-Baygall 0.29 (12) | California Annual Grassland 0.00 (12); California Mesic Chaparral 0.00 (41); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10)                                                            |
| naip_clay             | Temperate Pacific Tidal Salt and Brackish Marsh 0.75 (64); Southeastern Ruderal Grassland & Shrubland 0.57 (87); Ozark-Ouachita Dry-Mesic Oak Forest 0.54 (68)                             | California Annual Grassland 0.00 (12); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (89)                                         |
| naip_clay+loc         | Ozark-Ouachita Dry-Mesic Oak Forest 0.54 (68); California Coastal Redwood Forest 0.53 (89); Southeastern Ruderal Grassland & Shrubland 0.52 (87)                                           | California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); Great Basin & Intermountain Introduced Annual and Biennial Forbland 0.00 (13); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (89) |
| satclip_l10           | Southern Atlantic Coastal Plain Maritime Forest 0.33 (16); Southern California Dry-Mesic Chaparral 0.27 (52); Laurentian-Acadian Northern Pine-(Oak) Forest 0.17 (37)                      | Atlantic Coastal Plain Streamhead Seepage Swamp-Pocosin-Baygall 0.00 (12); California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40)                                           |
| satclip_l40           | Southern Piedmont Dry Oak-(Pine) Forest 0.68 (228); Southeastern Ruderal Grassland & Shrubland 0.32 (87); Laurentian-Acadian Alkaline Conifer-Hardwood Swamp 0.29 (14)                     | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10)                                      |

## lfrdb_nvc_group

Per-target metric: **f1**; 114 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         114 |  0.148 |     0 |     0 |    0.063 | 0.221 | 0.401 |                 56 |                 0.192 |
| alphaearth_center+loc |         114 |  0.154 |     0 |     0 |    0.042 | 0.286 | 0.4   |                 56 |                 0.199 |
| forpt                 |         111 |  0.08  |     0 |     0 |    0     | 0.131 | 0.233 |                 49 |                 0.113 |
| forpt+loc             |         111 |  0.119 |     0 |     0 |    0     | 0.219 | 0.364 |                 49 |                 0.146 |
| lidr_std              |         111 |  0.027 |     0 |     0 |    0     | 0     | 0.092 |                 49 |                 0.042 |
| lidr_std+loc          |         111 |  0.112 |     0 |     0 |    0     | 0.154 | 0.4   |                 49 |                 0.114 |
| lidr_std_terrain      |         111 |  0.042 |     0 |     0 |    0     | 0.048 | 0.148 |                 49 |                 0.062 |
| lidr_std_terrain+loc  |         111 |  0.126 |     0 |     0 |    0     | 0.207 | 0.433 |                 49 |                 0.132 |
| location_knn1         |         114 |  0.095 |     0 |     0 |    0     | 0.147 | 0.344 |                 56 |                 0.083 |
| location_knn10        |         114 |  0.06  |     0 |     0 |    0     | 0.033 | 0.239 |                 56 |                 0.08  |
| location_rff          |         114 |  0.063 |     0 |     0 |    0     | 0.047 | 0.202 |                 56 |                 0.068 |
| naip_clay             |         100 |  0.097 |     0 |     0 |    0     | 0.147 | 0.325 |                 56 |                 0.121 |
| naip_clay+loc         |         100 |  0.101 |     0 |     0 |    0     | 0.167 | 0.318 |                 56 |                 0.144 |
| satclip_l10           |         114 |  0.042 |     0 |     0 |    0     | 0     | 0.114 |                 56 |                 0.03  |
| satclip_l40           |         114 |  0.038 |     0 |     0 |    0     | 0     | 0.136 |                 56 |                 0.031 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                           | lowest                                                                                                                                                              |
|:----------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Temperate Pacific Tidal Salt & Brackish Marsh 0.75 (65); Southern Great Plains Tallgrass Prairie 0.69 (16); Southeastern Ruderal Grassland & Shrubland 0.62 (83)                  | California Broadleaf Forest & Woodland 0.00 (100); California Ruderal Scrub 0.00 (43); California North Coastal & Mesic Scrub 0.00 (48)                             |
| alphaearth_center+loc | Temperate Pacific Tidal Salt & Brackish Marsh 0.82 (65); Southeastern Ruderal Grassland & Shrubland 0.68 (83); California Coastal Redwood Forest 0.57 (80)                        | California Broadleaf Forest & Woodland 0.00 (100); Intermountain Mountain Big Sagebrush Shrubland & Steppe 0.00 (54); Intermountain Semi-Desert Grassland 0.00 (52) |
| forpt                 | California Coastal Redwood Forest 0.46 (79); Central & Southern California Coastal Sage Scrub 0.37 (145); Chinkapin Oak-Shumard Oak-Blue Ash Alkaline Forest 0.29 (49)            | Appalachian & Interior Mesic Forest 0.00 (28); Intermountain Shadscale - Saltbush Scrub 0.00 (69); Mesic Longleaf Pine Flatwoods-Spodosol Woodland 0.00 (11)        |
| forpt+loc             | Southeastern Ruderal Grassland & Shrubland 0.52 (65); California Coastal Redwood Forest 0.51 (79); Live Oak - Hickory - Palmetto Forest 0.46 (16)                                 | Appalachian Oak / Chestnut Forest 0.00 (54); California Annual Grassland 0.00 (12); California Maritime Chaparral 0.00 (12)                                         |
| lidr_std              | California Coastal Redwood Forest 0.42 (79); Cascadian Oregon White Oak - Conifer Forest & Woodland 0.31 (27); Northern & Central Native Ruderal Flooded & Swamp Forest 0.21 (18) | Appalachian & Interior Mesic Forest 0.00 (28); California Conifer Forest & Woodland 0.00 (37); California Mesic & Pre-montane Chaparral 0.00 (36)                   |
| lidr_std+loc          | California Coastal Redwood Forest 0.57 (79); Southeastern Ruderal Grassland & Shrubland 0.56 (65); Laurentian & Acadian Hardwood Forest 0.49 (38)                                 | Appalachian Oak / Chestnut Forest 0.00 (54); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                               |
| lidr_std_terrain      | California Coastal Redwood Forest 0.46 (79); Cascadian Oregon White Oak - Conifer Forest & Woodland 0.30 (27); Northern & Central Native Ruderal Flooded & Swamp Forest 0.26 (18) | Appalachian & Interior Mesic Forest 0.00 (28); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                             |
| lidr_std_terrain+loc  | Southeastern Ruderal Grassland & Shrubland 0.64 (65); California Coastal Redwood Forest 0.55 (79); Laurentian & Acadian Hardwood Forest 0.46 (38)                                 | Appalachian Oak / Chestnut Forest 0.00 (54); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                               |
| location_knn1         | Temperate Pacific Tidal Salt & Brackish Marsh 0.47 (65); Central & Southern California Coastal Sage Scrub 0.38 (159); Live Oak - Hickory - Palmetto Forest 0.36 (16)              | California Annual Grassland 0.00 (12); California Mesic & Pre-montane Chaparral 0.00 (41); California Native Perennial Grassland 0.00 (16)                          |
| location_knn10        | Temperate Pacific Tidal Salt & Brackish Marsh 0.81 (65); Live Oak - Hickory - Palmetto Forest 0.37 (16); California Xeric Chaparral 0.33 (117)                                    | California Annual Grassland 0.00 (12); California Mesic & Pre-montane Chaparral 0.00 (41); California Maritime Chaparral 0.00 (14)                                  |
| location_rff          | Temperate Pacific Tidal Salt & Brackish Marsh 0.59 (65); Southern Great Plains Tallgrass Prairie 0.52 (16); North-Central Oak - Hickory Forest & Woodland 0.43 (31)               | Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                               |
| naip_clay             | Temperate Pacific Tidal Salt & Brackish Marsh 0.76 (65); Live Oak - Hickory - Palmetto Forest 0.52 (16); Southeastern Ruderal Grassland & Shrubland 0.51 (83)                     | Appalachian & Interior Mesic Forest 0.00 (28); Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12)                                   |
| naip_clay+loc         | Temperate Pacific Tidal Salt & Brackish Marsh 0.79 (65); Southeastern Ruderal Grassland & Shrubland 0.54 (83); California Coastal Redwood Forest 0.49 (80)                        | Appalachian & Interior Mesic Forest 0.00 (28); California Annual Grassland 0.00 (12); Intermountain Semi-Desert Grassland 0.00 (52)                                 |
| satclip_l10           | Southern Great Plains Tallgrass Prairie 0.52 (16); Mesic Longleaf Pine Flatwoods-Spodosol Woodland 0.37 (11); Laurentian & Acadian Pine - Oak Forest & Woodland 0.20 (42)         | Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                               |
| satclip_l40           | Mesic Longleaf Pine Flatwoods-Spodosol Woodland 0.33 (11); Laurentian-Acadian-Allegheny Alkaline Swamp 0.28 (14); Southeastern Ruderal Grassland & Shrubland 0.24 (83)            | Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                               |

## nps_vmi_macrogroup

Per-target metric: **f1**; 57 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          57 |  0.281 |     0 | 0.071 |    0.231 | 0.444 | 0.624 |                 39 |                 0.321 |
| alphaearth_center+loc |          57 |  0.302 |     0 | 0.087 |    0.281 | 0.5   | 0.667 |                 39 |                 0.336 |
| forpt                 |          55 |  0.161 |     0 | 0     |    0.127 | 0.238 | 0.395 |                 39 |                 0.204 |
| forpt+loc             |          55 |  0.243 |     0 | 0     |    0.195 | 0.367 | 0.58  |                 39 |                 0.292 |
| lidr_std              |          55 |  0.075 |     0 | 0     |    0.033 | 0.098 | 0.193 |                 39 |                 0.092 |
| lidr_std+loc          |          55 |  0.199 |     0 | 0     |    0.128 | 0.301 | 0.536 |                 39 |                 0.241 |
| lidr_std_terrain      |          55 |  0.154 |     0 | 0.017 |    0.114 | 0.215 | 0.35  |                 39 |                 0.176 |
| lidr_std_terrain+loc  |          55 |  0.249 |     0 | 0.048 |    0.23  | 0.36  | 0.536 |                 39 |                 0.279 |
| location_knn1         |          57 |  0.191 |     0 | 0     |    0.047 | 0.25  | 0.498 |                 39 |                 0.216 |
| location_knn10        |          57 |  0.14  |     0 | 0     |    0     | 0.204 | 0.44  |                 39 |                 0.189 |
| location_rff          |          57 |  0.127 |     0 | 0     |    0     | 0.165 | 0.355 |                 39 |                 0.157 |
| naip_clay             |          57 |  0.222 |     0 | 0     |    0.161 | 0.434 | 0.54  |                 39 |                 0.251 |
| naip_clay+loc         |          57 |  0.225 |     0 | 0     |    0.16  | 0.352 | 0.542 |                 39 |                 0.259 |
| satclip_l10           |          57 |  0.073 |     0 | 0     |    0     | 0.1   | 0.237 |                 39 |                 0.072 |
| satclip_l40           |          57 |  0.094 |     0 | 0     |    0     | 0.14  | 0.335 |                 39 |                 0.101 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                             | lowest                                                                                                                                                                                        |
|:----------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Madrean Foothills Evergreen Woodland 0.91 (58); Chihuahuan Semi-desert Grassland 0.89 (51); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.80 (17)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (31); Central Midwest Oak Forest, Woodland & Savanna 0.00 (30)                              |
| alphaearth_center+loc | Madrean Foothills Evergreen Woodland 0.93 (58); Chihuahuan Semi-desert Grassland 0.90 (51); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.73 (17)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Oak Forest, Woodland & Savanna 0.00 (30); Central Midwest Mesic Forest 0.00 (49)                                    |
| forpt                 | Madrean Foothills Evergreen Woodland 0.60 (53); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.59 (17); Southeastern Coastal Plain Evergreen Oak Forest 0.54 (257)  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (26); Central Midwest Oak Forest, Woodland & Savanna 0.00 (17)                              |
| forpt+loc             | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.91 (17); Madrean Foothills Evergreen Woodland 0.89 (53); Chihuahuan Semi-desert Grassland 0.76 (47)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (26); Central Midwest Oak Forest, Woodland & Savanna 0.00 (17)                              |
| lidr_std              | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.40 (17); Eastern North American Ruderal Flooded Forest & Swamp 0.33 (15); Chihuahuan Semi-desert Grassland 0.30 (47) | Central Midwest Oak Forest, Woodland & Savanna 0.00 (17); Eastern Ruderal Grassland & Shrubland 0.00 (54); Eastern North American-Great Plains Shallow Water Wetland 0.00 (10)                |
| lidr_std+loc          | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Chihuahuan Semi-desert Grassland 0.85 (47); Madrean Foothills Evergreen Woodland 0.81 (53)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Oak Forest, Woodland & Savanna 0.00 (17); Central Midwest Mesic Forest 0.00 (41)                                    |
| lidr_std_terrain      | Madrean Foothills Evergreen Woodland 0.88 (53); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.67 (17); Great Plains Floodplain Forest 0.43 (104)                   | Central Midwest Oak Forest, Woodland & Savanna 0.00 (17); Eastern North American Marsh, Wet Meadow & Shrubland 0.00 (28); Eastern North American-Great Plains Shallow Water Wetland 0.00 (10) |
| lidr_std_terrain+loc  | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Madrean Foothills Evergreen Woodland 0.91 (53); Chihuahuan Semi-desert Grassland 0.84 (47)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Oak Forest, Woodland & Savanna 0.00 (17); Central Midwest Mesic Forest 0.00 (41)                                    |
| location_knn1         | Madrean Foothills Evergreen Woodland 0.96 (58); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Chihuahuan Semi-desert Grassland 0.90 (51)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (31); Central Midwest Mesic Forest 0.00 (49)                                                |
| location_knn10        | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Chihuahuan Semi-desert Grassland 0.81 (51); Madrean Foothills Evergreen Woodland 0.78 (58)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Oak Forest, Woodland & Savanna 0.00 (30); Central Midwest Mesic Forest 0.00 (49)                                    |
| location_rff          | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Madrean Foothills Evergreen Woodland 0.73 (58); Chihuahuan Semi-desert Grassland 0.65 (51)                  | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Interior Oak - Pine Forest & Woodland 0.00 (64); Central Midwest Mesic Forest 0.00 (49)                                     |
| naip_clay             | Madrean Foothills Evergreen Woodland 0.87 (58); Chihuahuan Semi-desert Grassland 0.78 (51); Longleaf Pine Woodland 0.55 (155)                                                       | Central Midwest Mesic Forest 0.00 (49); Central Lowlands Tallgrass Prairie 0.00 (31); Eastern North American-Great Plains Shallow Water Wetland 0.00 (11)                                     |
| naip_clay+loc         | Madrean Foothills Evergreen Woodland 0.91 (58); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.87 (17); Chihuahuan Semi-desert Grassland 0.85 (51)                  | Central Midwest Mesic Forest 0.00 (49); Central Lowlands Tallgrass Prairie 0.00 (31); Eastern North American-Great Plains Shallow Water Wetland 0.00 (11)                                     |
| satclip_l10           | Southeastern Coastal Plain Evergreen Oak Forest 0.58 (257); Madrean Foothills Evergreen Woodland 0.48 (58); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.35 (17)  | Atlantic-Gulf Coastal Plain Wet Prairie & Freshwater Marsh 0.00 (138); Central Hardwood Floodplain Forest 0.00 (46); Central Interior Oak - Pine Forest & Woodland 0.00 (64)                  |
| satclip_l40           | Southeastern Coastal Plain Evergreen Oak Forest 0.51 (257); Madrean Foothills Evergreen Woodland 0.48 (58); Southeastern North American Ruderal Forest 0.48 (114)                   | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Atlantic-Gulf Coastal Plain Wet Prairie & Freshwater Marsh 0.00 (138); Central Hardwood Floodplain Forest 0.00 (46)                 |

## nps_vmi_group

Per-target metric: **f1**; 96 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          96 |  0.256 |     0 |     0 |    0.203 | 0.413 | 0.594 |                 52 |                 0.316 |
| alphaearth_center+loc |          96 |  0.24  |     0 |     0 |    0.172 | 0.395 | 0.62  |                 52 |                 0.329 |
| forpt                 |          94 |  0.119 |     0 |     0 |    0.058 | 0.195 | 0.304 |                 51 |                 0.153 |
| forpt+loc             |          94 |  0.172 |     0 |     0 |    0.079 | 0.282 | 0.491 |                 51 |                 0.255 |
| lidr_std              |          94 |  0.067 |     0 |     0 |    0     | 0.083 | 0.177 |                 51 |                 0.082 |
| lidr_std+loc          |          94 |  0.161 |     0 |     0 |    0.052 | 0.269 | 0.457 |                 51 |                 0.211 |
| lidr_std_terrain      |          94 |  0.107 |     0 |     0 |    0.035 | 0.163 | 0.249 |                 51 |                 0.137 |
| lidr_std_terrain+loc  |          94 |  0.181 |     0 |     0 |    0.108 | 0.299 | 0.486 |                 51 |                 0.236 |
| location_knn1         |          96 |  0.128 |     0 |     0 |    0     | 0.189 | 0.405 |                 52 |                 0.161 |
| location_knn10        |          96 |  0.106 |     0 |     0 |    0     | 0.172 | 0.429 |                 52 |                 0.166 |
| location_rff          |          96 |  0.072 |     0 |     0 |    0     | 0.049 | 0.273 |                 52 |                 0.118 |
| naip_clay             |          96 |  0.184 |     0 |     0 |    0.114 | 0.256 | 0.48  |                 52 |                 0.23  |
| naip_clay+loc         |          96 |  0.186 |     0 |     0 |    0.132 | 0.286 | 0.453 |                 52 |                 0.243 |
| satclip_l10           |          96 |  0.044 |     0 |     0 |    0     | 0     | 0.181 |                 52 |                 0.054 |
| satclip_l40           |          96 |  0.047 |     0 |     0 |    0     | 0     | 0.208 |                 52 |                 0.069 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                   | lowest                                                                                                                                                                     |
|:----------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Chihuahuan Semi-desert Lowland Grassland 0.93 (15); Madrean Pinyon - Juniper Woodland 0.89 (47); Chihuahuan Desert Foothill-Piedmont Grassland 0.85 (19)                  | Central Tallgrass Prairie 0.00 (31); North Atlantic Salt Marsh 0.00 (12); Midwest Woodland & Savanna 0.00 (28)                                                             |
| alphaearth_center+loc | Chihuahuan Semi-desert Lowland Grassland 0.97 (15); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.94 (17); Madrean Pinyon - Juniper Woodland 0.90 (47)               | Central Tallgrass Prairie 0.00 (31); Midwest Woodland & Savanna 0.00 (28); North-Central Beech - Maple - Basswood Forest 0.00 (49)                                         |
| forpt                 | Warm Desert Riparian Low Bosque & Shrubland 0.60 (17); Madrean Pinyon - Juniper Woodland 0.49 (44); Great Plains Cottonwood - Willow Floodplain Forest 0.47 (104)         | Chihuahuan Semi-desert Lowland Grassland 0.00 (15); Central Tallgrass Prairie 0.00 (26); Eastern Freshwater Marsh 0.00 (11)                                                |
| forpt+loc             | Warm Desert Riparian Low Bosque & Shrubland 0.91 (17); Madrean Pinyon - Juniper Woodland 0.81 (44); Chihuahuan Semi-desert Lowland Grassland 0.75 (15)                    | Central Tallgrass Prairie 0.00 (26); Eastern Freshwater Aquatic Vegetation 0.00 (10); Midwest Woodland & Savanna 0.00 (15)                                                 |
| lidr_std              | Madrean Pinyon - Juniper Woodland 0.56 (44); Warm Desert Riparian Low Bosque & Shrubland 0.52 (17); Eastern Ruderal Flooded Forest & Swamp 0.42 (15)                      | Central Appalachian-Northeast Oak Forest & Woodland 0.00 (19); Eastern Freshwater Aquatic Vegetation 0.00 (10); Eastern Freshwater Marsh 0.00 (11)                         |
| lidr_std+loc          | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Madrean Pinyon - Juniper Woodland 0.84 (44); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.74 (15)            | Central Tallgrass Prairie 0.00 (26); Eastern Freshwater Aquatic Vegetation 0.00 (10); Great Plains Bur Oak Forest & Woodland 0.00 (11)                                     |
| lidr_std_terrain      | Madrean Pinyon - Juniper Woodland 0.88 (44); Warm Desert Riparian Low Bosque & Shrubland 0.80 (17); Chihuahuan Desert Foothill-Piedmont Grassland 0.74 (17)               | Eastern Freshwater Marsh 0.00 (11); Eastern Riverine Sand-Gravel Bar 0.00 (31); Eastern Freshwater Aquatic Vegetation 0.00 (10)                                            |
| lidr_std_terrain+loc  | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Madrean Pinyon - Juniper Woodland 0.85 (44); Chihuahuan Desert Foothill-Piedmont Grassland 0.76 (17)               | Central Tallgrass Prairie 0.00 (26); Eastern Freshwater Aquatic Vegetation 0.00 (10); Midwest Woodland & Savanna 0.00 (15)                                                 |
| location_knn1         | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Madrean Pinyon - Juniper Woodland 0.85 (47); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.79 (17)            | Chihuahuan Semi-desert Lowland Grassland 0.00 (15); Central Tallgrass Prairie 0.00 (31); Eastern Riverine Sand-Gravel Bar 0.00 (36)                                        |
| location_knn10        | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.89 (17); Madrean Pinyon - Juniper Woodland 0.69 (47)            | Chihuahuan Semi-desert Lowland Grassland 0.00 (15); Central Tallgrass Prairie 0.00 (31); Eastern Ruderal Wet Meadow & Marsh 0.00 (33)                                      |
| location_rff          | Chihuahuan Gypsophilous Grassland & Desert Scrub 0.89 (17); Madrean Pinyon - Juniper Woodland 0.81 (47); Warm Desert Riparian Low Bosque & Shrubland 0.58 (17)            | Atlantic & Gulf Coastal Interdunal Swale 0.00 (135); Central Appalachian-Northeast Oak Forest & Woodland 0.00 (21); Central Tallgrass Prairie 0.00 (31)                    |
| naip_clay             | Madrean Pinyon - Juniper Woodland 0.90 (47); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.88 (17); Chihuahuan Desert Foothill-Piedmont Grassland 0.77 (19)          | Eastern Freshwater Aquatic Vegetation 0.00 (11); North-Central Beech - Maple - Basswood Forest 0.00 (49); Midwest Wet Prairie, Wet Meadow & Shrub Swamp 0.00 (16)          |
| naip_clay+loc         | Chihuahuan Gypsophilous Grassland & Desert Scrub 0.94 (17); Madrean Pinyon - Juniper Woodland 0.85 (47); Warm Desert Riparian Low Bosque & Shrubland 0.83 (17)            | Central Tallgrass Prairie 0.00 (31); Eastern Freshwater Aquatic Vegetation 0.00 (11); Midwest Wet Prairie, Wet Meadow & Shrub Swamp 0.00 (16)                              |
| satclip_l10           | Madrean Encinal 0.61 (11); Warm Desert Riparian Low Bosque & Shrubland 0.56 (17); Chihuahuan Desert Foothill-Piedmont Grassland 0.32 (19)                                 | Atlantic & Gulf Coastal Interdunal Swale 0.00 (135); Central Appalachian-Northeast Oak Forest & Woodland 0.00 (21); Central Interior-Northeast Floodplain Forest 0.00 (27) |
| satclip_l40           | Warm Desert Riparian Low Bosque & Shrubland 0.58 (17); South Atlantic & Gulf Coastal Dune Grassland & Strand 0.48 (52); Bald-cypress - Tupelo Floodplain Forest 0.33 (32) | Atlantic & Gulf Coastal Interdunal Swale 0.00 (135); Central Appalachian-Northeast Oak Forest & Woodland 0.00 (21); Central Interior-Northeast Floodplain Forest 0.00 (27) |

## vegbench_formation

Per-target metric: **f1**; 16 targets.

| target                                                 |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-------------------------------------------------------|---------:|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Alpine Scrub, Forb Meadow, and Grassland               |        1 |               0     |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Benthic Macroalgae Saltwater Vegetation                |        1 |               0     |                   0     |   0     |       0     |      0     |          0     |              0     |                  0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Cool Semi-Desert Scrub and Grassland                   |      275 |               0.55  |                   0.596 |   0.299 |       0.52  |      0.007 |          0.513 |              0.402 |                  0.504 |           0.284 |            0.313 |          0.426 |       0.522 |           0.541 |         0.389 |         0.396 |
| Cool Temperate Forest                                  |      450 |               0.587 |                   0.602 |   0.579 |       0.573 |      0.25  |          0.316 |              0.406 |                  0.455 |           0.293 |            0.355 |          0.013 |       0.515 |           0.529 |         0     |         0     |
| Freshwater Aquatic Vegetation                          |        4 |               0.129 |                   0.125 |   0     |       0     |      0.01  |          0.111 |              0.007 |                  0.08  |           0     |            0     |          0.1   |       0.16  |           0.2   |         0     |         0.009 |
| Mediterranean Cliff, Scree, and Rock Vegetation        |        8 |               0.084 |                   0.032 |   0.01  |       0     |      0     |          0     |              0.017 |                  0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Mediterranean Grassland and Forb Meadow                |      132 |               0.484 |                   0.565 |   0.225 |       0.369 |      0.069 |          0.23  |              0.065 |                  0.254 |           0.129 |            0.099 |          0.074 |       0.216 |           0.351 |         0     |         0.012 |
| Mediterranean Scrub                                    |      536 |               0.55  |                   0.534 |   0.52  |       0.559 |      0.304 |          0.301 |              0.388 |                  0.38  |           0.386 |            0.469 |          0.087 |       0.487 |           0.467 |         0.456 |         0.048 |
| Temperate Flooded and Swamp Forest                     |      393 |               0.577 |                   0.6   |   0.481 |       0.418 |      0.198 |          0.23  |              0.303 |                  0.447 |           0.28  |            0.22  |          0.194 |       0.41  |           0.425 |         0     |         0.09  |
| Temperate Grassland, Meadow, and Shrubland             |      310 |               0.247 |                   0.304 |   0.125 |       0.164 |      0.026 |          0.048 |              0.04  |                  0.05  |           0.202 |            0.274 |          0.036 |       0.362 |           0.332 |         0     |         0     |
| Temperate and Boreal Bog and Fen                       |        6 |               0.02  |                   0.054 |   0.014 |       0.034 |      0     |          0.017 |              0     |                  0.013 |           0     |            0     |          0.018 |       0     |           0     |         0.008 |         0.019 |
| Temperate and Boreal Freshwater Marsh                  |      132 |               0.25  |                   0.402 |   0.164 |       0.186 |      0.054 |          0.118 |              0.097 |                  0.144 |           0.131 |            0.125 |          0.079 |       0.211 |           0.205 |         0.012 |         0.206 |
| Temperate and Boreal Salt Marsh                        |       53 |               0.373 |                   0.306 |   0.2   |       0.112 |      0.098 |          0.078 |              0.113 |                  0.222 |           0.046 |            0.05  |          0.023 |       0.306 |           0.326 |         0.011 |         0.032 |
| Temperate and Boreal Scrub and Herb Coastal Vegetation |       82 |               0.393 |                   0.414 |   0.203 |       0.317 |      0.071 |          0.234 |              0.1   |                  0.268 |           0.143 |            0.342 |          0.224 |       0.342 |           0.349 |         0.214 |         0.231 |
| Warm Semi-Desert Scrub and Grassland                   |       74 |               0.359 |                   0.273 |   0.179 |       0.183 |      0.131 |          0.189 |              0.189 |                  0.168 |           0.059 |            0.168 |          0.115 |       0.378 |           0.361 |         0.195 |         0.147 |
| Warm Temperate Forest                                  |      820 |               0.516 |                   0.524 |   0.492 |       0.576 |      0.276 |          0.319 |              0.204 |                  0.327 |           0.421 |            0.4   |          0.065 |       0.496 |           0.486 |         0.005 |         0.132 |

## vegbench_division

Per-target metric: **f1**; 21 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          21 |  0.325 | 0.034 | 0.144 |    0.411 | 0.504 | 0.564 |                 16 |                 0.408 |
| alphaearth_center+loc |          21 |  0.331 | 0.035 | 0.145 |    0.37  | 0.526 | 0.578 |                 16 |                 0.419 |
| forpt                 |          21 |  0.212 | 0     | 0.083 |    0.199 | 0.299 | 0.444 |                 16 |                 0.276 |
| forpt+loc             |          21 |  0.245 | 0     | 0.068 |    0.234 | 0.411 | 0.544 |                 16 |                 0.32  |
| lidr_std              |          21 |  0.086 | 0     | 0     |    0.043 | 0.147 | 0.219 |                 16 |                 0.113 |
| lidr_std+loc          |          21 |  0.169 | 0     | 0.069 |    0.16  | 0.222 | 0.306 |                 16 |                 0.212 |
| lidr_std_terrain      |          21 |  0.148 | 0     | 0.02  |    0.119 | 0.233 | 0.359 |                 16 |                 0.192 |
| lidr_std_terrain+loc  |          21 |  0.213 | 0     | 0.057 |    0.199 | 0.346 | 0.439 |                 16 |                 0.271 |
| location_knn1         |          21 |  0.144 | 0     | 0     |    0.143 | 0.212 | 0.308 |                 16 |                 0.189 |
| location_knn10        |          21 |  0.169 | 0     | 0     |    0.157 | 0.329 | 0.383 |                 16 |                 0.221 |
| location_rff          |          21 |  0.115 | 0     | 0.023 |    0.076 | 0.153 | 0.269 |                 16 |                 0.142 |
| naip_clay             |          21 |  0.257 | 0     | 0.095 |    0.247 | 0.394 | 0.494 |                 16 |                 0.332 |
| naip_clay+loc         |          21 |  0.277 | 0     | 0.115 |    0.319 | 0.453 | 0.475 |                 16 |                 0.347 |
| satclip_l10           |          21 |  0.082 | 0     | 0     |    0     | 0.023 | 0.318 |                 16 |                 0.107 |
| satclip_l40           |          21 |  0.051 | 0     | 0     |    0     | 0.026 | 0.231 |                 16 |                 0.066 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                                                     | lowest                                                                                                                                                                                                          |
|:----------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Temperate and Boreal Pacific Coastal Salt Marsh 0.60 (20); Western North America Warm Temperate Flooded and Swamp Forest 0.58 (262); Western North America Cool Temperate Forest 0.56 (320)                 | North American Introduced Evergreen Broadleaf and Conifer Forest 0.09 (22); Western North American Interior Alkali-Saline Wetland 0.14 (33); Vancouverian and Rocky Mountain Grassland and Shrubland 0.22 (200) |
| alphaearth_center+loc | Western North American Cool Semi-Desert Scrub and Grassland 0.61 (275); Western North America Cool Temperate Forest 0.59 (320); California Grassland and Meadow 0.58 (132)                                  | North American Introduced Evergreen Broadleaf and Conifer Forest 0.13 (22); Western North American Interior Alkali-Saline Wetland 0.15 (33); Vancouverian and Rocky Mountain Grassland and Shrubland 0.25 (200) |
| forpt                 | Western North America Cool Temperate Forest 0.58 (304); California Scrub 0.49 (492); North American Intermountain Basins Scrub Woodland 0.44 (106)                                                          | Vancouverian and Rocky Mountain Grassland and Shrubland 0.08 (184); North American Introduced Evergreen Broadleaf and Conifer Forest 0.08 (21); Western North American Freshwater Marsh 0.13 (120)              |
| forpt+loc             | Western North America Cool Temperate Forest 0.56 (304); Madrean Forest and Woodland 0.56 (793); California Scrub 0.54 (492)                                                                                 | Vancouverian and Rocky Mountain Grassland and Shrubland 0.07 (184); North American Introduced Evergreen Broadleaf and Conifer Forest 0.09 (21); Western North American Interior Alkali-Saline Wetland 0.15 (31) |
| lidr_std              | California Scrub 0.31 (492); Western North America Cool Temperate Forest 0.28 (304); Madrean Forest and Woodland 0.22 (793)                                                                                 | Western North American Cool Semi-Desert Scrub and Grassland 0.00 (267); Vancouverian and Rocky Mountain Grassland and Shrubland 0.00 (184); Western North American Interior Alkali-Saline Wetland 0.02 (31)     |
| lidr_std+loc          | Western North American Cool Semi-Desert Scrub and Grassland 0.49 (267); North American Intermountain Basins Scrub Woodland 0.34 (106); California Scrub 0.31 (492)                                          | Vancouverian and Rocky Mountain Grassland and Shrubland 0.06 (184); Western North American Interior Alkali-Saline Wetland 0.07 (31); Western North American Freshwater Marsh 0.10 (120)                         |
| lidr_std_terrain      | Western North America Cool Temperate Forest 0.41 (304); Western North American Cool Semi-Desert Scrub and Grassland 0.40 (267); California Scrub 0.36 (492)                                                 | Vancouverian and Rocky Mountain Grassland and Shrubland 0.00 (184); Western North American Interior Alkali-Saline Wetland 0.03 (31); California Grassland and Meadow 0.05 (124)                                 |
| lidr_std_terrain+loc  | Western North American Cool Semi-Desert Scrub and Grassland 0.50 (267); Western North America Warm Temperate Flooded and Swamp Forest 0.49 (242); Temperate and Boreal Pacific Coastal Salt Marsh 0.44 (19) | Vancouverian and Rocky Mountain Grassland and Shrubland 0.05 (184); Western North American Interior Alkali-Saline Wetland 0.06 (31); Western North American Freshwater Marsh 0.11 (120)                         |
| location_knn1         | Madrean Forest and Woodland 0.42 (820); California Scrub 0.39 (536); Western North America Warm Temperate Flooded and Swamp Forest 0.31 (262)                                                               | North American Introduced Evergreen Broadleaf and Conifer Forest 0.00 (22); Western North American Interior Alkali-Saline Wetland 0.01 (33); Sonoran and Chihuahuan Semi-Desert Scrub and Grassland 0.06 (74)   |
| location_knn10        | California Scrub 0.47 (536); Madrean Forest and Woodland 0.40 (820); Temperate and Boreal Pacific Coastal Salt Marsh 0.38 (20)                                                                              | North American Introduced Evergreen Broadleaf and Conifer Forest 0.00 (22); Western North American Interior Alkali-Saline Wetland 0.00 (33); California Grassland and Meadow 0.10 (132)                         |
| location_rff          | Western North American Cool Semi-Desert Scrub and Grassland 0.41 (275); Temperate and Boreal Pacific Coastal Salt Marsh 0.40 (20); North American Intermountain Basins Scrub Woodland 0.27 (108)            | Western North American Interior Alkali-Saline Wetland 0.00 (33); Western North America Cool Temperate Forest 0.02 (320); Western North American Freshwater Marsh 0.03 (132)                                     |
| naip_clay             | Western North American Cool Semi-Desert Scrub and Grassland 0.54 (275); Western North America Cool Temperate Forest 0.50 (320); North American Intermountain Basins Scrub Woodland 0.49 (108)               | Western North American Interior Alkali-Saline Wetland 0.10 (33); North American Introduced Evergreen Broadleaf and Conifer Forest 0.10 (22); Western North American Freshwater Marsh 0.18 (132)                 |
| naip_clay+loc         | Temperate and Boreal Pacific Coastal Salt Marsh 0.57 (20); Western North American Cool Semi-Desert Scrub and Grassland 0.55 (275); North American Intermountain Basins Scrub Woodland 0.47 (108)            | Western North American Interior Alkali-Saline Wetland 0.00 (33); North American Introduced Evergreen Broadleaf and Conifer Forest 0.12 (22); Western North American Freshwater Marsh 0.15 (132)                 |
| satclip_l10           | California Scrub 0.44 (536); Western North American Cool Semi-Desert Scrub and Grassland 0.36 (275); Sonoran and Chihuahuan Semi-Desert Scrub and Grassland 0.32 (74)                                       | California Grassland and Meadow 0.00 (132); Madrean Forest and Woodland 0.00 (820); Temperate and Boreal Pacific Coastal Salt Marsh 0.00 (20)                                                                   |
| satclip_l40           | Western North American Cool Semi-Desert Scrub and Grassland 0.34 (275); North American Intermountain Basins Scrub Woodland 0.28 (108); Pacific Coast Scrub and Herb Littoral Vegetation 0.23 (82)           | California Scrub 0.00 (536); Madrean Forest and Woodland 0.00 (820); Temperate and Boreal Pacific Coastal Salt Marsh 0.00 (20)                                                                                  |

## vegbench_macrogroup

Per-target metric: **f1**; 38 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          38 |  0.257 | 0.059 | 0.09  |    0.206 | 0.388 | 0.529 |                 32 |                 0.292 |
| alphaearth_center+loc |          38 |  0.263 | 0.033 | 0.134 |    0.274 | 0.377 | 0.497 |                 32 |                 0.298 |
| forpt                 |          38 |  0.152 | 0     | 0.028 |    0.102 | 0.264 | 0.385 |                 32 |                 0.178 |
| forpt+loc             |          38 |  0.195 | 0     | 0.083 |    0.179 | 0.294 | 0.408 |                 32 |                 0.229 |
| lidr_std              |          38 |  0.07  | 0     | 0     |    0.012 | 0.109 | 0.17  |                 32 |                 0.083 |
| lidr_std+loc          |          38 |  0.138 | 0.016 | 0.047 |    0.115 | 0.198 | 0.238 |                 32 |                 0.157 |
| lidr_std_terrain      |          38 |  0.131 | 0     | 0.031 |    0.071 | 0.212 | 0.309 |                 32 |                 0.152 |
| lidr_std_terrain+loc  |          38 |  0.162 | 0.015 | 0.053 |    0.134 | 0.237 | 0.351 |                 32 |                 0.187 |
| location_knn1         |          38 |  0.112 | 0     | 0     |    0.096 | 0.18  | 0.307 |                 32 |                 0.133 |
| location_knn10        |          38 |  0.131 | 0     | 0     |    0.096 | 0.228 | 0.367 |                 32 |                 0.155 |
| location_rff          |          38 |  0.09  | 0     | 0.021 |    0.064 | 0.132 | 0.2   |                 32 |                 0.095 |
| naip_clay             |          38 |  0.199 | 0     | 0.075 |    0.175 | 0.32  | 0.414 |                 32 |                 0.233 |
| naip_clay+loc         |          38 |  0.229 | 0     | 0.075 |    0.218 | 0.371 | 0.431 |                 32 |                 0.262 |
| satclip_l10           |          38 |  0.047 | 0     | 0     |    0     | 0.017 | 0.232 |                 32 |                 0.054 |
| satclip_l40           |          38 |  0.055 | 0     | 0     |    0     | 0.066 | 0.223 |                 32 |                 0.064 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                           | lowest                                                                                                                                                                     |
|:----------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Vancouverian Rainforest 0.64 (53); North American Pacific Coastal Salt Marsh 0.58 (20); Vancouverian Subalpine Forest 0.57 (76)                                   | Cool Semi-Desert Alkali-Saline Wetlands 0.04 (11); Warm Interior Chaparral 0.07 (25); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.07 (22)                       |
| alphaearth_center+loc | Vancouverian Subalpine Forest 0.59 (76); Vancouverian Rainforest 0.56 (53); Southwestern North American Riparian, Flooded and Swamp Forest 0.55 (262)             | Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.03 (22); Western Cordilleran montane-boreal wet meadow 0.05 (13); Western North America Vernal Pool 0.07 (11)       |
| forpt                 | Vancouverian Rainforest 0.53 (51); Intermountain Basins Pinyon-Juniper Woodland 0.42 (106); Californian-Vancouverian Montane and Foothill Forest 0.39 (170)       | Western Cordilleran montane-boreal wet meadow 0.00 (12); Western North America Vernal Pool 0.00 (11); Vancouverian Lowland Grassland and Shrubland 0.00 (42)               |
| forpt+loc             | Vancouverian Subalpine Forest 0.53 (69); Vancouverian Rainforest 0.49 (51); California Forest and Woodland 0.42 (793)                                             | Warm Interior Chaparral 0.00 (23); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.02 (20); Introduced North American Mediterranean woodland and forest 0.06 (21)   |
| lidr_std              | Vancouverian Rainforest 0.66 (51); California Chaparral 0.29 (266); Western North American Cool/Montane Sclerophyllous Evergreen Scrub 0.23 (83)                  | California Annual and Perennial Grassland 0.00 (124); Cool Semi-desert wash and disturbance scrub 0.00 (31); North American Pacific Coastal Salt Marsh 0.00 (19)           |
| lidr_std+loc          | Vancouverian Rainforest 0.52 (51); North American Pacific Coastal Salt Marsh 0.44 (19); Vancouverian Subalpine Forest 0.33 (69)                                   | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Western North American Temperate Grassland and Meadow 0.03 (56); Warm Interior Chaparral 0.04 (23)                      |
| lidr_std_terrain      | Vancouverian Rainforest 0.65 (51); Western North American Cool/Montane Sclerophyllous Evergreen Scrub 0.38 (83); Vancouverian Subalpine Forest 0.38 (69)          | Western North America Vernal Pool 0.00 (11); Western North American Temperate Grassland and Meadow 0.00 (56); Vancouverian Lowland Grassland and Shrubland 0.00 (42)       |
| lidr_std_terrain+loc  | Vancouverian Rainforest 0.52 (51); North American Pacific Coastal Salt Marsh 0.45 (19); Southwestern North American Riparian, Flooded and Swamp Forest 0.44 (242) | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Warm Interior Chaparral 0.03 (23); Western North American Temperate Grassland and Meadow 0.03 (56)                      |
| location_knn1         | California Forest and Woodland 0.37 (820); California Coastal Scrub 0.36 (246); Cool Semi-Desert Alkali-Saline Flats 0.31 (13)                                    | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Rocky Mountain Subalpine and High Montane Conifer Forest 0.00 (14); Mojavean-Sonoran Desert Scrub 0.00 (39)             |
| location_knn10        | California Coastal Scrub 0.44 (246); California Forest and Woodland 0.41 (820); Madrean Warm Semi-Desert Wash Woodland/Scrub 0.40 (26)                            | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Cool Semi-desert wash and disturbance scrub 0.00 (33); Mojavean-Sonoran Desert Scrub 0.00 (39)                          |
| location_rff          | North American Pacific Coastal Salt Marsh 0.40 (20); Vancouverian Subalpine Forest 0.32 (76); Vancouverian Coastal Dune and Bluff 0.21 (82)                       | California Chaparral 0.00 (290); California Coastal Scrub 0.00 (246); California Forest and Woodland 0.00 (820)                                                            |
| naip_clay             | Cool Semi-Desert Alkali-Saline Flats 0.52 (13); North American Pacific Coastal Salt Marsh 0.46 (20); Intermountain Basins Pinyon-Juniper Woodland 0.46 (108)      | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Western Cordilleran montane-boreal wet meadow 0.04 (13); Western North America Vernal Pool 0.05 (11)                    |
| naip_clay+loc         | Cool Semi-Desert Alkali-Saline Flats 0.56 (13); North American Pacific Coastal Salt Marsh 0.52 (20); Vancouverian Rainforest 0.45 (53)                            | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.00 (22); Western Cordilleran montane-boreal wet meadow 0.00 (13) |
| satclip_l10           | Madrean Warm Semi-Desert Wash Woodland/Scrub 0.35 (26); Vancouverian Subalpine Forest 0.31 (76); Intermountain Basins Pinyon-Juniper Woodland 0.28 (108)          | California Annual and Perennial Grassland 0.00 (132); California Chaparral 0.00 (290); California Coastal Scrub 0.00 (246)                                                 |
| satclip_l40           | Cool Semi-Desert Alkali-Saline Flats 0.29 (13); Vancouverian Subalpine Forest 0.27 (76); Western North American Freshwater Marsh 0.27 (92)                        | California Chaparral 0.00 (290); California Coastal Scrub 0.00 (246); California Forest and Woodland 0.00 (820)                                                            |

## vegbench_group

Per-target metric: **f1**; 73 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          73 |  0.2   | 0.005 | 0.076 |    0.154 | 0.316 | 0.441 |                 53 |                 0.239 |
| alphaearth_center+loc |          73 |  0.194 | 0     | 0.047 |    0.16  | 0.322 | 0.42  |                 53 |                 0.23  |
| forpt                 |          72 |  0.122 | 0     | 0     |    0.076 | 0.172 | 0.319 |                 53 |                 0.154 |
| forpt+loc             |          72 |  0.155 | 0     | 0.044 |    0.101 | 0.238 | 0.375 |                 53 |                 0.174 |
| lidr_std              |          72 |  0.04  | 0     | 0     |    0     | 0.043 | 0.113 |                 53 |                 0.049 |
| lidr_std+loc          |          72 |  0.096 | 0     | 0     |    0.055 | 0.156 | 0.247 |                 53 |                 0.11  |
| lidr_std_terrain      |          72 |  0.085 | 0     | 0     |    0.04  | 0.127 | 0.247 |                 53 |                 0.103 |
| lidr_std_terrain+loc  |          72 |  0.134 | 0     | 0.038 |    0.088 | 0.223 | 0.329 |                 53 |                 0.151 |
| location_knn1         |          73 |  0.089 | 0     | 0     |    0.052 | 0.133 | 0.261 |                 53 |                 0.111 |
| location_knn10        |          73 |  0.078 | 0     | 0     |    0     | 0.083 | 0.296 |                 53 |                 0.101 |
| location_rff          |          73 |  0.052 | 0     | 0     |    0.021 | 0.057 | 0.181 |                 53 |                 0.053 |
| naip_clay             |          73 |  0.15  | 0     | 0     |    0.111 | 0.222 | 0.407 |                 53 |                 0.179 |
| naip_clay+loc         |          73 |  0.164 | 0     | 0.023 |    0.12  | 0.276 | 0.411 |                 53 |                 0.197 |
| satclip_l10           |          73 |  0.024 | 0     | 0     |    0     | 0     | 0.077 |                 53 |                 0.027 |
| satclip_l40           |          73 |  0.043 | 0     | 0     |    0     | 0.036 | 0.153 |                 53 |                 0.043 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                                   | lowest                                                                                                                                                                                                |
|:----------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Vancouverian hypermaritime lowland rainforest 0.65 (53); Vancouverian evergreen broadleaf and mixed forest 0.56 (43); Western Great Basin montane conifer woodland 0.55 (108)             | Upland Vancouverian mixed woodland and forest 0.00 (25); Southwestern North American alkali marsh/seep vegetation 0.00 (15); Southern Vancouverian montane deciduous scrub 0.03 (19)                  |
| alphaearth_center+loc | Vancouverian hypermaritime lowland rainforest 0.66 (53); Vancouverian evergreen broadleaf and mixed forest 0.60 (43); Vancouverian mesic montane coniferous forest and woodland 0.56 (76) | Rocky Mountain mesic subalpine forest and woodland 0.00 (14); Mojavean upper desert scrub 0.00 (30); Northern Great Basin semi-desert grassland group 0.00 (13)                                       |
| forpt                 | Vancouverian hypermaritime lowland rainforest 0.65 (51); Californian montane conifer forest 0.51 (104); Vancouverian evergreen broadleaf and mixed forest 0.49 (41)                       | California annual herb/grass 0.00 (31); Californian mixed annual/perennial freshwater vernal pool / swale bottomland 0.00 (11); Californian montane chaparral 0.00 (35)                               |
| forpt+loc             | Great Basin cool semi-desert alkali basin group 0.56 (11); Californian evergreen coniferous forest and woodland 0.54 (274); Vancouverian hypermaritime lowland rainforest 0.48 (51)       | Southern Vancouverian montane deciduous scrub 0.00 (17); Mogollion Rim chaparral 0.00 (16); Northern Great Basin semi-desert grassland group 0.00 (13)                                                |
| lidr_std              | Vancouverian hypermaritime lowland rainforest 0.52 (51); Vancouverian evergreen broadleaf and mixed forest 0.32 (41); Californian evergreen coniferous forest and woodland 0.23 (274)     | Arid West freshwater emergent marsh 0.00 (39); California annual herb/grass 0.00 (31); California perennial grassland 0.00 (32)                                                                       |
| lidr_std+loc          | Vancouverian hypermaritime lowland rainforest 0.55 (51); Californian evergreen coniferous forest and woodland 0.49 (274); Great Basin cool semi-desert alkali basin group 0.41 (11)       | California perennial grassland 0.00 (32); Californian maritime chaparral 0.00 (42); Californian pre-montane chaparral 0.00 (31)                                                                       |
| lidr_std_terrain      | Vancouverian hypermaritime lowland rainforest 0.57 (51); Western Cordilleran montane sclerophyll scrub 0.36 (48); Vancouverian evergreen broadleaf and mixed forest 0.34 (41)             | Californian warm temperate marsh/seep 0.00 (23); Californian mixed annual/perennial freshwater vernal pool / swale bottomland 0.00 (11); Rocky Mountain mesic subalpine forest and woodland 0.00 (14) |
| lidr_std_terrain+loc  | Vancouverian hypermaritime lowland rainforest 0.53 (51); Californian evergreen coniferous forest and woodland 0.53 (274); Great Basin cool semi-desert alkali basin group 0.47 (11)       | Californian maritime chaparral 0.00 (42); Californian pre-montane chaparral 0.00 (31); Mojavean upper desert scrub 0.00 (30)                                                                          |
| location_knn1         | Californian evergreen coniferous forest and woodland 0.47 (286); Mogollion Rim chaparral 0.44 (16); Shadscale-saltbush cool semi-desert scrub 0.31 (13)                                   | California annual herb/grass 0.00 (32); Californian mixed annual/perennial freshwater vernal pool / swale bottomland 0.00 (11); Californian serpentine chaparral 0.00 (15)                            |
| location_knn10        | Californian evergreen coniferous forest and woodland 0.52 (286); Vancouverian mesic montane coniferous forest and woodland 0.39 (76); Mogollion Rim chaparral 0.37 (16)                   | Arid West freshwater emergent marsh 0.00 (39); Californian maritime chaparral 0.00 (48); Californian pre-montane chaparral 0.00 (36)                                                                  |
| location_rff          | Great Basin cool semi-desert alkali basin group 0.38 (11); Mojavean semi-desert wash scrub 0.26 (26); Californian evergreen coniferous forest and woodland 0.24 (286)                     | Arid West freshwater emergent marsh 0.00 (39); California perennial grassland 0.00 (33); Californian maritime chaparral 0.00 (48)                                                                     |
| naip_clay             | Temperate Pacific tidal salt and brackish meadow 0.55 (20); Shadscale-saltbush cool semi-desert scrub 0.51 (13); Western Great Basin montane conifer woodland 0.48 (108)                  | Southern Vancouverian montane deciduous scrub 0.00 (19); Northern Great Basin semi-desert grassland group 0.00 (13); Great Basin cool semi-desert alkali basin group 0.00 (11)                        |
| naip_clay+loc         | Shadscale-saltbush cool semi-desert scrub 0.56 (13); Californian evergreen coniferous forest and woodland 0.52 (286); Vancouverian hypermaritime lowland rainforest 0.49 (53)             | Southern Vancouverian montane deciduous scrub 0.00 (19); Great Basin cool semi-desert alkali basin group 0.00 (11); Vancouverian coastal deciduous scrub 0.00 (26)                                    |
| satclip_l10           | Mojavean semi-desert wash scrub 0.53 (26); Great Basin cool semi-desert alkali basin group 0.21 (11); Vancouverian coastal grassland 0.15 (22)                                            | Arid West freshwater emergent marsh 0.00 (39); California Coastal evergreen bluff and dune scrub 0.00 (73); California annual herb/grass 0.00 (32)                                                    |
| satclip_l40           | Californian evergreen coniferous forest and woodland 0.37 (286); Mojavean semi-desert wash scrub 0.36 (26); Intermontane deep or well-drained soil scrub 0.34 (29)                        | Arid West freshwater emergent marsh 0.00 (39); California annual herb/grass 0.00 (32); California perennial grassland 0.00 (33)                                                                       |

## bbs_occurrence

Per-target metric: **auroc**; 346 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         346 |  0.897 | 0.744 | 0.848 |    0.93  | 0.975 | 0.99  |                193 |                 0.885 |
| alphaearth_center+loc |         346 |  0.896 | 0.741 | 0.843 |    0.931 | 0.977 | 0.993 |                193 |                 0.877 |
| forpt                 |         346 |  0.698 | 0.492 | 0.622 |    0.716 | 0.809 | 0.892 |                193 |                 0.713 |
| forpt+loc             |         346 |  0.852 | 0.665 | 0.783 |    0.881 | 0.951 | 0.989 |                193 |                 0.841 |
| lidr_std              |         346 |  0.718 | 0.526 | 0.638 |    0.735 | 0.823 | 0.898 |                193 |                 0.728 |
| lidr_std+loc          |         346 |  0.869 | 0.715 | 0.815 |    0.892 | 0.961 | 0.992 |                193 |                 0.854 |
| lidr_std_terrain      |         346 |  0.762 | 0.598 | 0.684 |    0.782 | 0.867 | 0.932 |                193 |                 0.77  |
| lidr_std_terrain+loc  |         346 |  0.868 | 0.686 | 0.809 |    0.896 | 0.965 | 0.992 |                193 |                 0.856 |
| location_knn1         |         346 |  0.592 | 0.498 | 0.499 |    0.561 | 0.653 | 0.746 |                193 |                 0.609 |
| location_knn10        |         346 |  0.755 | 0.496 | 0.634 |    0.778 | 0.88  | 0.984 |                193 |                 0.789 |
| location_rff          |         346 |  0.857 | 0.688 | 0.799 |    0.883 | 0.957 | 0.992 |                193 |                 0.838 |
| naip_clay             |         342 |  0.838 | 0.674 | 0.762 |    0.876 | 0.938 | 0.973 |                191 |                 0.836 |
| naip_clay+loc         |         342 |  0.884 | 0.732 | 0.827 |    0.92  | 0.966 | 0.991 |                191 |                 0.865 |
| satclip_l10           |         346 |  0.879 | 0.71  | 0.838 |    0.912 | 0.969 | 0.992 |                193 |                 0.87  |
| satclip_l40           |         346 |  0.862 | 0.681 | 0.805 |    0.897 | 0.964 | 0.993 |                193 |                 0.862 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                  | lowest                                                                                           |
|:----------------------|:-----------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------|
| alphaearth_center     | California Towhee 0.99 (24); Lesser Nighthawk 0.99 (25); Pacific Wren 0.99 (15)          | Turkey Vulture 0.46 (16); Black-crowned Night Heron 0.57 (11); Wood Duck 0.63 (12)               |
| alphaearth_center+loc | California Towhee 1.00 (24); Lesser Nighthawk 0.99 (25); Pacific Wren 0.99 (15)          | Black-crowned Night Heron 0.60 (11); Turkey Vulture 0.62 (16); Downy Woodpecker 0.63 (22)        |
| forpt                 | Pacific Wren 0.94 (15); Steller's Jay 0.93 (15); Varied Thrush 0.92 (17)                 | Red-shouldered Hawk 0.41 (12); Great Egret 0.43 (12); Black-crowned Night Heron 0.45 (11)        |
| forpt+loc             | Varied Thrush 1.00 (17); California Towhee 0.99 (24); White-throated Sparrow 0.99 (38)   | Red-tailed Hawk 0.56 (33); Great Blue Heron 0.56 (53); White-breasted Nuthatch 0.57 (16)         |
| lidr_std              | Pacific Wren 0.96 (15); Lark Bunting 0.91 (36); Mourning Warbler 0.91 (12)               | Black-crowned Night Heron 0.47 (11); Turkey Vulture 0.48 (16); Canada Goose 0.49 (54)            |
| lidr_std+loc          | Varied Thrush 0.99 (17); Pyrrhuloxia 0.99 (13); California Towhee 0.99 (24)              | Red-tailed Hawk 0.52 (33); Black-crowned Night Heron 0.57 (11); Great Blue Heron 0.60 (53)       |
| lidr_std_terrain      | Green-tailed Towhee 0.97 (32); Sage Thrasher 0.96 (41); Mountain Chickadee 0.95 (24)     | Turkey Vulture 0.45 (16); Canada Goose 0.52 (54); Wild Turkey 0.52 (84)                          |
| lidr_std_terrain+loc  | Pyrrhuloxia 0.99 (13); California Towhee 0.99 (24); Lesser Nighthawk 0.99 (25)           | Red-tailed Hawk 0.54 (33); Black-crowned Night Heron 0.57 (11); Chimney Swift 0.61 (27)          |
| location_knn1         | Northern Cardinal 0.88 (769); Gambel's Quail 0.83 (21); White-throated Sparrow 0.82 (38) | Cedar Waxwing 0.49 (21); Loggerhead Shrike 0.49 (16); Red-tailed Hawk 0.49 (33)                  |
| location_knn10        | Pyrrhuloxia 0.99 (13); Mourning Warbler 0.99 (12); Lesser Nighthawk 0.99 (25)            | Downy Woodpecker 0.48 (22); Wood Duck 0.50 (12); Pileated Woodpecker 0.52 (19)                   |
| location_rff          | Pyrrhuloxia 0.99 (13); California Towhee 0.99 (24); White-throated Sparrow 0.99 (38)     | White-breasted Nuthatch 0.49 (16); Red-tailed Hawk 0.50 (33); Loggerhead Shrike 0.54 (16)        |
| naip_clay             | Pyrrhuloxia 0.98 (13); Pacific Wren 0.98 (12); Gambel's Quail 0.97 (21)                  | Turkey Vulture 0.46 (16); Canada Goose 0.59 (54); Great Horned Owl 0.59 (158)                    |
| naip_clay+loc         | Pacific Wren 1.00 (12); Pyrrhuloxia 0.99 (13); California Towhee 0.99 (24)               | Red-tailed Hawk 0.60 (33); Great Horned Owl 0.60 (158); Turkey Vulture 0.61 (16)                 |
| satclip_l10           | California Towhee 0.99 (24); Pyrrhuloxia 0.99 (13); Mourning Warbler 0.99 (12)           | Loggerhead Shrike 0.58 (16); Turkey Vulture 0.62 (16); White-breasted Nuthatch 0.63 (16)         |
| satclip_l40           | Pyrrhuloxia 1.00 (13); California Towhee 0.99 (24); Gambel's Quail 0.99 (21)             | Turkey Vulture 0.50 (16); White-breasted Nuthatch 0.59 (16); Black-crowned Night Heron 0.61 (11) |

## butterflies_occurrence

Per-target metric: **auroc**; 215 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         215 |  0.734 | 0.492 | 0.589 |    0.733 | 0.957 | 0.992 |                 87 |                 0.661 |
| alphaearth_center+loc |         215 |  0.774 | 0.53  | 0.624 |    0.79  | 0.975 | 0.995 |                 87 |                 0.692 |
| forpt                 |         214 |  0.529 | 0.25  | 0.443 |    0.534 | 0.643 | 0.725 |                 87 |                 0.555 |
| forpt+loc             |         214 |  0.736 | 0.503 | 0.595 |    0.717 | 0.933 | 0.986 |                 87 |                 0.655 |
| lidr_std              |         214 |  0.531 | 0.372 | 0.456 |    0.53  | 0.605 | 0.687 |                 87 |                 0.555 |
| lidr_std+loc          |         214 |  0.75  | 0.533 | 0.601 |    0.739 | 0.951 | 0.99  |                 87 |                 0.665 |
| lidr_std_terrain      |         214 |  0.585 | 0.377 | 0.494 |    0.588 | 0.658 | 0.815 |                 87 |                 0.593 |
| lidr_std_terrain+loc  |         214 |  0.754 | 0.532 | 0.612 |    0.749 | 0.94  | 0.992 |                 87 |                 0.666 |
| location_knn1         |         215 |  0.632 | 0.494 | 0.5   |    0.568 | 0.691 | 0.988 |                 87 |                 0.61  |
| location_knn10        |         215 |  0.75  | 0.478 | 0.608 |    0.73  | 0.973 | 0.988 |                 87 |                 0.701 |
| location_rff          |         215 |  0.779 | 0.552 | 0.631 |    0.775 | 0.976 | 0.997 |                 87 |                 0.683 |
| naip_clay             |         215 |  0.725 | 0.498 | 0.612 |    0.703 | 0.867 | 0.98  |                 87 |                 0.673 |
| naip_clay+loc         |         215 |  0.79  | 0.583 | 0.657 |    0.798 | 0.959 | 0.995 |                 87 |                 0.711 |
| satclip_l10           |         215 |  0.771 | 0.514 | 0.652 |    0.788 | 0.974 | 0.992 |                 87 |                 0.694 |
| satclip_l40           |         215 |  0.762 | 0.499 | 0.651 |    0.779 | 0.973 | 0.999 |                 87 |                 0.705 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                           | lowest                                                                                          |
|:----------------------|:--------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------|
| alphaearth_center     | Eurytides marcellus 0.94 (11); Colias eurytheme/philodice 0.94 (10); Battus philenor 0.93 (16)    | Satyrium liparops 0.37 (10); Erynnis sp. 0.42 (20); Satyrium titus 0.46 (13)                    |
| alphaearth_center+loc | Celastrina ladon 0.97 (30); None Seen This Day 0.97 (11); Colias eurytheme/philodice 0.97 (10)    | Erynnis sp. 0.42 (20); Pierinae sp. 0.50 (29); Strymon melinus 0.50 (28)                        |
| forpt                 | Celastrina ladon 0.78 (30); Poanes zabulon 0.78 (25); Boloria sp. 0.74 (15)                       | Satyrium liparops 0.31 (10); Satyrium titus 0.35 (13); Pontia protodice 0.38 (12)               |
| forpt+loc             | Colias eurytheme/philodice 0.97 (10); Celastrina ladon 0.96 (30); None Seen This Day 0.95 (11)    | Danaus plexippus 0.42 (102); Satyrium liparops 0.44 (10); Pierinae sp. 0.47 (29)                |
| lidr_std              | Celastrina ladon 0.76 (30); Poanes zabulon 0.75 (25); Papilio glaucus | Papilio glaucus 0.71 (10) | Satyrium liparops 0.38 (10); Colias eurytheme/philodice 0.40 (10); Satyrium titus 0.40 (13)     |
| lidr_std+loc          | Colias eurytheme/philodice 0.96 (10); None Seen This Day 0.96 (11); Poanes zabulon 0.94 (25)      | Erynnis sp. 0.41 (20); Satyrodes appalachia 0.48 (26); Satyrium titus 0.49 (13)                 |
| lidr_std_terrain      | Celastrina ladon 0.81 (30); Poanes zabulon 0.79 (25); Eurema lisa 0.78 (13)                       | Phyciodes sp. 0.31 (11); Satyrium liparops 0.39 (10); Satyrium titus 0.40 (13)                  |
| lidr_std_terrain+loc  | Colias eurytheme/philodice 0.96 (10); None Seen This Day 0.95 (11); Celastrina ladon 0.94 (30)    | Erynnis sp. 0.43 (20); Satyrium liparops 0.49 (10); Danaus plexippus 0.49 (102)                 |
| location_knn1         | Celastrina ladon 0.97 (30); None Seen This Day 0.86 (11); Butterfly sp. 0.82 (78)                 | Pholisora catullus 0.46 (13); Polygonia interrogationis 0.47 (59); Asterocampa clyton 0.47 (15) |
| location_knn10        | Colias eurytheme/philodice 0.98 (10); None Seen This Day 0.96 (11); Celastrina ladon 0.96 (30)    | Erynnis sp. 0.45 (20); Erynnis juvenalis 0.49 (25); Asterocampa clyton 0.52 (15)                |
| location_rff          | None Seen This Day 0.98 (11); Colias eurytheme/philodice 0.97 (10); Celastrina ladon 0.97 (30)    | Erynnis sp. 0.43 (20); Satyrodes appalachia 0.46 (26); Danaus plexippus 0.47 (102)              |
| naip_clay             | Celastrina ladon 0.96 (30); Boloria sp. 0.87 (15); Pontia protodice 0.86 (12)                     | Pierinae sp. 0.48 (29); Euphyes vestris 0.49 (35); Coenonympha tullia 0.50 (14)                 |
| naip_clay+loc         | Celastrina ladon 0.98 (30); Colias eurytheme/philodice 0.98 (10); Battus philenor 0.92 (16)       | Erynnis sp. 0.46 (20); Pierinae sp. 0.51 (29); Asterocampa clyton 0.57 (15)                     |
| satclip_l10           | Celastrina ladon 0.99 (30); Colias eurytheme/philodice 0.98 (10); Poanes zabulon 0.96 (25)        | Satyrium titus 0.40 (13); Erynnis juvenalis 0.45 (25); Polites themistocles 0.47 (21)           |
| satclip_l40           | Celastrina ladon 0.98 (30); None Seen This Day 0.98 (11); Colias eurytheme/philodice 0.97 (10)    | Danaus plexippus 0.43 (102); Erynnis sp. 0.50 (20); Satyrium titus 0.50 (13)                    |

## snapshot_usa_occurrence

Per-target metric: **auroc**; 150 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         150 |  0.771 | 0.492 | 0.655 |    0.815 | 0.945 | 0.984 |                 69 |                 0.808 |
| alphaearth_center+loc |         150 |  0.755 | 0.446 | 0.633 |    0.79  | 0.948 | 0.98  |                 69 |                 0.801 |
| forpt                 |         148 |  0.655 | 0.384 | 0.556 |    0.649 | 0.798 | 0.935 |                 69 |                 0.679 |
| forpt+loc             |         148 |  0.692 | 0.368 | 0.577 |    0.687 | 0.886 | 0.959 |                 69 |                 0.74  |
| lidr_std              |         148 |  0.696 | 0.424 | 0.572 |    0.71  | 0.868 | 0.941 |                 69 |                 0.697 |
| lidr_std+loc          |         148 |  0.761 | 0.468 | 0.629 |    0.828 | 0.94  | 0.971 |                 69 |                 0.779 |
| lidr_std_terrain      |         148 |  0.725 | 0.481 | 0.605 |    0.722 | 0.899 | 0.96  |                 69 |                 0.731 |
| lidr_std_terrain+loc  |         148 |  0.756 | 0.483 | 0.628 |    0.801 | 0.933 | 0.973 |                 69 |                 0.781 |
| location_knn1         |         150 |  0.538 | 0.498 | 0.5   |    0.5   | 0.531 | 0.644 |                 69 |                 0.565 |
| location_knn10        |         150 |  0.606 | 0.489 | 0.497 |    0.504 | 0.69  | 0.867 |                 69 |                 0.673 |
| location_rff          |         150 |  0.746 | 0.482 | 0.603 |    0.778 | 0.936 | 0.979 |                 69 |                 0.768 |
| naip_clay             |         150 |  0.694 | 0.46  | 0.573 |    0.694 | 0.873 | 0.952 |                 69 |                 0.726 |
| naip_clay+loc         |         150 |  0.72  | 0.428 | 0.591 |    0.726 | 0.899 | 0.979 |                 69 |                 0.762 |
| satclip_l10           |         150 |  0.767 | 0.49  | 0.648 |    0.801 | 0.94  | 0.985 |                 69 |                 0.779 |
| satclip_l40           |         150 |  0.748 | 0.476 | 0.634 |    0.757 | 0.925 | 0.988 |                 69 |                 0.78  |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                          | lowest                                                                                    |
|:----------------------|:-------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------|
| alphaearth_center     | Sciurus_griseus 0.99 (17); Callipepla_gambelii 0.99 (35); Vulpes_macrotis 0.99 (31)              | Neotoma_lepida 0.44 (13); Buteo_jamaicensis 0.47 (12); Baeolophus_bicolor 0.49 (13)       |
| alphaearth_center+loc | Canis_lupus 0.99 (18); Ammospermophilus_harrisii 0.98 (12); Antilocapra_americana 0.98 (33)      | Buteo_jamaicensis 0.40 (12); Baeolophus_bicolor 0.49 (13); Dipodomys_merriami 0.51 (25)   |
| forpt                 | Sciurus_griseus 0.98 (17); Ammospermophilus_harrisii 0.97 (12); Corvus_corax 0.94 (38)           | Buteo_jamaicensis 0.38 (12); Quiscalus_quiscula 0.39 (31); Cathartes_aura 0.40 (16)       |
| forpt+loc             | Canis_lupus 0.99 (18); Sylvilagus_audubonii 0.98 (50); Sciurus_griseus 0.97 (17)                 | Buteo_jamaicensis 0.37 (12); Baeolophus_bicolor 0.41 (13); Phasianus_colchicus 0.49 (33)  |
| lidr_std              | Pecari_tajacu 0.97 (44); Geococcyx_californianus 0.97 (63); Ammospermophilus_harrisii 0.97 (12)  | Buteo_jamaicensis 0.41 (12); Strix_varia 0.44 (13); Canis_lupus 0.46 (18)                 |
| lidr_std+loc          | Canis_lupus 0.99 (18); Lepus_townsendii 0.97 (25); Sciurus_griseus 0.97 (17)                     | Buteo_jamaicensis 0.34 (12); Castor_canadensis 0.41 (12); Ardea_herodias 0.52 (19)        |
| lidr_std_terrain      | Lepus_townsendii 0.97 (25); Ammospermophilus_harrisii 0.97 (12); Pecari_tajacu 0.96 (44)         | Buteo_jamaicensis 0.37 (12); Strix_varia 0.42 (13); Peromyscus_leucopus 0.50 (15)         |
| lidr_std_terrain+loc  | Canis_lupus 0.99 (18); Lepus_townsendii 0.97 (25); Sciurus_griseus 0.97 (17)                     | Buteo_jamaicensis 0.37 (12); Canis_latrans 0.52 (793); Castor_canadensis 0.53 (12)        |
| location_knn1         | Odocoileus_hemionus 0.74 (141); Sus_scrofa 0.74 (156); Lepus_californicus 0.74 (58)              | Cathartes_aura 0.48 (17); Baeolophus_bicolor 0.49 (13); Pekania_pennanti 0.49 (63)        |
| location_knn10        | Ammospermophilus_leucurus 1.00 (32); Canis_lupus 0.99 (18); Ammospermophilus_harrisii 0.96 (12)  | Hylatomus_pileatus 0.47 (13); Buteo_jamaicensis 0.48 (12); Colaptes_auratus 0.49 (65)     |
| location_rff          | Ammospermophilus_leucurus 1.00 (32); Canis_lupus 0.99 (18); Dipodomys_merriami 0.99 (25)         | Buteo_jamaicensis 0.35 (12); Castor_canadensis 0.42 (13); Hylatomus_pileatus 0.46 (13)    |
| naip_clay             | Pecari_tajacu 0.97 (47); Antilocapra_americana 0.96 (33); Falco_sparverius 0.95 (12)             | Corvus_brachyrhynchos 0.41 (27); Lontra_canadensis 0.42 (21); Vulpes_macrotis 0.48 (31)   |
| naip_clay+loc         | Pecari_tajacu 0.98 (47); Otospermophilus_variegatus 0.98 (19); Canis_lupus 0.98 (18)             | Lontra_canadensis 0.42 (21); Buteo_jamaicensis 0.48 (12); Corvus_brachyrhynchos 0.52 (27) |
| satclip_l10           | Ammospermophilus_leucurus 1.00 (32); Dipodomys_merriami 1.00 (25); Callipepla_gambelii 0.99 (35) | Lontra_canadensis 0.42 (21); Corvus_brachyrhynchos 0.43 (27); Buteo_jamaicensis 0.46 (12) |
| satclip_l40           | Dipodomys_merriami 1.00 (25); Canis_lupus 1.00 (18); Ammospermophilus_leucurus 0.99 (32)         | Vulpes_macrotis 0.35 (31); Corvus_brachyrhynchos 0.45 (27); Buteo_jamaicensis 0.48 (12)   |

## satbird_winter_occupancy

Per-target metric: **auroc**; 587 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         587 |  0.925 | 0.828 | 0.892 |    0.955 | 0.982 | 0.993 |                505 |                 0.929 |
| alphaearth_center+loc |         587 |  0.93  | 0.834 | 0.897 |    0.959 | 0.987 | 0.996 |                505 |                 0.934 |
| forpt                 |         584 |  0.791 | 0.664 | 0.731 |    0.815 | 0.865 | 0.908 |                501 |                 0.802 |
| forpt+loc             |         584 |  0.906 | 0.778 | 0.864 |    0.94  | 0.978 | 0.994 |                501 |                 0.914 |
| lidr_std              |         584 |  0.724 | 0.603 | 0.664 |    0.721 | 0.794 | 0.865 |                501 |                 0.727 |
| lidr_std+loc          |         584 |  0.907 | 0.775 | 0.864 |    0.943 | 0.979 | 0.994 |                501 |                 0.913 |
| lidr_std_terrain      |         584 |  0.808 | 0.671 | 0.737 |    0.822 | 0.89  | 0.941 |                501 |                 0.813 |
| lidr_std_terrain+loc  |         584 |  0.911 | 0.785 | 0.875 |    0.947 | 0.981 | 0.994 |                501 |                 0.917 |
| location_knn1         |         587 |  0.642 | 0.5   | 0.55  |    0.625 | 0.719 | 0.802 |                505 |                 0.662 |
| location_knn10        |         587 |  0.802 | 0.558 | 0.724 |    0.83  | 0.917 | 0.969 |                505 |                 0.834 |
| location_rff          |         587 |  0.893 | 0.733 | 0.845 |    0.932 | 0.976 | 0.992 |                505 |                 0.899 |
| naip_clay             |         587 |  0.912 | 0.82  | 0.87  |    0.935 | 0.971 | 0.988 |                505 |                 0.915 |
| naip_clay+loc         |         587 |  0.93  | 0.848 | 0.899 |    0.957 | 0.984 | 0.996 |                505 |                 0.935 |
| satclip_l10           |         587 |  0.899 | 0.741 | 0.858 |    0.934 | 0.978 | 0.992 |                505 |                 0.901 |
| satclip_l40           |         587 |  0.897 | 0.74  | 0.852 |    0.939 | 0.98  | 0.993 |                505 |                 0.904 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                             | lowest                                                                                               |
|:----------------------|:----------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------|
| alphaearth_center     | Poecile_sclateri 1.00 (17); Brachyramphus_marmoratus 1.00 (13); Synthliboramphus_antiquus 1.00 (15) | Accipiter_striatus 0.63 (2142); Accipiter_cooperii 0.66 (3027); Bubo_virginianus 0.68 (1668)         |
| alphaearth_center+loc | Patagioenas_leucocephala 1.00 (12); Junco_phaeonotus 1.00 (38); Poecile_sclateri 1.00 (17)          | Accipiter_striatus 0.63 (2142); Accipiter_cooperii 0.67 (3027); Bubo_virginianus 0.68 (1668)         |
| forpt                 | Patagioenas_leucocephala 0.99 (11); Piranga_flava 0.97 (26); Brachyramphus_marmoratus 0.97 (12)     | Tympanuchus_phasianellus 0.48 (52); Spiza_americana 0.50 (15); Accipiter_striatus 0.56 (2034)        |
| forpt+loc             | Patagioenas_leucocephala 1.00 (11); Peucaea_carpalis 1.00 (45); Junco_phaeonotus 1.00 (35)          | Accipiter_striatus 0.59 (2034); Bubo_virginianus 0.62 (1587); Accipiter_cooperii 0.64 (2865)         |
| lidr_std              | Patagioenas_leucocephala 0.99 (11); Trogon_elegans 0.97 (15); Brachyramphus_marmoratus 0.95 (12)    | Buteo_lineatus 0.50 (2763); Leiothlypis_peregrina 0.51 (28); Cathartes_aura 0.52 (3091)              |
| lidr_std+loc          | Peucaea_carpalis 1.00 (45); Patagioenas_leucocephala 1.00 (11); Poecile_sclateri 1.00 (15)          | Accipiter_striatus 0.60 (2034); Bubo_virginianus 0.60 (1587); Columba_livia 0.62 (2435)              |
| lidr_std_terrain      | Patagioenas_leucocephala 0.99 (11); Poecile_sclateri 0.99 (15); Megascops_trichopsis 0.99 (10)      | Bubo_virginianus 0.54 (1587); Hylocichla_mustelina 0.54 (13); Accipiter_striatus 0.55 (2034)         |
| lidr_std_terrain+loc  | Poecile_sclateri 1.00 (15); Peucaea_carpalis 1.00 (45); Patagioenas_leucocephala 1.00 (11)          | Accipiter_striatus 0.60 (2034); Bubo_virginianus 0.61 (1587); Accipiter_cooperii 0.65 (2865)         |
| location_knn1         | Brachyramphus_marmoratus 0.96 (13); Peucaea_carpalis 0.93 (47); Larus_occidentalis 0.93 (162)       | Buteo_albonotatus 0.50 (42); Camptostoma_imberbe 0.50 (39); Leucosticte_tephrocotis 0.50 (23)        |
| location_knn10        | Peucaea_carpalis 1.00 (47); Ortalis_vetula 1.00 (41); Icterus_gularis 1.00 (33)                     | Hylocichla_mustelina 0.50 (13); Pheucticus_ludovicianus 0.52 (42); Selasphorus_platycercus 0.53 (15) |
| location_rff          | Pitangus_sulphuratus 1.00 (92); Icterus_pectoralis 1.00 (12); Patagioenas_leucocephala 1.00 (12)    | Columba_livia 0.56 (2562); Accipiter_striatus 0.59 (2142); Bubo_virginianus 0.59 (1668)              |
| naip_clay             | Dryobates_arizonae 1.00 (38); Icterus_pectoralis 1.00 (12); Junco_phaeonotus 1.00 (38)              | Accipiter_striatus 0.64 (2142); Accipiter_cooperii 0.66 (3027); Spiza_americana 0.67 (15)            |
| naip_clay+loc         | Patagioenas_leucocephala 1.00 (12); Junco_phaeonotus 1.00 (38); Poecile_sclateri 1.00 (17)          | Accipiter_striatus 0.64 (2142); Accipiter_cooperii 0.67 (3027); Bubo_virginianus 0.69 (1668)         |
| satclip_l10           | Patagioenas_leucocephala 1.00 (12); Ortalis_vetula 1.00 (41); Pitangus_sulphuratus 1.00 (92)        | Columba_livia 0.55 (2562); Accipiter_striatus 0.59 (2142); Bubo_virginianus 0.60 (1668)              |
| satclip_l40           | Ortalis_vetula 1.00 (41); Pitangus_sulphuratus 1.00 (92); Peucaea_carpalis 1.00 (47)                | Columba_livia 0.57 (2562); Accipiter_striatus 0.59 (2142); Bubo_virginianus 0.60 (1668)              |

## satbird_summer_occupancy

Per-target metric: **auroc**; 614 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         614 |  0.937 | 0.837 | 0.91  |    0.961 | 0.987 | 0.996 |                560 |                 0.937 |
| alphaearth_center+loc |         614 |  0.943 | 0.851 | 0.919 |    0.968 | 0.991 | 0.998 |                560 |                 0.944 |
| forpt                 |         612 |  0.814 | 0.688 | 0.757 |    0.831 | 0.879 | 0.925 |                559 |                 0.821 |
| forpt+loc             |         612 |  0.924 | 0.811 | 0.884 |    0.953 | 0.986 | 0.997 |                559 |                 0.926 |
| lidr_std              |         612 |  0.745 | 0.62  | 0.678 |    0.748 | 0.816 | 0.884 |                559 |                 0.745 |
| lidr_std+loc          |         612 |  0.92  | 0.801 | 0.878 |    0.948 | 0.987 | 0.997 |                559 |                 0.92  |
| lidr_std_terrain      |         612 |  0.83  | 0.685 | 0.759 |    0.842 | 0.917 | 0.954 |                559 |                 0.827 |
| lidr_std_terrain+loc  |         612 |  0.926 | 0.814 | 0.89  |    0.956 | 0.987 | 0.997 |                559 |                 0.926 |
| location_knn1         |         614 |  0.651 | 0.522 | 0.575 |    0.647 | 0.721 | 0.777 |                560 |                 0.659 |
| location_knn10        |         614 |  0.813 | 0.624 | 0.742 |    0.836 | 0.916 | 0.958 |                560 |                 0.832 |
| location_rff          |         614 |  0.904 | 0.757 | 0.851 |    0.939 | 0.985 | 0.996 |                560 |                 0.905 |
| naip_clay             |         614 |  0.928 | 0.84  | 0.898 |    0.95  | 0.98  | 0.994 |                560 |                 0.931 |
| naip_clay+loc         |         614 |  0.944 | 0.859 | 0.921 |    0.968 | 0.99  | 0.998 |                560 |                 0.946 |
| satclip_l10           |         614 |  0.904 | 0.766 | 0.852 |    0.935 | 0.982 | 0.994 |                560 |                 0.903 |
| satclip_l40           |         614 |  0.911 | 0.776 | 0.863 |    0.944 | 0.985 | 0.996 |                560 |                 0.91  |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                           | lowest                                                                                       |
|:----------------------|:--------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------|
| alphaearth_center     | Uria_aalge 1.00 (55); Cerorhinca_monocerata 1.00 (26); Setophaga_chrysoparia 1.00 (17)            | Accipiter_cooperii 0.64 (3772); Buteo_jamaicensis 0.66 (7867); Cathartes_aura 0.67 (10628)   |
| alphaearth_center+loc | Icterus_pectoralis 1.00 (18); Amazilia_yucatanensis 1.00 (49); Icterus_gularis 1.00 (12)          | Accipiter_cooperii 0.64 (3772); Buteo_jamaicensis 0.67 (7867); Cathartes_aura 0.69 (10628)   |
| forpt                 | Cerorhinca_monocerata 1.00 (23); Fratercula_cirrhata 1.00 (12); Icterus_gularis 0.99 (12)         | Sula_leucogaster 0.55 (17); Cathartes_aura 0.56 (10120); Accipiter_cooperii 0.57 (3586)      |
| forpt+loc             | Pitangus_sulphuratus 1.00 (103); Amazilia_yucatanensis 1.00 (49); Setophaga_chrysoparia 1.00 (16) | Accipiter_cooperii 0.61 (3586); Cathartes_aura 0.64 (10120); Buteo_jamaicensis 0.64 (7491)   |
| lidr_std              | Fratercula_cirrhata 0.99 (12); Cerorhinca_monocerata 0.98 (23); Icterus_gularis 0.97 (12)         | Gymnogyps_californianus 0.50 (18); Cathartes_aura 0.55 (10120); Coragyps_atratus 0.55 (2687) |
| lidr_std+loc          | Pitangus_sulphuratus 1.00 (103); Setophaga_chrysoparia 1.00 (16); Turdus_grayi 1.00 (45)          | Accipiter_cooperii 0.60 (3586); Columba_livia 0.63 (4001); Cathartes_aura 0.63 (10120)       |
| lidr_std_terrain      | Icterus_gularis 1.00 (12); Leucosticte_atrata 0.99 (14); Cerorhinca_monocerata 0.99 (23)          | Cathartes_aura 0.56 (10120); Accipiter_cooperii 0.56 (3586); Bubo_virginianus 0.57 (1564)    |
| lidr_std_terrain+loc  | Pitangus_sulphuratus 1.00 (103); Setophaga_chrysoparia 1.00 (16); Amazilia_yucatanensis 1.00 (49) | Accipiter_cooperii 0.61 (3586); Cathartes_aura 0.63 (10120); Buteo_jamaicensis 0.64 (7491)   |
| location_knn1         | Baeolophus_inornatus 0.91 (348); Pitangus_sulphuratus 0.91 (103); Melanerpes_aurifrons 0.90 (194) | Sula_leucogaster 0.50 (17); Pavo_cristatus 0.50 (59); Calothorax_lucifer 0.50 (23)           |
| location_knn10        | Ortalis_vetula 1.00 (50); Amazilia_yucatanensis 1.00 (49); Setophaga_chrysoparia 1.00 (17)        | Sula_leucogaster 0.50 (17); Amazona_viridigenalis 0.50 (11); Lonchura_punctulata 0.50 (91)   |
| location_rff          | Pitangus_sulphuratus 1.00 (103); Icterus_pectoralis 1.00 (18); Turdus_grayi 1.00 (45)             | Columba_livia 0.56 (4190); Accipiter_cooperii 0.59 (3772); Cathartes_aura 0.62 (10628)       |
| naip_clay             | Setophaga_chrysoparia 1.00 (17); Empidonax_fulvifrons 1.00 (26); Junco_phaeonotus 1.00 (65)       | Cathartes_aura 0.65 (10628); Accipiter_cooperii 0.66 (3772); Buteo_jamaicensis 0.68 (7867)   |
| naip_clay+loc         | Setophaga_chrysoparia 1.00 (17); Pitangus_sulphuratus 1.00 (103); Ortalis_vetula 1.00 (50)        | Accipiter_cooperii 0.66 (3772); Cathartes_aura 0.68 (10628); Buteo_jamaicensis 0.69 (7867)   |
| satclip_l10           | Pitangus_sulphuratus 1.00 (103); Amazilia_yucatanensis 1.00 (49); Icterus_pectoralis 1.00 (18)    | Cathartes_aura 0.57 (10628); Accipiter_cooperii 0.59 (3772); Columba_livia 0.59 (4190)       |
| satclip_l40           | Icterus_pectoralis 1.00 (18); Pitangus_sulphuratus 1.00 (103); Amazilia_yucatanensis 1.00 (49)    | Columba_livia 0.60 (4190); Cathartes_aura 0.60 (10628); Accipiter_cooperii 0.62 (3772)       |

## blm_aim

Per-target metric: **r2**; 8 targets.

| target                |   n_test | group     |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:----------------------|---------:|:----------|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| AH_SagebrushCover_pct |     4949 | cover_gap |               0.533 |                   0.55  |   0.152 |       0.321 |      0.053 |          0.266 |              0.246 |                  0.318 |          -0.098 |            0.323 |          0.245 |       0.528 |           0.542 |         0.19  |         0.257 |
| AH_ShrubCover_pct     |     4949 | cover_gap |               0.546 |                   0.56  |   0.169 |       0.292 |      0.046 |          0.214 |              0.192 |                  0.275 |          -0.237 |            0.256 |          0.161 |       0.501 |           0.512 |         0.109 |         0.183 |
| GapCover_101_plus_pct |     4493 | cover_gap |               0.588 |                   0.607 |   0.063 |       0.366 |      0.029 |          0.362 |              0.18  |                  0.433 |           0.058 |            0.418 |          0.369 |       0.457 |           0.485 |         0.347 |         0.384 |
| TotalFoliarCover_pct  |     4949 | cover_gap |               0.664 |                   0.679 |   0.086 |       0.398 |      0.038 |          0.381 |              0.125 |                  0.427 |           0.046 |            0.428 |          0.378 |       0.506 |           0.55  |         0.36  |         0.414 |
| Hgt_Herbaceous_Avg_cm |     4851 | height    |               0.411 |                   0.423 |   0.019 |       0.202 |      0.017 |          0.22  |              0.068 |                  0.257 |          -0.197 |            0.219 |          0.224 |       0.245 |           0.28  |         0.203 |         0.258 |
| Hgt_Shrub_Avg_cm      |     4335 | height    |               0.347 |                   0.353 |   0.182 |       0.252 |      0.129 |          0.226 |              0.175 |                  0.234 |          -0.332 |            0.209 |          0.169 |       0.264 |           0.285 |         0.17  |         0.206 |
| Hgt_Woody_Avg_cm      |     4557 | height    |               0.463 |                   0.47  |   0.547 |       0.554 |      0.553 |          0.563 |              0.558 |                  0.565 |          -0.116 |            0.183 |          0.122 |       0.401 |           0.413 |         0.112 |         0.159 |
| NumSpp_Total_n        |     4949 | richness  |               0.296 |                   0.368 |   0.17  |       0.254 |      0.047 |          0.196 |              0.139 |                  0.302 |          -0.165 |            0.252 |          0.145 |       0.22  |           0.278 |         0.1   |         0.174 |

## ofo_trees

Per-target metric: **r2**; 7 targets.

| target                    |   n_test | group        |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:--------------------------|---------:|:-------------|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| live_ba_m2ha              |       47 | basal_area   |               0.569 |                   0.713 |   0.725 |       0.741 |      0.62  |          0.793 |              0.641 |                  0.798 |           0.261 |            0.543 |          0.535 |       0.544 |           0.595 |         0.51  |         0.566 |
| snag_ba_m2ha              |       47 | basal_area   |              -0.017 |                   0.018 |   0.093 |       0.102 |     -0.003 |          0.029 |             -0     |                  0.034 |          -0.431 |            0.01  |          0.026 |       0.002 |           0.014 |        -0.001 |         0.007 |
| conifer_ba_fraction       |       40 | composition  |               0.081 |                   0.275 |   0.567 |       0.507 |     -0.059 |          0.304 |             -0.018 |                  0.319 |          -0.568 |            0.273 |          0.233 |       0.237 |           0.306 |         0.143 |         0.228 |
| top_height_m              |       42 | height       |               0.42  |                   0.528 |   0.765 |       0.725 |      0.724 |          0.815 |              0.727 |                  0.806 |          -0.605 |            0.325 |          0.367 |       0.456 |           0.454 |         0.349 |         0.412 |
| large_tree_density_per_ha |       47 | size_density |               0.259 |                   0.313 |   0.443 |       0.385 |      0.508 |          0.598 |              0.507 |                  0.586 |          -0.086 |            0.162 |          0.174 |       0.341 |           0.282 |         0.187 |         0.207 |
| live_tree_density_per_ha  |       47 | size_density |               0.499 |                   0.645 |   0.669 |       0.643 |      0.327 |          0.553 |              0.352 |                  0.557 |           0.133 |            0.365 |          0.404 |       0.464 |           0.511 |         0.433 |         0.482 |
| qmd_cm                    |       26 | size_density |               0.074 |                   0.074 |   0.293 |       0.142 |      0.302 |          0.422 |              0.3   |                  0.4   |          -0.216 |           -0.206 |         -0.281 |       0.108 |          -0.03  |        -0.106 |        -0.164 |

## neon_vst

Per-target metric: **r2**; 11 targets.

| target                    |   n_test | group        |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:--------------------------|---------:|:-------------|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| live_ba_m2ha              |      419 | basal_area   |               0.446 |                   0.448 |   0.59  |       0.585 |      0.623 |          0.64  |              0.628 |                  0.62  |          -0.559 |           -0.344 |          0.038 |       0.495 |           0.485 |         0.107 |        -0.348 |
| snag_ba_m2ha              |      419 | basal_area   |               0.128 |                   0.188 |   0.077 |       0.001 |      0.142 |          0.199 |              0.147 |                  0.185 |          -0.163 |           -0.151 |         -0.004 |       0.157 |           0.163 |        -0.045 |        -1.029 |
| height_sd_m               |      206 | height       |               0.358 |                   0.423 |   0.509 |       0.569 |      0.595 |          0.687 |              0.582 |                  0.664 |          -0.028 |            0.004 |          0.249 |       0.416 |           0.457 |         0.214 |         0.052 |
| lorey_height_m            |      219 | height       |               0.32  |                   0.405 |   0.725 |       0.652 |      0.792 |          0.836 |              0.793 |                  0.825 |           0.097 |           -0.417 |          0.175 |       0.465 |           0.413 |         0.214 |        -0.162 |
| max_height_m              |      235 | height       |               0.456 |                   0.52  |   0.696 |       0.665 |      0.789 |          0.834 |              0.787 |                  0.824 |           0.087 |           -0.965 |          0.237 |       0.548 |           0.558 |         0.165 |        -0.371 |
| top_height_m              |      235 | height       |               0.355 |                   0.446 |   0.686 |       0.623 |      0.783 |          0.799 |              0.782 |                  0.792 |          -0.093 |           -0.82  |          0.162 |       0.442 |           0.414 |         0.091 |        -0.337 |
| ba_gini                   |      256 | size_density |               0.24  |                   0.227 |   0.18  |       0.204 |      0.267 |          0.287 |              0.252 |                  0.272 |          -0.255 |           -0.011 |          0.127 |       0.136 |           0.097 |         0.17  |        -0.156 |
| large_tree_density_per_ha |      419 | size_density |               0.292 |                   0.299 |   0.406 |       0.406 |      0.404 |          0.432 |              0.407 |                  0.424 |          -0.1   |           -0.428 |          0.092 |       0.192 |           0.25  |         0.158 |        -0.242 |
| live_tree_density_per_ha  |      419 | size_density |               0.362 |                   0.399 |   0.498 |       0.368 |      0.475 |          0.511 |              0.469 |                  0.476 |          -5.265 |           -0.442 |          0.001 |       0.471 |           0.437 |         0.004 |         0.013 |
| qmd_cm                    |      273 | size_density |               0.105 |                   0.102 |   0.379 |       0.403 |      0.418 |          0.404 |              0.411 |                  0.403 |          -0.035 |           -0.045 |          0.042 |       0.188 |           0.19  |         0.109 |        -0.565 |
| small_stem_density_log    |      419 | understory   |               0.313 |                   0.354 |   0.294 |       0.341 |      0.192 |          0.33  |              0.193 |                  0.318 |          -0.758 |           -0.001 |          0.277 |       0.269 |           0.326 |         0.278 |         0.33  |

## pnw_cms

Per-target metric: **r2**; 11 targets.

| target                    |   n_test | group        |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   lidr_std |   lidr_std+loc |   lidr_std_terrain |   lidr_std_terrain+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:--------------------------|---------:|:-------------|--------------------:|------------------------:|--------:|------------:|-----------:|---------------:|-------------------:|-----------------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| live_ba_m2ha              |      640 | basal_area   |               0.507 |                   0.506 |   0.709 |       0.689 |      0.713 |          0.735 |              0.722 |                  0.736 |          -0.418 |            0.143 |          0.162 |       0.285 |           0.259 |         0.157 |         0.112 |
| snag_ba_m2ha              |      640 | basal_area   |               0.096 |                   0.082 |   0.09  |       0.07  |      0.091 |          0.08  |              0.084 |                  0.072 |          -1.228 |           -0.212 |          0.021 |       0.02  |           0.025 |         0.003 |         0.015 |
| conifer_ba_fraction       |      611 | composition  |               0.254 |                   0.257 |   0.398 |       0.417 |      0.045 |          0.154 |              0.075 |                  0.156 |          -0.442 |            0.071 |          0.13  |       0.137 |           0.162 |         0.126 |         0.164 |
| height_sd_m               |      411 | height       |               0.464 |                   0.467 |   0.758 |       0.736 |      0.751 |          0.773 |              0.75  |                  0.77  |          -0.598 |            0.055 |          0.045 |       0.364 |           0.332 |        -0.002 |        -0.02  |
| lorey_height_m            |      440 | height       |               0.554 |                   0.574 |   0.802 |       0.791 |      0.832 |          0.845 |              0.832 |                  0.845 |          -0.43  |            0.083 |          0.181 |       0.391 |           0.385 |         0.085 |         0.127 |
| max_height_m              |      463 | height       |               0.574 |                   0.589 |   0.79  |       0.781 |      0.815 |          0.824 |              0.815 |                  0.823 |          -0.437 |            0.098 |          0.174 |       0.418 |           0.406 |         0.091 |         0.096 |
| top_height_m              |      463 | height       |               0.598 |                   0.616 |   0.836 |       0.821 |      0.82  |          0.833 |              0.821 |                  0.833 |          -0.52  |            0.072 |          0.189 |       0.39  |           0.374 |         0.078 |         0.098 |
| ba_gini                   |      553 | size_density |               0.229 |                   0.248 |   0.4   |       0.389 |      0.383 |          0.444 |              0.39  |                  0.431 |          -0.763 |           -0.112 |          0.008 |       0.192 |           0.206 |         0.024 |        -0.048 |
| large_tree_density_per_ha |      640 | size_density |               0.429 |                   0.42  |   0.611 |       0.59  |      0.544 |          0.567 |              0.555 |                  0.569 |          -0.883 |           -0.021 |          0.075 |       0.242 |           0.217 |         0.064 |        -0.051 |
| live_tree_density_per_ha  |      640 | size_density |               0.244 |                   0.2   |   0.428 |       0.407 |      0.364 |          0.394 |              0.366 |                  0.387 |          -0.764 |           -0.103 |         -0.037 |       0.082 |           0.018 |         0.018 |        -0.022 |
| qmd_cm                    |      586 | size_density |               0.457 |                   0.451 |   0.656 |       0.644 |      0.695 |          0.718 |              0.696 |                  0.716 |          -0.72  |           -0.013 |          0.082 |       0.36  |           0.307 |         0.086 |         0.044 |
