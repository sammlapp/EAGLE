# Per-target results

Test rows of the spatial hold-out, all-classes scenario (min_count 1). Multiclass: one-vs-rest F1 per class; multilabel: AUROC per species; regression: R2 per target. `n_test` = positive (or, for regression, all) test rows. Task-level scores: `summary.md`.

## nlcd

Per-target metric: **f1**; 15 targets.

| target                       |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   naip_clay_nlcd |   satclip_l10 |   satclip_l40 |
|:-----------------------------|---------:|--------------------:|------------------------:|--------:|------------:|----------------:|-----------------:|---------------:|------------:|----------------:|-----------------:|--------------:|--------------:|
| Barren Land                  |        8 |               0.353 |                   0.286 |   0     |       0     |           0     |            0     |          0.125 |       0.333 |           0.333 |            0.381 |         0     |         0     |
| Cultivated Crops             |       46 |               0.837 |                   0.791 |   0.393 |       0.367 |           0.329 |            0.364 |          0.333 |       0.742 |           0.711 |            0.8   |         0.381 |         0.448 |
| Deciduous Forest             |       29 |               0.548 |                   0.486 |   0.204 |       0.353 |           0.226 |            0.205 |          0.256 |       0.426 |           0.485 |            0.444 |         0.222 |         0.118 |
| Developed, High Intensity    |       11 |               0.667 |                   0.643 |   0.118 |       0.235 |           0     |            0     |          0     |       0.421 |           0.5   |            0.457 |         0.069 |         0     |
| Developed, Low Intensity     |       19 |               0.286 |                   0.294 |   0.182 |       0.182 |           0.071 |            0.154 |          0.256 |       0.343 |           0.16  |            0.188 |         0.13  |         0.108 |
| Developed, Medium Intensity  |       20 |               0.596 |                   0.558 |   0.478 |       0.458 |           0.19  |            0.154 |          0.216 |       0.45  |           0.545 |            0.364 |         0.143 |         0.258 |
| Developed, Open Space        |       40 |               0.393 |                   0.204 |   0.148 |       0.245 |           0.163 |            0.158 |          0.089 |       0.254 |           0.396 |            0.405 |         0.125 |         0     |
| Emergent Herbaceous Wetlands |       31 |               0.571 |                   0.407 |   0.246 |       0.222 |           0.062 |            0.185 |          0.107 |       0.536 |           0.473 |            0.596 |         0.23  |         0     |
| Evergreen Forest             |       53 |               0.793 |                   0.646 |   0.652 |       0.541 |           0.286 |            0.364 |          0.257 |       0.609 |           0.679 |            0.61  |         0.316 |         0.237 |
| Grassland/Herbaceous         |       57 |               0.634 |                   0.538 |   0.4   |       0.465 |           0.278 |            0.393 |          0.325 |       0.484 |           0.545 |            0.583 |         0.372 |         0.359 |
| Mixed Forest                 |       27 |               0.415 |                   0.196 |   0.369 |       0.317 |           0.171 |            0.1   |          0.197 |       0.387 |           0.314 |            0.377 |         0.129 |         0.189 |
| Open Water                   |       19 |               0.78  |                   0.762 |   0.293 |       0.25  |           0.176 |            0.087 |          0     |       0.605 |           0.564 |            0.55  |         0     |         0     |
| Pasture/Hay                  |       24 |               0.536 |                   0.52  |   0.207 |       0.214 |           0.035 |            0.062 |          0.16  |       0.423 |           0.377 |            0.44  |         0.045 |         0     |
| Shrub/Scrub                  |       46 |               0.564 |                   0.524 |   0.306 |       0.338 |           0.265 |            0.295 |          0.388 |       0.595 |           0.627 |            0.568 |         0.416 |         0.411 |
| Woody Wetlands               |       18 |               0.588 |                   0.278 |   0.357 |       0.241 |           0.103 |            0.308 |          0.212 |       0.512 |           0.408 |            0.391 |         0.213 |         0.2   |

## nlcd_level1

Per-target metric: **f1**; 8 targets.

| target             |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-------------------|---------:|--------------------:|------------------------:|--------:|------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Barren             |        8 |               0.286 |                   0.414 |   0     |       0     |           0     |            0     |          0.143 |       0.333 |           0.387 |         0     |         0     |
| Developed          |       90 |               0.81  |                   0.821 |   0.503 |       0.539 |           0.37  |            0.452 |          0.235 |       0.795 |           0.77  |         0.27  |         0.269 |
| Forest             |      109 |               0.769 |                   0.812 |   0.763 |       0.751 |           0.383 |            0.463 |          0.253 |       0.778 |           0.756 |         0.379 |         0.392 |
| Herbaceous         |       57 |               0.613 |                   0.672 |   0.386 |       0.427 |           0.278 |            0.364 |          0.395 |       0.524 |           0.518 |         0.336 |         0.357 |
| Planted/Cultivated |       70 |               0.761 |                   0.817 |   0.558 |       0.628 |           0.366 |            0.389 |          0.406 |       0.778 |           0.775 |         0.422 |         0.425 |
| Shrubland          |       46 |               0.478 |                   0.526 |   0.321 |       0.409 |           0.265 |            0.3   |          0.356 |       0.627 |           0.529 |         0.314 |         0.312 |
| Water              |       20 |               0.75  |                   0.78  |   0.293 |       0.154 |           0.171 |            0.083 |          0.043 |       0.636 |           0.578 |         0.111 |         0.107 |
| Wetlands           |       49 |               0.687 |                   0.745 |   0.311 |       0.418 |           0.272 |            0.247 |          0.304 |       0.527 |           0.467 |         0.301 |         0.327 |

## nlcd_forest

Per-target metric: **f1**; 2 targets.

| target     |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-----------|---------:|--------------------:|------------------------:|--------:|------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Forest     |      109 |               0.854 |                   0.85  |   0.827 |       0.818 |           0.376 |            0.206 |          0.427 |       0.8   |           0.774 |         0.522 |         0.589 |
| Non-forest |      322 |               0.944 |                   0.942 |   0.933 |       0.932 |           0.815 |            0.851 |          0.723 |       0.927 |           0.909 |         0.757 |         0.779 |

## pnw_cms_species

Per-target metric: **f1**; 16 targets.

| target                   |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-------------------------|---------:|--------------------:|------------------------:|--------:|------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Abies concolor           |        4 |               0.333 |                   0.231 |   0.333 |       0.214 |           0.2   |            0.571 |          0     |       0.176 |           0.108 |         0.154 |         0.145 |
| Abies grandis            |       26 |               0.075 |                   0.208 |   0.162 |       0.105 |           0.048 |            0.171 |          0.333 |       0     |           0.051 |         0     |         0.043 |
| Abies lasiocarpa         |        2 |               0     |                   0     |   0     |       0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Acer macrophyllum        |        7 |               0.24  |                   0.276 |   0.273 |       0.216 |           0.087 |            0     |          0     |       0.103 |           0.118 |         0.057 |         0.114 |
| Alnus rubra              |        8 |               0.267 |                   0.233 |   0.414 |       0.286 |           0     |            0     |          0.162 |       0.027 |           0.065 |         0     |         0.083 |
| Chamaecyparis lawsoniana |        2 |               0     |                   0     |   0     |       0     |           0     |            0     |          0     |       0.057 |           0     |         0     |         0     |
| Juniperus occidentalis   |       27 |               0.812 |                   0.794 |   0.755 |       0.821 |           0.857 |            0.108 |          0.678 |       0.852 |           0.881 |         0.554 |         0.857 |
| Larix occidentalis       |        3 |               0.286 |                   0.222 |   0     |       0     |           0     |            0.333 |          0     |       0.333 |           0.133 |         0     |         0     |
| Lithocarpus densiflorus  |        9 |               0     |                   0     |   0     |       0     |           0     |            0     |          0     |       0.118 |           0.125 |         0.065 |         0     |
| Picea engelmannii        |        4 |               0.25  |                   0     |   0     |       0     |           0     |            0     |          0     |       0.267 |           0     |         0     |         0     |
| Pinus contorta           |       15 |               0.381 |                   0.4   |   0.522 |       0.24  |           0.333 |            0     |          0.154 |       0.231 |           0.167 |         0     |         0     |
| Pinus ponderosa          |       64 |               0.667 |                   0.591 |   0.561 |       0.495 |           0.617 |            0.614 |          0.268 |       0.411 |           0.411 |         0.233 |         0.294 |
| Pseudotsuga menziesii    |      259 |               0.67  |                   0.492 |   0.756 |       0.717 |           0.735 |            0.811 |          0.326 |       0.42  |           0.412 |         0     |         0.067 |
| Thuja plicata            |       22 |               0.182 |                   0.062 |   0.14  |       0.098 |           0     |            0     |          0.074 |       0     |           0.044 |         0     |         0     |
| Tsuga heterophylla       |       14 |               0.151 |                   0.145 |   0.2   |       0.147 |           0.105 |            0     |          0.094 |       0.041 |           0.098 |         0     |         0     |
| Umbellularia californica |        3 |               0     |                   0     |   0     |       0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |

## lfrdb_ecosys

Per-target metric: **f1**; 112 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         112 |  0.177 |     0 |     0 |    0.088 | 0.279 | 0.51  |                 50 |                 0.252 |
| alphaearth_center+loc |         112 |  0.184 |     0 |     0 |    0.073 | 0.327 | 0.567 |                 50 |                 0.233 |
| forpt                 |         109 |  0.078 |     0 |     0 |    0     | 0.125 | 0.267 |                 45 |                 0.126 |
| forpt+loc             |         109 |  0.136 |     0 |     0 |    0     | 0.211 | 0.423 |                 45 |                 0.157 |
| location_knn1         |         112 |  0.087 |     0 |     0 |    0     | 0.102 | 0.333 |                 50 |                 0.098 |
| location_knn10        |         112 |  0.069 |     0 |     0 |    0     | 0.042 | 0.285 |                 50 |                 0.122 |
| location_rff          |         112 |  0.032 |     0 |     0 |    0     | 0     | 0.073 |                 50 |                 0.044 |
| naip_clay             |          96 |  0.104 |     0 |     0 |    0     | 0.151 | 0.35  |                 50 |                 0.146 |
| naip_clay+loc         |          96 |  0.109 |     0 |     0 |    0     | 0.187 | 0.37  |                 50 |                 0.168 |
| satclip_l10           |         112 |  0.044 |     0 |     0 |    0     | 0     | 0.203 |                 50 |                 0.044 |
| satclip_l40           |         112 |  0.047 |     0 |     0 |    0     | 0     | 0.204 |                 50 |                 0.049 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                                                  | lowest                                                                                                                                                                                                                 |
|:----------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Temperate Pacific Tidal Salt and Brackish Marsh 0.75 (64); Northern & Central Native Ruderal Flooded & Swamp Forest 0.64 (21); Southeastern Ruderal Grassland & Shrubland 0.64 (87)                      | California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (89); Great Basin & Intermountain Introduced Annual and Biennial Forbland 0.00 (13) |
| alphaearth_center+loc | Temperate Pacific Tidal Salt and Brackish Marsh 0.75 (64); Southern Piedmont Dry Oak-(Pine) Forest 0.65 (228); California Coastal Redwood Forest 0.64 (89)                                               | California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); Great Basin Pinyon-Juniper Woodland 0.00 (26); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (89)                                 |
| forpt                 | California Coastal Redwood Forest 0.47 (86); Central Interior Highlands Calcareous Glade and Barrens 0.38 (24); Ozark-Ouachita Dry-Mesic Oak Forest 0.32 (68)                                            | California Annual Grassland 0.00 (12); California Northern Coastal Grassland 0.00 (11); Inter-Mountain Basins Montane Sagebrush Steppe 0.00 (40)                                                                       |
| forpt+loc             | Ozark-Ouachita Dry-Mesic Oak Forest 0.49 (68); Southern Atlantic Coastal Plain Maritime Forest 0.49 (16); California Coastal Redwood Forest 0.47 (86)                                                    | California Northern Coastal Grassland 0.00 (11); Inter-Mountain Basins Mixed Salt Desert Scrub 0.00 (88); Inter-Mountain Basins Montane Sagebrush Steppe 0.00 (40)                                                     |
| location_knn1         | Ozark-Ouachita Dry-Mesic Oak Forest 0.54 (68); Southern Atlantic Coastal Plain Maritime Forest 0.50 (16); Temperate Pacific Tidal Salt and Brackish Marsh 0.45 (64)                                      | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Mesic Chaparral 0.00 (41)                                                                                |
| location_knn10        | Temperate Pacific Tidal Salt and Brackish Marsh 0.81 (64); Southern California Coastal Scrub 0.57 (163); Ozark-Ouachita Dry-Mesic Oak Forest 0.50 (68)                                                   | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Maritime Chaparral 0.00 (10)                                                                             |
| location_rff          | Temperate Pacific Tidal Salt and Brackish Marsh 0.50 (64); Laurentian-Acadian Northern Hardwood Forest 0.30 (59); Atlantic Coastal Plain Streamhead Seepage Swamp-Pocosin-Baygall 0.21 (12)              | California Maritime Chaparral 0.00 (10); California Mesic Chaparral 0.00 (41); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10)                                                          |
| naip_clay             | Temperate Pacific Tidal Salt and Brackish Marsh 0.66 (64); California Coastal Redwood Forest 0.54 (89); Southern Piedmont Dry Oak-(Pine) Forest 0.46 (228)                                               | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10)                                      |
| naip_clay+loc         | Ozark-Ouachita Dry-Mesic Oak Forest 0.59 (68); California Coastal Redwood Forest 0.53 (89); Southern Atlantic Coastal Plain Maritime Forest 0.51 (16)                                                    | California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10); California Northern Coastal Grassland 0.00 (15); Great Basin & Intermountain Introduced Annual and Biennial Forbland 0.00 (13)         |
| satclip_l10           | North-Central Interior Dry-Mesic Oak Forest and Woodland 0.36 (43); Southern California Coastal Scrub 0.28 (163); Temperate Pacific Tidal Salt and Brackish Marsh 0.24 (64)                              | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10)                                      |
| satclip_l40           | North-Central Interior Dry-Mesic Oak Forest and Woodland 0.43 (43); Southern Atlantic Coastal Plain Maritime Forest 0.42 (16); Atlantic Coastal Plain Streamhead Seepage Swamp-Pocosin-Baygall 0.27 (12) | California Annual Grassland 0.00 (12); California Coastal Live Oak Woodland and Savanna 0.00 (40); California Lower Montane Blue Oak-Foothill Pine Woodland and Savanna 0.00 (10)                                      |

## lfrdb_nvc_group

Per-target metric: **f1**; 114 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         114 |  0.148 |     0 |     0 |    0.063 | 0.221 | 0.401 |                 56 |                 0.192 |
| alphaearth_center+loc |         114 |  0.153 |     0 |     0 |    0.026 | 0.286 | 0.4   |                 56 |                 0.201 |
| forpt                 |         111 |  0.08  |     0 |     0 |    0     | 0.129 | 0.23  |                 49 |                 0.112 |
| forpt+loc             |         111 |  0.122 |     0 |     0 |    0     | 0.231 | 0.375 |                 49 |                 0.148 |
| location_knn1         |         114 |  0.095 |     0 |     0 |    0     | 0.147 | 0.344 |                 56 |                 0.083 |
| location_knn10        |         114 |  0.06  |     0 |     0 |    0     | 0.033 | 0.239 |                 56 |                 0.08  |
| location_rff          |         114 |  0.053 |     0 |     0 |    0     | 0.025 | 0.163 |                 56 |                 0.057 |
| naip_clay             |         100 |  0.087 |     0 |     0 |    0     | 0.112 | 0.279 |                 56 |                 0.114 |
| naip_clay+loc         |         100 |  0.101 |     0 |     0 |    0     | 0.154 | 0.342 |                 56 |                 0.139 |
| satclip_l10           |         114 |  0.043 |     0 |     0 |    0     | 0     | 0.163 |                 56 |                 0.034 |
| satclip_l40           |         114 |  0.04  |     0 |     0 |    0     | 0     | 0.17  |                 56 |                 0.037 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                | lowest                                                                                                                                                                                   |
|:----------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Temperate Pacific Tidal Salt & Brackish Marsh 0.75 (65); Southern Great Plains Tallgrass Prairie 0.69 (16); Southeastern Ruderal Grassland & Shrubland 0.62 (83)       | California Broadleaf Forest & Woodland 0.00 (100); California Ruderal Scrub 0.00 (43); California North Coastal & Mesic Scrub 0.00 (48)                                                  |
| alphaearth_center+loc | Temperate Pacific Tidal Salt & Brackish Marsh 0.82 (65); Southeastern Ruderal Grassland & Shrubland 0.68 (83); California Coastal Redwood Forest 0.58 (80)             | Intermountain Basins Cliff Scree & Badland Sparse Vegetation 0.00 (52); Intermountain Mountain Big Sagebrush Shrubland & Steppe 0.00 (54); Intermountain Semi-Desert Grassland 0.00 (52) |
| forpt                 | California Coastal Redwood Forest 0.44 (79); Central & Southern California Coastal Sage Scrub 0.37 (145); Chinkapin Oak-Shumard Oak-Blue Ash Alkaline Forest 0.29 (49) | Appalachian & Interior Mesic Forest 0.00 (28); Intermountain Shadscale - Saltbush Scrub 0.00 (69); Mesic Longleaf Pine Flatwoods-Spodosol Woodland 0.00 (11)                             |
| forpt+loc             | California Coastal Redwood Forest 0.51 (79); Live Oak - Hickory - Palmetto Forest 0.47 (16); Southeastern Ruderal Grassland & Shrubland 0.45 (65)                      | Appalachian Oak / Chestnut Forest 0.00 (54); California Maritime Chaparral 0.00 (12); Laurentian & Acadian Pine - Oak Forest & Woodland 0.00 (29)                                        |
| location_knn1         | Temperate Pacific Tidal Salt & Brackish Marsh 0.47 (65); Central & Southern California Coastal Sage Scrub 0.38 (159); Live Oak - Hickory - Palmetto Forest 0.36 (16)   | California Annual Grassland 0.00 (12); California Mesic & Pre-montane Chaparral 0.00 (41); California Native Perennial Grassland 0.00 (16)                                               |
| location_knn10        | Temperate Pacific Tidal Salt & Brackish Marsh 0.81 (65); Live Oak - Hickory - Palmetto Forest 0.37 (16); California Xeric Chaparral 0.33 (117)                         | California Annual Grassland 0.00 (12); California Mesic & Pre-montane Chaparral 0.00 (41); California Maritime Chaparral 0.00 (14)                                                       |
| location_rff          | Temperate Pacific Tidal Salt & Brackish Marsh 0.51 (65); Laurentian & Acadian Hardwood Forest 0.31 (62); Mesic Longleaf Pine Flatwoods-Spodosol Woodland 0.28 (11)     | Appalachian & Interior Mesic Forest 0.00 (28); Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12)                                                        |
| naip_clay             | Temperate Pacific Tidal Salt & Brackish Marsh 0.74 (65); California Coastal Redwood Forest 0.51 (80); Live Oak - Hickory - Palmetto Forest 0.41 (16)                   | Appalachian & Interior Mesic Forest 0.00 (28); Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12)                                                        |
| naip_clay+loc         | Temperate Pacific Tidal Salt & Brackish Marsh 0.80 (65); Southeastern Native Ruderal Forest 0.51 (198); California Coastal Redwood Forest 0.49 (80)                    | Appalachian & Interior Mesic Forest 0.00 (28); Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12)                                                        |
| satclip_l10           | Mesic Longleaf Pine Flatwoods-Spodosol Woodland 0.38 (11); Live Oak - Hickory - Palmetto Forest 0.25 (16); Central & Southern California Coastal Sage Scrub 0.24 (159) | Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                                                    |
| satclip_l40           | Southern Great Plains Tallgrass Prairie 0.52 (16); Live Oak - Hickory - Palmetto Forest 0.44 (16); California Conifer Forest & Woodland 0.20 (43)                      | Appalachian Oak / Chestnut Forest 0.00 (73); California Annual Grassland 0.00 (12); California Broadleaf Forest & Woodland 0.00 (100)                                                    |

## nps_vmi_macrogroup

Per-target metric: **f1**; 57 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          57 |  0.281 |     0 | 0.071 |    0.231 | 0.444 | 0.624 |                 39 |                 0.321 |
| alphaearth_center+loc |          57 |  0.297 |     0 | 0.085 |    0.267 | 0.5   | 0.63  |                 39 |                 0.333 |
| forpt                 |          55 |  0.162 |     0 | 0     |    0.127 | 0.238 | 0.395 |                 39 |                 0.205 |
| forpt+loc             |          55 |  0.241 |     0 | 0     |    0.174 | 0.362 | 0.583 |                 39 |                 0.29  |
| location_knn1         |          57 |  0.191 |     0 | 0     |    0.047 | 0.25  | 0.498 |                 39 |                 0.216 |
| location_knn10        |          57 |  0.14  |     0 | 0     |    0     | 0.204 | 0.44  |                 39 |                 0.189 |
| location_rff          |          57 |  0.112 |     0 | 0     |    0.021 | 0.152 | 0.276 |                 39 |                 0.142 |
| naip_clay             |          57 |  0.232 |     0 | 0.032 |    0.173 | 0.41  | 0.567 |                 39 |                 0.262 |
| naip_clay+loc         |          57 |  0.243 |     0 | 0.049 |    0.203 | 0.361 | 0.57  |                 39 |                 0.278 |
| satclip_l10           |          57 |  0.089 |     0 | 0     |    0     | 0.088 | 0.204 |                 39 |                 0.116 |
| satclip_l40           |          57 |  0.118 |     0 | 0     |    0     | 0.138 | 0.421 |                 39 |                 0.143 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                            | lowest                                                                                                                                                                        |
|:----------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Madrean Foothills Evergreen Woodland 0.91 (58); Chihuahuan Semi-desert Grassland 0.89 (51); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.80 (17)                 | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (31); Central Midwest Oak Forest, Woodland & Savanna 0.00 (30)              |
| alphaearth_center+loc | Madrean Foothills Evergreen Woodland 0.92 (58); Chihuahuan Semi-desert Grassland 0.90 (51); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.73 (17)                 | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Oak Forest, Woodland & Savanna 0.00 (30); Central Midwest Mesic Forest 0.00 (49)                    |
| forpt                 | Madrean Foothills Evergreen Woodland 0.60 (53); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.59 (17); Southeastern Coastal Plain Evergreen Oak Forest 0.54 (257) | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (26); Central Midwest Oak Forest, Woodland & Savanna 0.00 (17)              |
| forpt+loc             | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.91 (17); Madrean Foothills Evergreen Woodland 0.89 (53); Chihuahuan Semi-desert Grassland 0.75 (47)                 | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (26); Central Midwest Oak Forest, Woodland & Savanna 0.00 (17)              |
| location_knn1         | Madrean Foothills Evergreen Woodland 0.96 (58); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Chihuahuan Semi-desert Grassland 0.90 (51)                 | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Lowlands Tallgrass Prairie 0.00 (31); Central Midwest Mesic Forest 0.00 (49)                                |
| location_knn10        | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Chihuahuan Semi-desert Grassland 0.81 (51); Madrean Foothills Evergreen Woodland 0.78 (58)                 | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Oak Forest, Woodland & Savanna 0.00 (30); Central Midwest Mesic Forest 0.00 (49)                    |
| location_rff          | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.88 (17); Madrean Foothills Evergreen Woodland 0.83 (58); Chihuahuan Semi-desert Grassland 0.65 (51)                 | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Interior Oak - Pine Forest & Woodland 0.00 (64); Central Midwest Mesic Forest 0.00 (49)                     |
| naip_clay             | Madrean Foothills Evergreen Woodland 0.83 (58); Chihuahuan Semi-desert Grassland 0.77 (51); Central Interior Oak - Pine Forest & Woodland 0.60 (64)                                | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Midwest Mesic Forest 0.00 (49); Eastern North American-Great Plains Shallow Water Wetland 0.00 (11)         |
| naip_clay+loc         | Madrean Foothills Evergreen Woodland 0.88 (58); Chihuahuan Semi-desert Grassland 0.84 (51); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.83 (17)                 | Central Midwest Mesic Forest 0.00 (49); Central Lowlands Tallgrass Prairie 0.00 (31); Eastern North American-Great Plains Shallow Water Wetland 0.00 (11)                     |
| satclip_l10           | Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.94 (17); Southeastern Coastal Plain Evergreen Oak Forest 0.61 (257); Madrean Foothills Evergreen Woodland 0.48 (58) | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Atlantic-Gulf Coastal Plain Wet Prairie & Freshwater Marsh 0.00 (138); Central Hardwood Floodplain Forest 0.00 (46) |
| satclip_l40           | Madrean Foothills Evergreen Woodland 0.85 (58); Warm Desert Lowland Freshwater Marsh, Wet Meadow & Shrubland 0.69 (17); Longleaf Pine Woodland 0.51 (155)                          | Atlantic & Gulf Coastal Tidal Freshwater Marsh 0.00 (10); Central Hardwood Floodplain Forest 0.00 (46); Central Interior Oak - Pine Forest & Woodland 0.00 (64)               |

## nps_vmi_group

Per-target metric: **f1**; 96 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          96 |  0.251 |     0 |     0 |    0.197 | 0.42  | 0.623 |                 52 |                 0.329 |
| alphaearth_center+loc |          96 |  0.229 |     0 |     0 |    0.154 | 0.379 | 0.618 |                 52 |                 0.311 |
| forpt                 |          94 |  0.12  |     0 |     0 |    0.058 | 0.195 | 0.304 |                 51 |                 0.154 |
| forpt+loc             |          94 |  0.173 |     0 |     0 |    0.083 | 0.284 | 0.493 |                 51 |                 0.259 |
| location_knn1         |          96 |  0.128 |     0 |     0 |    0     | 0.189 | 0.405 |                 52 |                 0.161 |
| location_knn10        |          96 |  0.106 |     0 |     0 |    0     | 0.172 | 0.429 |                 52 |                 0.166 |
| location_rff          |          96 |  0.07  |     0 |     0 |    0     | 0.053 | 0.264 |                 52 |                 0.11  |
| naip_clay             |          96 |  0.183 |     0 |     0 |    0.114 | 0.259 | 0.48  |                 52 |                 0.23  |
| naip_clay+loc         |          96 |  0.174 |     0 |     0 |    0.078 | 0.263 | 0.439 |                 52 |                 0.236 |
| satclip_l10           |          96 |  0.064 |     0 |     0 |    0     | 0     | 0.211 |                 52 |                 0.1   |
| satclip_l40           |          96 |  0.059 |     0 |     0 |    0     | 0.04  | 0.211 |                 52 |                 0.093 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                         | lowest                                                                                                                                                                     |
|:----------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Chihuahuan Semi-desert Lowland Grassland 0.93 (15); Madrean Pinyon - Juniper Woodland 0.89 (47); Chihuahuan Desert Foothill-Piedmont Grassland 0.85 (19)                        | Central Tallgrass Prairie 0.00 (31); Eastern Freshwater Aquatic Vegetation 0.00 (11); Midwest Woodland & Savanna 0.00 (28)                                                 |
| alphaearth_center+loc | Chihuahuan Semi-desert Lowland Grassland 0.93 (15); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.91 (17); Madrean Pinyon - Juniper Woodland 0.90 (47)                     | Central Tallgrass Prairie 0.00 (31); Eastern Freshwater Aquatic Vegetation 0.00 (11); North-Central Beech - Maple - Basswood Forest 0.00 (49)                              |
| forpt                 | Warm Desert Riparian Low Bosque & Shrubland 0.60 (17); Madrean Pinyon - Juniper Woodland 0.49 (44); Great Plains Cottonwood - Willow Floodplain Forest 0.48 (104)               | Chihuahuan Semi-desert Lowland Grassland 0.00 (15); Central Tallgrass Prairie 0.00 (26); Eastern Freshwater Marsh 0.00 (11)                                                |
| forpt+loc             | Warm Desert Riparian Low Bosque & Shrubland 0.91 (17); Madrean Pinyon - Juniper Woodland 0.82 (44); Chihuahuan Semi-desert Lowland Grassland 0.75 (15)                          | Central Tallgrass Prairie 0.00 (26); Eastern Freshwater Aquatic Vegetation 0.00 (10); Midwest Woodland & Savanna 0.00 (15)                                                 |
| location_knn1         | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Madrean Pinyon - Juniper Woodland 0.85 (47); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.79 (17)                  | Chihuahuan Semi-desert Lowland Grassland 0.00 (15); Central Tallgrass Prairie 0.00 (31); Eastern Riverine Sand-Gravel Bar 0.00 (36)                                        |
| location_knn10        | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.89 (17); Madrean Pinyon - Juniper Woodland 0.69 (47)                  | Chihuahuan Semi-desert Lowland Grassland 0.00 (15); Central Tallgrass Prairie 0.00 (31); Eastern Ruderal Wet Meadow & Marsh 0.00 (33)                                      |
| location_rff          | Madrean Pinyon - Juniper Woodland 0.83 (47); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.70 (17); Warm Desert Riparian Low Bosque & Shrubland 0.69 (17)                  | Central Interior-Northeast Floodplain Forest 0.00 (27); Central Tallgrass Prairie 0.00 (31); Eastern Riverine Sand-Gravel Bar 0.00 (36)                                    |
| naip_clay             | Madrean Pinyon - Juniper Woodland 0.90 (47); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.88 (17); Chihuahuan Desert Foothill-Piedmont Grassland 0.77 (19)                | Eastern Freshwater Aquatic Vegetation 0.00 (11); North-Central Beech - Maple - Basswood Forest 0.00 (49); Midwest Wet Prairie, Wet Meadow & Shrub Swamp 0.00 (16)          |
| naip_clay+loc         | Chihuahuan Gypsophilous Grassland & Desert Scrub 0.94 (17); Madrean Pinyon - Juniper Woodland 0.83 (47); Warm Desert Riparian Low Bosque & Shrubland 0.83 (17)                  | Central Tallgrass Prairie 0.00 (31); Eastern Freshwater Aquatic Vegetation 0.00 (11); Midwest Wet Prairie, Wet Meadow & Shrub Swamp 0.00 (16)                              |
| satclip_l10           | Warm Desert Riparian Low Bosque & Shrubland 0.94 (17); Chihuahuan Gypsophilous Grassland & Desert Scrub 0.89 (17); Madrean Encinal 0.65 (11)                                    | Atlantic & Gulf Coastal Interdunal Swale 0.00 (135); Central Appalachian-Northeast Oak Forest & Woodland 0.00 (21); Central Interior-Northeast Floodplain Forest 0.00 (27) |
| satclip_l40           | Chihuahuan Gypsophilous Grassland & Desert Scrub 0.89 (17); Warm Desert Riparian Low Bosque & Shrubland 0.69 (17); Mesic Longleaf Pine Flatwoods - Spodosol Woodland 0.55 (146) | Central Interior-Northeast Floodplain Forest 0.00 (27); Central Appalachian-Northeast Oak Forest & Woodland 0.00 (21); Chihuahuan Semi-desert Lowland Grassland 0.00 (15)  |

## vegbench_formation

Per-target metric: **f1**; 16 targets.

| target                                                 |   n_test |   alphaearth_center |   alphaearth_center+loc |   forpt |   forpt+loc |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:-------------------------------------------------------|---------:|--------------------:|------------------------:|--------:|------------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| Alpine Scrub, Forb Meadow, and Grassland               |        1 |               0     |                   0     |   0     |       0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Benthic Macroalgae Saltwater Vegetation                |        1 |               0     |                   0     |   0     |       0     |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Cool Semi-Desert Scrub and Grassland                   |      275 |               0.57  |                   0.584 |   0.205 |       0.47  |           0.284 |            0.313 |          0.249 |       0.54  |           0.546 |         0.411 |         0.393 |
| Cool Temperate Forest                                  |      450 |               0.628 |                   0.592 |   0.576 |       0.294 |           0.293 |            0.355 |          0.107 |       0.51  |           0.505 |         0.043 |         0.004 |
| Freshwater Aquatic Vegetation                          |        4 |               0.067 |                   0.118 |   0     |       0.154 |           0     |            0     |          0.154 |       0.042 |           0.154 |         0.364 |         0.078 |
| Mediterranean Cliff, Scree, and Rock Vegetation        |        8 |               0.065 |                   0.032 |   0.015 |       0.031 |           0     |            0     |          0     |       0     |           0     |         0     |         0     |
| Mediterranean Grassland and Forb Meadow                |      132 |               0.527 |                   0.562 |   0.203 |       0.24  |           0.129 |            0.099 |          0.229 |       0.195 |           0.351 |         0.012 |         0.073 |
| Mediterranean Scrub                                    |      536 |               0.553 |                   0.533 |   0.498 |       0.489 |           0.386 |            0.469 |          0.176 |       0.482 |           0.467 |         0.381 |         0.211 |
| Temperate Flooded and Swamp Forest                     |      393 |               0.558 |                   0.596 |   0.433 |       0.34  |           0.28  |            0.22  |          0.145 |       0.424 |           0.444 |         0.008 |         0.097 |
| Temperate Grassland, Meadow, and Shrubland             |      310 |               0.396 |                   0.256 |   0.072 |       0.007 |           0.202 |            0.274 |          0.11  |       0.271 |           0.291 |         0.105 |         0     |
| Temperate and Boreal Bog and Fen                       |        6 |               0.025 |                   0.049 |   0.008 |       0.01  |           0     |            0     |          0.025 |       0.039 |           0.042 |         0.017 |         0.02  |
| Temperate and Boreal Freshwater Marsh                  |      132 |               0.335 |                   0.392 |   0.092 |       0.122 |           0.131 |            0.125 |          0.02  |       0.177 |           0.176 |         0.014 |         0.054 |
| Temperate and Boreal Salt Marsh                        |       53 |               0.344 |                   0.312 |   0.213 |       0.196 |           0.046 |            0.05  |          0.12  |       0.341 |           0.427 |         0.029 |         0.243 |
| Temperate and Boreal Scrub and Herb Coastal Vegetation |       82 |               0.41  |                   0.411 |   0.17  |       0.264 |           0.143 |            0.342 |          0.192 |       0.338 |           0.355 |         0.194 |         0.057 |
| Warm Semi-Desert Scrub and Grassland                   |       74 |               0.327 |                   0.261 |   0.14  |       0.213 |           0.059 |            0.168 |          0.125 |       0.335 |           0.33  |         0.119 |         0.092 |
| Warm Temperate Forest                                  |      820 |               0.572 |                   0.523 |   0.436 |       0.317 |           0.421 |            0.4   |          0.247 |       0.417 |           0.449 |         0.002 |         0.227 |

## vegbench_division

Per-target metric: **f1**; 21 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          21 |  0.325 | 0.034 | 0.144 |    0.411 | 0.504 | 0.564 |                 16 |                 0.408 |
| alphaearth_center+loc |          21 |  0.338 | 0.033 | 0.164 |    0.37  | 0.53  | 0.579 |                 16 |                 0.418 |
| forpt                 |          21 |  0.211 | 0     | 0.083 |    0.199 | 0.299 | 0.443 |                 16 |                 0.276 |
| forpt+loc             |          21 |  0.236 | 0     | 0.041 |    0.246 | 0.438 | 0.467 |                 16 |                 0.306 |
| location_knn1         |          21 |  0.144 | 0     | 0     |    0.143 | 0.212 | 0.308 |                 16 |                 0.189 |
| location_knn10        |          21 |  0.169 | 0     | 0     |    0.157 | 0.329 | 0.383 |                 16 |                 0.221 |
| location_rff          |          21 |  0.115 | 0     | 0.023 |    0.076 | 0.153 | 0.269 |                 16 |                 0.142 |
| naip_clay             |          21 |  0.222 | 0     | 0.066 |    0.196 | 0.352 | 0.442 |                 16 |                 0.29  |
| naip_clay+loc         |          21 |  0.216 | 0     | 0.067 |    0.162 | 0.349 | 0.41  |                 16 |                 0.268 |
| satclip_l10           |          21 |  0.078 | 0     | 0     |    0     | 0.122 | 0.27  |                 16 |                 0.101 |
| satclip_l40           |          21 |  0.079 | 0     | 0     |    0.027 | 0.105 | 0.231 |                 16 |                 0.101 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                                                         | lowest                                                                                                                                                                                                          |
|:----------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Temperate and Boreal Pacific Coastal Salt Marsh 0.60 (20); Western North America Warm Temperate Flooded and Swamp Forest 0.58 (262); Western North America Cool Temperate Forest 0.56 (320)                     | North American Introduced Evergreen Broadleaf and Conifer Forest 0.09 (22); Western North American Interior Alkali-Saline Wetland 0.14 (33); Vancouverian and Rocky Mountain Grassland and Shrubland 0.22 (200) |
| alphaearth_center+loc | Western North American Cool Semi-Desert Scrub and Grassland 0.62 (275); Temperate and Boreal Pacific Coastal Salt Marsh 0.59 (20); Western North America Cool Temperate Forest 0.58 (320)                       | North American Introduced Evergreen Broadleaf and Conifer Forest 0.12 (22); Western North American Interior Alkali-Saline Wetland 0.16 (33); Vancouverian and Rocky Mountain Grassland and Shrubland 0.21 (200) |
| forpt                 | Western North America Cool Temperate Forest 0.58 (304); California Scrub 0.49 (492); North American Intermountain Basins Scrub Woodland 0.44 (106)                                                              | Vancouverian and Rocky Mountain Grassland and Shrubland 0.08 (184); North American Introduced Evergreen Broadleaf and Conifer Forest 0.08 (21); Western North American Freshwater Marsh 0.13 (120)              |
| forpt+loc             | California Scrub 0.54 (492); Western North American Cool Semi-Desert Scrub and Grassland 0.50 (267); Madrean Forest and Woodland 0.47 (793)                                                                     | Vancouverian and Rocky Mountain Grassland and Shrubland 0.04 (184); Western North American Interior Alkali-Saline Wetland 0.07 (31); North American Introduced Evergreen Broadleaf and Conifer Forest 0.09 (21) |
| location_knn1         | Madrean Forest and Woodland 0.42 (820); California Scrub 0.39 (536); Western North America Warm Temperate Flooded and Swamp Forest 0.31 (262)                                                                   | North American Introduced Evergreen Broadleaf and Conifer Forest 0.00 (22); Western North American Interior Alkali-Saline Wetland 0.01 (33); Sonoran and Chihuahuan Semi-Desert Scrub and Grassland 0.06 (74)   |
| location_knn10        | California Scrub 0.47 (536); Madrean Forest and Woodland 0.40 (820); Temperate and Boreal Pacific Coastal Salt Marsh 0.38 (20)                                                                                  | North American Introduced Evergreen Broadleaf and Conifer Forest 0.00 (22); Western North American Interior Alkali-Saline Wetland 0.00 (33); California Grassland and Meadow 0.10 (132)                         |
| location_rff          | Western North American Cool Semi-Desert Scrub and Grassland 0.41 (275); Temperate and Boreal Pacific Coastal Salt Marsh 0.40 (20); North American Intermountain Basins Scrub Woodland 0.27 (108)                | Western North American Interior Alkali-Saline Wetland 0.00 (33); Western North America Cool Temperate Forest 0.02 (320); Western North American Freshwater Marsh 0.03 (132)                                     |
| naip_clay             | Western North American Cool Semi-Desert Scrub and Grassland 0.52 (275); Western North America Cool Temperate Forest 0.47 (320); Temperate and Boreal Pacific Coastal Salt Marsh 0.44 (20)                       | Western North American Interior Alkali-Saline Wetland 0.07 (33); North American Introduced Evergreen Broadleaf and Conifer Forest 0.08 (22); Western North American Freshwater Marsh 0.13 (132)                 |
| naip_clay+loc         | Western North American Cool Semi-Desert Scrub and Grassland 0.54 (275); Temperate and Boreal Pacific Coastal Salt Marsh 0.52 (20); North American Intermountain Basins Scrub Woodland 0.41 (108)                | Western North American Interior Alkali-Saline Wetland 0.02 (33); North American Introduced Evergreen Broadleaf and Conifer Forest 0.07 (22); Western North American Freshwater Marsh 0.09 (132)                 |
| satclip_l10           | Western North American Cool Semi-Desert Scrub and Grassland 0.34 (275); California Scrub 0.33 (536); North American Intermountain Basins Scrub Woodland 0.27 (108)                                              | California Grassland and Meadow 0.00 (132); Madrean Forest and Woodland 0.00 (820); Western North America Cool Temperate Forest 0.00 (320)                                                                      |
| satclip_l40           | Western North American Cool Semi-Desert Scrub and Grassland 0.34 (275); North American Intermountain Basins Scrub Woodland 0.26 (108); Western North America Warm Temperate Flooded and Swamp Forest 0.23 (262) | California Grassland and Meadow 0.00 (132); California Scrub 0.00 (536); Western North America Cool Temperate Forest 0.00 (320)                                                                                 |

## vegbench_macrogroup

Per-target metric: **f1**; 38 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          38 |  0.257 | 0.059 | 0.09  |    0.206 | 0.388 | 0.529 |                 32 |                 0.292 |
| alphaearth_center+loc |          38 |  0.263 | 0.034 | 0.146 |    0.268 | 0.382 | 0.489 |                 32 |                 0.297 |
| forpt                 |          38 |  0.152 | 0     | 0.028 |    0.102 | 0.264 | 0.387 |                 32 |                 0.178 |
| forpt+loc             |          38 |  0.195 | 0     | 0.084 |    0.157 | 0.279 | 0.404 |                 32 |                 0.228 |
| location_knn1         |          38 |  0.112 | 0     | 0     |    0.096 | 0.18  | 0.307 |                 32 |                 0.133 |
| location_knn10        |          38 |  0.131 | 0     | 0     |    0.096 | 0.228 | 0.367 |                 32 |                 0.155 |
| location_rff          |          38 |  0.086 | 0     | 0.008 |    0.044 | 0.128 | 0.238 |                 32 |                 0.093 |
| naip_clay             |          38 |  0.174 | 0     | 0.049 |    0.144 | 0.264 | 0.396 |                 32 |                 0.206 |
| naip_clay+loc         |          38 |  0.176 | 0     | 0.063 |    0.112 | 0.301 | 0.401 |                 32 |                 0.198 |
| satclip_l10           |          38 |  0.049 | 0     | 0     |    0.019 | 0.056 | 0.142 |                 32 |                 0.057 |
| satclip_l40           |          38 |  0.069 | 0     | 0     |    0.039 | 0.108 | 0.208 |                 32 |                 0.074 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                     | lowest                                                                                                                                                                             |
|:----------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Vancouverian Rainforest 0.64 (53); North American Pacific Coastal Salt Marsh 0.58 (20); Vancouverian Subalpine Forest 0.57 (76)                             | Cool Semi-Desert Alkali-Saline Wetlands 0.04 (11); Warm Interior Chaparral 0.07 (25); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.07 (22)                               |
| alphaearth_center+loc | Vancouverian Subalpine Forest 0.61 (76); Vancouverian Rainforest 0.59 (53); Southwestern North American Riparian, Flooded and Swamp Forest 0.55 (262)       | Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.03 (22); Western Cordilleran montane-boreal wet meadow 0.04 (13); Cool Semi-Desert Alkali-Saline Wetlands 0.07 (11)         |
| forpt                 | Vancouverian Rainforest 0.53 (51); Intermountain Basins Pinyon-Juniper Woodland 0.42 (106); Californian-Vancouverian Montane and Foothill Forest 0.39 (170) | Western Cordilleran montane-boreal wet meadow 0.00 (12); Western North America Vernal Pool 0.00 (11); Vancouverian Lowland Grassland and Shrubland 0.00 (42)                       |
| forpt+loc             | Vancouverian Subalpine Forest 0.54 (69); Vancouverian Rainforest 0.52 (51); California Forest and Woodland 0.44 (793)                                       | Warm Interior Chaparral 0.00 (23); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.03 (20); Introduced North American Mediterranean woodland and forest 0.06 (21)           |
| location_knn1         | California Forest and Woodland 0.37 (820); California Coastal Scrub 0.36 (246); Cool Semi-Desert Alkali-Saline Flats 0.31 (13)                              | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Rocky Mountain Subalpine and High Montane Conifer Forest 0.00 (14); Mojavean-Sonoran Desert Scrub 0.00 (39)                     |
| location_knn10        | California Coastal Scrub 0.44 (246); California Forest and Woodland 0.41 (820); Madrean Warm Semi-Desert Wash Woodland/Scrub 0.40 (26)                      | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Cool Semi-desert wash and disturbance scrub 0.00 (33); Mojavean-Sonoran Desert Scrub 0.00 (39)                                  |
| location_rff          | California Coastal Scrub 0.38 (246); Cool Semi-Desert Alkali-Saline Wetlands 0.30 (11); Vancouverian Subalpine Forest 0.27 (76)                             | North American Pacific Coastal Salt Marsh 0.00 (20); Western North American Temperate Grassland and Meadow 0.00 (58); Western North American Freshwater Marsh 0.00 (92)            |
| naip_clay             | Vancouverian Rainforest 0.48 (53); Cool Semi-Desert Alkali-Saline Flats 0.44 (13); Intermountain Basins Pinyon-Juniper Woodland 0.43 (108)                  | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.04 (22); Western North America Vernal Pool 0.04 (11)                     |
| naip_clay+loc         | Intermountain Basins Pinyon-Juniper Woodland 0.48 (108); Vancouverian Rainforest 0.47 (53); North American Pacific Coastal Salt Marsh 0.42 (20)             | Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11); Warm Semi-Desert/Mediterranean Alkali-Saline Wetland 0.00 (22); Western North American Temperate Grassland and Meadow 0.06 (58) |
| satclip_l10           | Western North American Freshwater Marsh 0.29 (92); Vancouverian Subalpine Forest 0.25 (76); Vancouverian Coastal Dune and Bluff 0.23 (82)                   | California Chaparral 0.00 (290); California Coastal Scrub 0.00 (246); California Forest and Woodland 0.00 (820)                                                                    |
| satclip_l40           | Vancouverian Subalpine Forest 0.26 (76); North American Pacific Coastal Salt Marsh 0.24 (20); Vancouverian Coastal Dune and Bluff 0.23 (82)                 | California Chaparral 0.00 (290); California Coastal Scrub 0.00 (246); Cool Semi-Desert Alkali-Saline Wetlands 0.00 (11)                                                            |

## vegbench_group

Per-target metric: **f1**; 73 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |          73 |  0.2   | 0.005 | 0.076 |    0.154 | 0.316 | 0.441 |                 53 |                 0.239 |
| alphaearth_center+loc |          73 |  0.188 | 0     | 0.045 |    0.162 | 0.3   | 0.425 |                 53 |                 0.221 |
| forpt                 |          72 |  0.125 | 0     | 0     |    0.076 | 0.18  | 0.358 |                 53 |                 0.163 |
| forpt+loc             |          72 |  0.157 | 0     | 0.048 |    0.106 | 0.231 | 0.391 |                 53 |                 0.176 |
| location_knn1         |          73 |  0.089 | 0     | 0     |    0.052 | 0.133 | 0.261 |                 53 |                 0.111 |
| location_knn10        |          73 |  0.078 | 0     | 0     |    0     | 0.083 | 0.296 |                 53 |                 0.101 |
| location_rff          |          73 |  0.052 | 0     | 0     |    0.021 | 0.057 | 0.181 |                 53 |                 0.053 |
| naip_clay             |          73 |  0.131 | 0     | 0.02  |    0.081 | 0.2   | 0.338 |                 53 |                 0.153 |
| naip_clay+loc         |          73 |  0.148 | 0     | 0.043 |    0.109 | 0.219 | 0.368 |                 53 |                 0.183 |
| satclip_l10           |          73 |  0.038 | 0     | 0     |    0     | 0.035 | 0.149 |                 53 |                 0.04  |
| satclip_l40           |          73 |  0.048 | 0     | 0     |    0     | 0.053 | 0.139 |                 53 |                 0.054 |

Highest and lowest f1 per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                                                                                                         | lowest                                                                                                                                                                               |
|:----------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Vancouverian hypermaritime lowland rainforest 0.65 (53); Vancouverian evergreen broadleaf and mixed forest 0.56 (43); Western Great Basin montane conifer woodland 0.55 (108)                   | Upland Vancouverian mixed woodland and forest 0.00 (25); Southwestern North American alkali marsh/seep vegetation 0.00 (15); Southern Vancouverian montane deciduous scrub 0.03 (19) |
| alphaearth_center+loc | Vancouverian hypermaritime lowland rainforest 0.67 (53); Vancouverian evergreen broadleaf and mixed forest 0.57 (43); Vancouverian mesic montane coniferous forest and woodland 0.56 (76)       | Rocky Mountain mesic subalpine forest and woodland 0.00 (14); Mojavean upper desert scrub 0.00 (30); Northern Great Basin semi-desert grassland group 0.00 (13)                      |
| forpt                 | Vancouverian hypermaritime lowland rainforest 0.65 (51); Californian evergreen coniferous forest and woodland 0.48 (274); Vancouverian evergreen broadleaf and mixed forest 0.47 (41)           | California annual herb/grass 0.00 (31); Californian mixed annual/perennial freshwater vernal pool / swale bottomland 0.00 (11); Californian montane chaparral 0.00 (35)              |
| forpt+loc             | Californian evergreen coniferous forest and woodland 0.53 (274); Great Basin cool semi-desert alkali basin group 0.52 (11); Vancouverian mesic montane coniferous forest and woodland 0.47 (69) | Californian maritime chaparral 0.00 (42); Mogollion Rim chaparral 0.00 (16); Southern Vancouverian montane deciduous scrub 0.00 (17)                                                 |
| location_knn1         | Californian evergreen coniferous forest and woodland 0.47 (286); Mogollion Rim chaparral 0.44 (16); Shadscale-saltbush cool semi-desert scrub 0.31 (13)                                         | California annual herb/grass 0.00 (32); Californian mixed annual/perennial freshwater vernal pool / swale bottomland 0.00 (11); Californian serpentine chaparral 0.00 (15)           |
| location_knn10        | Californian evergreen coniferous forest and woodland 0.52 (286); Vancouverian mesic montane coniferous forest and woodland 0.39 (76); Mogollion Rim chaparral 0.37 (16)                         | Arid West freshwater emergent marsh 0.00 (39); Californian maritime chaparral 0.00 (48); Californian pre-montane chaparral 0.00 (36)                                                 |
| location_rff          | Great Basin cool semi-desert alkali basin group 0.38 (11); Mojavean semi-desert wash scrub 0.26 (26); Californian evergreen coniferous forest and woodland 0.24 (286)                           | Arid West freshwater emergent marsh 0.00 (39); California perennial grassland 0.00 (33); Californian maritime chaparral 0.00 (48)                                                    |
| naip_clay             | Vancouverian hypermaritime lowland rainforest 0.44 (53); Western Great Basin montane conifer woodland 0.44 (108); Temperate Pacific tidal salt and brackish meadow 0.44 (20)                    | Mojavean upper desert scrub 0.00 (30); Southern Vancouverian montane deciduous scrub 0.00 (19); Great Basin cool semi-desert alkali basin group 0.00 (11)                            |
| naip_clay+loc         | Californian evergreen coniferous forest and woodland 0.53 (286); Shadscale-saltbush cool semi-desert scrub 0.51 (13); Vancouverian hypermaritime lowland rainforest 0.50 (53)                   | Western cordilleran montane-boreal mesic wet meadow 0.00 (13); Western Cordilleran montane deciduous scrub 0.00 (24); Vancouverian coastal deciduous scrub 0.00 (26)                 |
| satclip_l10           | Californian evergreen coniferous forest and woodland 0.46 (286); Great Basin cool semi-desert alkali basin group 0.25 (11); Vancouverian mesic montane coniferous forest and woodland 0.23 (76) | Arid West freshwater emergent marsh 0.00 (39); California Coastal evergreen bluff and dune scrub 0.00 (73); California annual herb/grass 0.00 (32)                                   |
| satclip_l40           | Mojavean semi-desert wash scrub 0.55 (26); Californian evergreen coniferous forest and woodland 0.55 (286); Shadscale-saltbush cool semi-desert scrub 0.29 (13)                                 | Arid West freshwater emergent marsh 0.00 (39); California annual herb/grass 0.00 (32); Californian maritime chaparral 0.00 (48)                                                      |

## bbs_occurrence

Per-target metric: **auroc**; 358 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         358 |  0.908 | 0.775 | 0.865 |    0.942 | 0.978 | 0.993 |                229 |                 0.896 |
| alphaearth_center+loc |         358 |  0.911 | 0.773 | 0.869 |    0.947 | 0.982 | 0.994 |                229 |                 0.898 |
| forpt                 |         358 |  0.689 | 0.471 | 0.6   |    0.713 | 0.802 | 0.88  |                229 |                 0.698 |
| forpt+loc             |         358 |  0.881 | 0.718 | 0.821 |    0.916 | 0.969 | 0.993 |                229 |                 0.871 |
| location_knn1         |         346 |  0.592 | 0.498 | 0.499 |    0.561 | 0.653 | 0.746 |                193 |                 0.609 |
| location_knn10        |         346 |  0.755 | 0.496 | 0.634 |    0.778 | 0.88  | 0.984 |                193 |                 0.789 |
| location_rff          |         358 |  0.873 | 0.718 | 0.822 |    0.907 | 0.969 | 0.992 |                229 |                 0.857 |
| naip_clay             |         353 |  0.86  | 0.709 | 0.812 |    0.907 | 0.953 | 0.977 |                228 |                 0.867 |
| naip_clay+loc         |         353 |  0.906 | 0.778 | 0.861 |    0.945 | 0.978 | 0.993 |                228 |                 0.897 |
| satclip_l10           |         358 |  0.884 | 0.731 | 0.836 |    0.914 | 0.97  | 0.993 |                229 |                 0.871 |
| satclip_l40           |         358 |  0.877 | 0.702 | 0.829 |    0.911 | 0.97  | 0.993 |                229 |                 0.869 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                                  | lowest                                                                                                 |
|:----------------------|:---------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------|
| alphaearth_center     | Olive Sparrow 1.00 (12); Lucy's Warbler 0.99 (14); California Towhee 0.99 (61)                           | Turkey Vulture 0.44 (21); Canada Goose 0.66 (82); Downy Woodpecker 0.67 (27)                           |
| alphaearth_center+loc | Olive Sparrow 1.00 (12); Lucy's Warbler 0.99 (14); Pacific Wren 0.99 (38)                                | Rock Pigeon 0.58 (12); Turkey Vulture 0.61 (21); Downy Woodpecker 0.64 (27)                            |
| forpt                 | Pacific Wren 0.96 (38); (Pacific-slope Flycatcher) Western Flycatcher 0.94 (45); Steller's Jay 0.94 (21) | Black-necked Stilt 0.34 (10); Osprey 0.37 (18); Bald Eagle 0.38 (11)                                   |
| forpt+loc             | California Towhee 0.99 (61); Blue-winged Teal 0.99 (18); Varied Thrush 0.99 (47)                         | Rock Pigeon 0.50 (12); Wild Turkey 0.61 (103); Northern Rough-winged Swallow 0.62 (74)                 |
| location_knn1         | Northern Cardinal 0.88 (769); Gambel's Quail 0.83 (21); White-throated Sparrow 0.82 (38)                 | Cedar Waxwing 0.49 (21); Loggerhead Shrike 0.49 (16); Red-tailed Hawk 0.49 (33)                        |
| location_knn10        | Pyrrhuloxia 0.99 (13); Mourning Warbler 0.99 (12); Lesser Nighthawk 0.99 (25)                            | Downy Woodpecker 0.48 (22); Wood Duck 0.50 (12); Pileated Woodpecker 0.52 (19)                         |
| location_rff          | Olive Sparrow 1.00 (12); California Towhee 0.99 (61); Chihuahuan Meadowlark 0.99 (19)                    | Rock Pigeon 0.34 (12); Red-tailed Hawk 0.53 (36); Double-crested Cormorant 0.54 (10)                   |
| naip_clay             | Blue-winged Teal 1.00 (18); Lucy's Warbler 0.99 (14); Sagebrush Sparrow 0.98 (49)                        | Turkey Vulture 0.46 (21); (Yellow-shafted Flicker) Northern Flicker 0.59 (17); Cedar Waxwing 0.61 (26) |
| naip_clay+loc         | Blue-winged Teal 1.00 (18); Olive Sparrow 1.00 (12); Lucy's Warbler 1.00 (14)                            | Rock Pigeon 0.62 (12); Turkey Vulture 0.62 (21); Great Horned Owl 0.66 (205)                           |
| satclip_l10           | Olive Sparrow 1.00 (12); Brown-crested Flycatcher 0.99 (20); Blue-winged Teal 0.99 (18)                  | Rock Pigeon 0.49 (12); Turkey Vulture 0.60 (21); Double-crested Cormorant 0.61 (10)                    |
| satclip_l40           | Olive Sparrow 1.00 (12); Brown-crested Flycatcher 0.99 (20); Chihuahuan Meadowlark 0.99 (19)             | Turkey Vulture 0.49 (21); Rock Pigeon 0.55 (12); Canada Goose 0.63 (82)                                |

## butterflies_occurrence

Per-target metric: **auroc**; 215 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         215 |  0.748 | 0.501 | 0.606 |    0.768 | 0.966 | 0.992 |                 87 |                 0.675 |
| alphaearth_center+loc |         215 |  0.799 | 0.571 | 0.665 |    0.818 | 0.977 | 0.996 |                 87 |                 0.726 |
| forpt                 |         214 |  0.54  | 0.286 | 0.451 |    0.556 | 0.647 | 0.754 |                 87 |                 0.571 |
| forpt+loc             |         214 |  0.779 | 0.532 | 0.641 |    0.794 | 0.959 | 0.992 |                 87 |                 0.702 |
| location_knn1         |         215 |  0.632 | 0.494 | 0.5   |    0.568 | 0.691 | 0.988 |                 87 |                 0.61  |
| location_knn10        |         215 |  0.75  | 0.478 | 0.608 |    0.73  | 0.973 | 0.988 |                 87 |                 0.701 |
| location_rff          |         215 |  0.805 | 0.587 | 0.678 |    0.823 | 0.976 | 0.998 |                 87 |                 0.719 |
| naip_clay             |         215 |  0.74  | 0.521 | 0.631 |    0.713 | 0.91  | 0.987 |                 87 |                 0.689 |
| naip_clay+loc         |         215 |  0.815 | 0.624 | 0.701 |    0.833 | 0.969 | 1     |                 87 |                 0.741 |
| satclip_l10           |         215 |  0.771 | 0.514 | 0.652 |    0.787 | 0.974 | 0.992 |                 87 |                 0.694 |
| satclip_l40           |         215 |  0.787 | 0.544 | 0.672 |    0.794 | 0.973 | 0.996 |                 87 |                 0.713 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                         | lowest                                                                                          |
|:----------------------|:------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------|
| alphaearth_center     | Colias eurytheme/philodice 0.97 (10); Battus philenor 0.96 (16); Eurytides marcellus 0.96 (11)  | Satyrium liparops 0.38 (10); Erynnis sp. 0.40 (20); Pierinae sp. 0.45 (29)                      |
| alphaearth_center+loc | Colias eurytheme/philodice 0.97 (10); None Seen This Day 0.96 (11); Celastrina ladon 0.95 (30)  | Erynnis sp. 0.36 (20); Pierinae sp. 0.54 (29); Phyciodes sp. 0.55 (11)                          |
| forpt                 | Celastrina ladon 0.79 (30); Poanes zabulon 0.79 (25); Butterfly sp. 0.76 (78)                   | Satyrium liparops 0.28 (10); Satyrium titus 0.37 (13); Vanessa virginiensis 0.39 (51)           |
| forpt+loc             | Colias eurytheme/philodice 0.96 (10); Celastrina ladon 0.94 (30); Poanes zabulon 0.92 (25)      | Satyrium liparops 0.45 (10); Satyrium titus 0.49 (13); Danaus plexippus 0.50 (102)              |
| location_knn1         | Celastrina ladon 0.97 (30); None Seen This Day 0.86 (11); Butterfly sp. 0.82 (78)               | Pholisora catullus 0.46 (13); Polygonia interrogationis 0.47 (59); Asterocampa clyton 0.47 (15) |
| location_knn10        | Colias eurytheme/philodice 0.98 (10); None Seen This Day 0.96 (11); Celastrina ladon 0.96 (30)  | Erynnis sp. 0.45 (20); Erynnis juvenalis 0.49 (25); Asterocampa clyton 0.52 (15)                |
| location_rff          | Celastrina ladon 0.97 (30); Colias eurytheme/philodice 0.96 (10); None Seen This Day 0.95 (11)  | Erynnis sp. 0.48 (20); Satyrodes appalachia 0.48 (26); Danaus plexippus 0.51 (102)              |
| naip_clay             | Celastrina ladon 0.95 (30); None Seen This Day 0.91 (11); Pontia protodice 0.87 (12)            | Coenonympha tullia 0.51 (14); Euphyes vestris 0.51 (35); Pierinae sp. 0.52 (29)                 |
| naip_clay+loc         | Colias eurytheme/philodice 0.96 (10); Celastrina ladon 0.96 (30); None Seen This Day 0.95 (11)  | Erynnis sp. 0.51 (20); Asterocampa clyton 0.55 (15); Anatrytone logan 0.58 (24)                 |
| satclip_l10           | Celastrina ladon 0.99 (30); Colias eurytheme/philodice 0.98 (10); Poanes zabulon 0.96 (25)      | Satyrium titus 0.40 (13); Erynnis juvenalis 0.45 (25); Polites themistocles 0.47 (21)           |
| satclip_l40           | Celastrina ladon 0.98 (30); Eurytides marcellus 0.97 (11); Colias eurytheme/philodice 0.97 (10) | Erynnis juvenalis 0.44 (25); Satyrium titus 0.44 (13); Erynnis sp. 0.48 (20)                    |

## snapshot_usa_occurrence

Per-target metric: **auroc**; 150 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         150 |  0.799 | 0.552 | 0.685 |    0.839 | 0.964 | 0.988 |                 69 |                 0.826 |
| alphaearth_center+loc |         150 |  0.797 | 0.548 | 0.695 |    0.852 | 0.959 | 0.985 |                 69 |                 0.829 |
| forpt                 |         148 |  0.673 | 0.405 | 0.56  |    0.672 | 0.822 | 0.951 |                 69 |                 0.694 |
| forpt+loc             |         148 |  0.758 | 0.46  | 0.63  |    0.804 | 0.943 | 0.979 |                 69 |                 0.789 |
| location_knn1         |         150 |  0.538 | 0.498 | 0.5   |    0.5   | 0.531 | 0.644 |                 69 |                 0.565 |
| location_knn10        |         150 |  0.606 | 0.489 | 0.497 |    0.504 | 0.69  | 0.867 |                 69 |                 0.673 |
| location_rff          |         150 |  0.763 | 0.495 | 0.632 |    0.81  | 0.941 | 0.976 |                 69 |                 0.782 |
| naip_clay             |         150 |  0.741 | 0.48  | 0.608 |    0.754 | 0.929 | 0.976 |                 69 |                 0.768 |
| naip_clay+loc         |         150 |  0.78  | 0.505 | 0.654 |    0.821 | 0.96  | 0.989 |                 69 |                 0.809 |
| satclip_l10           |         150 |  0.768 | 0.49  | 0.649 |    0.8   | 0.94  | 0.985 |                 69 |                 0.779 |
| satclip_l40           |         150 |  0.77  | 0.517 | 0.661 |    0.777 | 0.949 | 0.988 |                 69 |                 0.781 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                            | lowest                                                                                     |
|:----------------------|:---------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------|
| alphaearth_center     | Callipepla_gambelii 0.99 (35); Ammospermophilus_harrisii 0.99 (12); Sciurus_griseus 0.99 (17)      | Buteo_jamaicensis 0.46 (12); Baeolophus_bicolor 0.51 (13); Canis_latrans 0.55 (821)        |
| alphaearth_center+loc | Ammospermophilus_leucurus 0.99 (32); Canis_lupus 0.99 (18); Callipepla_gambelii 0.99 (35)          | Buteo_jamaicensis 0.40 (12); Baeolophus_bicolor 0.47 (13); Canis_latrans 0.57 (821)        |
| forpt                 | Sciurus_griseus 0.97 (17); Ammospermophilus_harrisii 0.96 (12); Corvus_corax 0.95 (38)             | Quiscalus_quiscula 0.39 (31); Cathartes_aura 0.40 (16); Buteo_jamaicensis 0.41 (12)        |
| forpt+loc             | Canis_lupus 0.99 (18); Vulpes_macrotis 0.99 (23); Antilocapra_americana 0.99 (32)                  | Buteo_jamaicensis 0.35 (12); Baeolophus_bicolor 0.47 (13); Quiscalus_quiscula 0.53 (31)    |
| location_knn1         | Odocoileus_hemionus 0.74 (141); Sus_scrofa 0.74 (156); Lepus_californicus 0.74 (58)                | Cathartes_aura 0.48 (17); Baeolophus_bicolor 0.49 (13); Pekania_pennanti 0.49 (63)         |
| location_knn10        | Ammospermophilus_leucurus 1.00 (32); Canis_lupus 0.99 (18); Ammospermophilus_harrisii 0.96 (12)    | Hylatomus_pileatus 0.47 (13); Buteo_jamaicensis 0.48 (12); Colaptes_auratus 0.49 (65)      |
| location_rff          | Ammospermophilus_leucurus 1.00 (32); Dipodomys_merriami 0.99 (25); Canis_lupus 0.99 (18)           | Buteo_jamaicensis 0.30 (12); Castor_canadensis 0.38 (13); Hylatomus_pileatus 0.49 (13)     |
| naip_clay             | Callipepla_gambelii 0.99 (35); Ammospermophilus_leucurus 0.98 (32); Falco_sparverius 0.98 (12)     | Corvus_brachyrhynchos 0.35 (27); Buteo_jamaicensis 0.45 (12); Strix_varia 0.47 (13)        |
| naip_clay+loc         | Canis_lupus 0.99 (18); Sciurus_griseus 0.99 (17); Pecari_tajacu 0.99 (47)                          | Buteo_jamaicensis 0.42 (12); Corvus_brachyrhynchos 0.44 (27); Lontra_canadensis 0.56 (21)  |
| satclip_l10           | Ammospermophilus_leucurus 1.00 (32); Dipodomys_merriami 1.00 (25); Callipepla_gambelii 0.99 (35)   | Lontra_canadensis 0.42 (21); Corvus_brachyrhynchos 0.43 (27); Buteo_jamaicensis 0.46 (12)  |
| satclip_l40           | Ammospermophilus_leucurus 1.00 (32); Dipodomys_merriami 1.00 (25); Antilocapra_americana 0.99 (33) | Corvus_brachyrhynchos 0.36 (27); Baeolophus_bicolor 0.49 (13); Lontra_canadensis 0.49 (21) |

## satbird_winter_occupancy

Per-target metric: **auroc**; 587 targets.

| model                 |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:----------------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| alphaearth_center     |         587 |  0.925 | 0.828 | 0.892 |    0.955 | 0.982 | 0.993 |                505 |                 0.929 |
| alphaearth_center+loc |         587 |  0.931 | 0.838 | 0.899 |    0.961 | 0.987 | 0.996 |                505 |                 0.934 |
| forpt                 |         584 |  0.791 | 0.664 | 0.731 |    0.816 | 0.865 | 0.908 |                501 |                 0.802 |
| forpt+loc             |         584 |  0.909 | 0.78  | 0.869 |    0.942 | 0.979 | 0.994 |                501 |                 0.915 |
| location_knn1         |         587 |  0.642 | 0.5   | 0.55  |    0.625 | 0.719 | 0.802 |                505 |                 0.662 |
| location_knn10        |         587 |  0.802 | 0.558 | 0.724 |    0.83  | 0.917 | 0.969 |                505 |                 0.834 |
| location_rff          |         587 |  0.893 | 0.733 | 0.845 |    0.932 | 0.976 | 0.992 |                505 |                 0.899 |
| naip_clay             |         587 |  0.912 | 0.815 | 0.873 |    0.934 | 0.968 | 0.987 |                505 |                 0.913 |
| naip_clay+loc         |         587 |  0.934 | 0.853 | 0.904 |    0.961 | 0.986 | 0.996 |                505 |                 0.937 |
| satclip_l10           |         587 |  0.899 | 0.741 | 0.858 |    0.934 | 0.978 | 0.992 |                505 |                 0.901 |
| satclip_l40           |         587 |  0.897 | 0.74  | 0.852 |    0.94  | 0.98  | 0.993 |                505 |                 0.904 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model                 | highest                                                                                             | lowest                                                                                               |
|:----------------------|:----------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------|
| alphaearth_center     | Poecile_sclateri 1.00 (17); Brachyramphus_marmoratus 1.00 (13); Synthliboramphus_antiquus 1.00 (15) | Accipiter_striatus 0.63 (2142); Accipiter_cooperii 0.66 (3027); Bubo_virginianus 0.68 (1668)         |
| alphaearth_center+loc | Patagioenas_leucocephala 1.00 (12); Poecile_sclateri 1.00 (17); Junco_phaeonotus 1.00 (38)          | Accipiter_striatus 0.63 (2142); Accipiter_cooperii 0.66 (3027); Bubo_virginianus 0.67 (1668)         |
| forpt                 | Patagioenas_leucocephala 0.99 (11); Piranga_flava 0.97 (26); Brachyramphus_marmoratus 0.97 (12)     | Tympanuchus_phasianellus 0.48 (52); Spiza_americana 0.50 (15); Accipiter_striatus 0.56 (2034)        |
| forpt+loc             | Patagioenas_leucocephala 1.00 (11); Peucaea_carpalis 1.00 (45); Poecile_sclateri 1.00 (15)          | Accipiter_striatus 0.59 (2034); Bubo_virginianus 0.61 (1587); Columba_livia 0.63 (2435)              |
| location_knn1         | Brachyramphus_marmoratus 0.96 (13); Peucaea_carpalis 0.93 (47); Larus_occidentalis 0.93 (162)       | Buteo_albonotatus 0.50 (42); Camptostoma_imberbe 0.50 (39); Leucosticte_tephrocotis 0.50 (23)        |
| location_knn10        | Peucaea_carpalis 1.00 (47); Ortalis_vetula 1.00 (41); Icterus_gularis 1.00 (33)                     | Hylocichla_mustelina 0.50 (13); Pheucticus_ludovicianus 0.52 (42); Selasphorus_platycercus 0.53 (15) |
| location_rff          | Pitangus_sulphuratus 1.00 (92); Icterus_pectoralis 1.00 (12); Patagioenas_leucocephala 1.00 (12)    | Columba_livia 0.56 (2562); Accipiter_striatus 0.59 (2142); Bubo_virginianus 0.59 (1668)              |
| naip_clay             | Dryobates_arizonae 1.00 (38); Icterus_pectoralis 1.00 (12); Junco_phaeonotus 1.00 (38)              | Accipiter_striatus 0.64 (2142); Accipiter_cooperii 0.66 (3027); Spiza_americana 0.67 (15)            |
| naip_clay+loc         | Patagioenas_leucocephala 1.00 (12); Junco_phaeonotus 1.00 (38); Poecile_sclateri 1.00 (17)          | Accipiter_striatus 0.64 (2142); Accipiter_cooperii 0.67 (3027); Bubo_virginianus 0.69 (1668)         |
| satclip_l10           | Patagioenas_leucocephala 1.00 (12); Ortalis_vetula 1.00 (41); Pitangus_sulphuratus 1.00 (92)        | Columba_livia 0.55 (2562); Accipiter_striatus 0.59 (2142); Bubo_virginianus 0.60 (1668)              |
| satclip_l40           | Ortalis_vetula 1.00 (41); Pitangus_sulphuratus 1.00 (92); Peucaea_carpalis 1.00 (47)                | Columba_livia 0.57 (2562); Accipiter_striatus 0.59 (2142); Bubo_virginianus 0.60 (1668)              |

## blm_aim

Per-target metric: **r2**; 12 targets.

| target                |   n_test | group     |   alphaearth_center |   alphaearth_center+loc |   forpt |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:----------------------|---------:|:----------|--------------------:|------------------------:|--------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| AH_SagebrushCover_pct |     4949 | cover_gap |                     |                   0.55  |         |          -0.098 |            0.323 |                |             |           0.552 |               |               |
| AH_ShrubCover_pct     |     4949 | cover_gap |                     |                   0.561 |         |          -0.237 |            0.256 |                |             |           0.521 |               |               |
| GapCover_101_plus_pct |     4493 | cover_gap |                     |                   0.604 |         |           0.058 |            0.418 |                |             |           0.527 |               |               |
| TotalFoliarCover_pct  |     4949 | cover_gap |                     |                   0.678 |         |           0.046 |            0.428 |                |             |           0.584 |               |               |
| Hgt_Herbaceous_Avg_cm |     4851 | height    |                     |                   0.426 |         |          -0.197 |            0.219 |                |             |           0.35  |               |               |
| Hgt_Shrub_Avg_cm      |     4335 | height    |                     |                   0.366 |         |          -0.332 |            0.209 |                |             |           0.358 |               |               |
| Hgt_Woody_Avg_cm      |     4557 | height    |                     |                   0.462 |         |          -0.116 |            0.183 |                |             |           0.459 |               |               |
| NumSpp_Total_n        |     4949 | richness  |                     |                   0.368 |         |          -0.165 |            0.252 |                |             |           0.342 |               |               |
| AH_ForbCover          |     4583 |           |               0.265 |                         |   0.017 |                 |                  |          0.106 |       0.15  |                 |         0.095 |         0.121 |
| AH_GrassCover         |     4583 |           |               0.625 |                         |   0.105 |                 |                  |          0.395 |       0.533 |                 |         0.349 |         0.417 |
| AH_InvasiveCover      |     4583 |           |               0.425 |                         |   0.057 |                 |                  |          0.204 |       0.371 |                 |         0.129 |         0.253 |
| AH_PJCover            |     4583 |           |               0.655 |                         |   0.668 |                 |                  |          0.092 |       0.659 |                 |         0.109 |         0.146 |
| AH_SagebrushCover     |     4583 |           |               0.533 |                         |   0.151 |                 |                  |          0.245 |       0.555 |                 |         0.198 |         0.274 |
| AH_ShrubCover         |     4583 |           |               0.546 |                         |   0.165 |                 |                  |          0.165 |       0.524 |                 |         0.12  |         0.21  |
| BareSoilCover         |     4583 |           |               0.576 |                         |   0.172 |                 |                  |          0.145 |       0.457 |                 |         0.132 |         0.175 |
| FH_TreeCover          |     4583 |           |               0.679 |                         |   0.706 |                 |                  |          0.097 |       0.655 |                 |         0.114 |         0.153 |
| Hgt_Herbaceous_Avg    |     4497 |           |               0.411 |                         |   0.065 |                 |                  |          0.222 |       0.308 |                 |         0.204 |         0.247 |
| Hgt_Woody_Avg         |     4223 |           |               0.463 |                         |   0.507 |                 |                  |          0.127 |       0.45  |                 |         0.126 |         0.174 |
| NumSpp_Total          |     4583 |           |               0.296 |                         |   0.216 |                 |                  |          0.138 |       0.289 |                 |         0.1   |         0.192 |
| TotalFoliarCover      |     4583 |           |               0.664 |                         |   0.118 |                 |                  |          0.374 |       0.543 |                 |         0.349 |         0.408 |

## ofo_trees

Per-target metric: **r2**; 8 targets.

| target                    |   n_test | group        |   alphaearth_center |   alphaearth_center+loc |   forpt |   location_knn1 |   location_knn10 |   location_rff |   naip_clay |   naip_clay+loc |   satclip_l10 |   satclip_l40 |
|:--------------------------|---------:|:-------------|--------------------:|------------------------:|--------:|----------------:|-----------------:|---------------:|------------:|----------------:|--------------:|--------------:|
| conifer_ba_m2ha           |       22 | basal_area   |                     |                   0.366 |         |                 |                  |                |             |           0.158 |               |               |
| hardwood_ba_m2ha          |       22 | basal_area   |                     |                   0.377 |         |                 |                  |                |             |           0.261 |               |               |
| live_ba_m2ha              |       47 | basal_area   |                     |                   0.331 |         |           0.261 |            0.543 |                |             |          -0.049 |               |               |
| snag_ba_m2ha              |       47 | basal_area   |                     |                   0.121 |         |          -0.431 |            0.01  |                |             |          -0.1   |               |               |
| conifer_ba_fraction       |       40 | composition  |                     |                         |         |          -0.568 |            0.273 |                |             |                 |               |               |
| top_height_m              |       42 | height       |                     |                   0.423 |         |          -0.605 |            0.325 |                |             |           0.089 |               |               |
| large_tree_density_per_ha |       47 | size_density |                     |                   0.055 |         |          -0.086 |            0.162 |                |             |          -0.011 |               |               |
| live_tree_density_per_ha  |       47 | size_density |                     |                   0.131 |         |           0.133 |            0.365 |                |             |          -0.057 |               |               |
| qmd_cm                    |       26 | size_density |                     |                   0.189 |         |          -0.216 |           -0.206 |                |             |           0.161 |               |               |
| basal_area_m2ha           |       51 |              |               0.46  |                         |   0.388 |                 |                  |          0.416 |       0.385 |                 |         0.37  |         0.437 |
| total_trees               |       49 |              |               0.129 |                         |   0.146 |                 |                  |          0.166 |       0.114 |                 |        -0.422 |         0.049 |

## satbird_summer_occupancy

Per-target metric: **auroc**; 614 targets.

| model          |   n_targets |   mean |   q10 |   q25 |   median |   q75 |   q90 |   n (n_test >= 10) |   mean (n_test >= 10) |
|:---------------|------------:|-------:|------:|------:|---------:|------:|------:|-------------------:|----------------------:|
| location_knn1  |         614 |  0.651 | 0.522 | 0.575 |    0.647 | 0.721 | 0.777 |                560 |                 0.659 |
| location_knn10 |         614 |  0.813 | 0.624 | 0.742 |    0.836 | 0.916 | 0.958 |                560 |                 0.832 |

Highest and lowest auroc per model (targets with >= 10 positive test rows; value, n_test in brackets):

| model          | highest                                                                                           | lowest                                                                                     |
|:---------------|:--------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------|
| location_knn1  | Baeolophus_inornatus 0.91 (348); Pitangus_sulphuratus 0.91 (103); Melanerpes_aurifrons 0.90 (194) | Sula_leucogaster 0.50 (17); Pavo_cristatus 0.50 (59); Calothorax_lucifer 0.50 (23)         |
| location_knn10 | Ortalis_vetula 1.00 (50); Amazilia_yucatanensis 1.00 (49); Setophaga_chrysoparia 1.00 (17)        | Sula_leucogaster 0.50 (17); Amazona_viridigenalis 0.50 (11); Lonchura_punctulata 0.50 (91) |

## neon_vst

Per-target metric: **r2**; 11 targets.

| target                    |   n_test | group        |   location_knn1 |   location_knn10 |
|:--------------------------|---------:|:-------------|----------------:|-----------------:|
| live_ba_m2ha              |      419 | basal_area   |          -0.559 |           -0.344 |
| snag_ba_m2ha              |      419 | basal_area   |          -0.163 |           -0.151 |
| height_sd_m               |      206 | height       |          -0.028 |            0.004 |
| lorey_height_m            |      219 | height       |           0.097 |           -0.417 |
| max_height_m              |      235 | height       |           0.087 |           -0.965 |
| top_height_m              |      235 | height       |          -0.093 |           -0.82  |
| ba_gini                   |      256 | size_density |          -0.255 |           -0.011 |
| large_tree_density_per_ha |      419 | size_density |          -0.1   |           -0.428 |
| live_tree_density_per_ha  |      419 | size_density |          -5.265 |           -0.442 |
| qmd_cm                    |      273 | size_density |          -0.035 |           -0.045 |
| small_stem_density_log    |      419 | understory   |          -0.758 |           -0.001 |

## pnw_cms

Per-target metric: **r2**; 11 targets.

| target                    |   n_test | group        |   location_knn1 |   location_knn10 |
|:--------------------------|---------:|:-------------|----------------:|-----------------:|
| live_ba_m2ha              |      640 | basal_area   |          -0.418 |            0.143 |
| snag_ba_m2ha              |      640 | basal_area   |          -1.228 |           -0.212 |
| conifer_ba_fraction       |      611 | composition  |          -0.442 |            0.071 |
| height_sd_m               |      411 | height       |          -0.598 |            0.055 |
| lorey_height_m            |      440 | height       |          -0.43  |            0.083 |
| max_height_m              |      463 | height       |          -0.437 |            0.098 |
| top_height_m              |      463 | height       |          -0.52  |            0.072 |
| ba_gini                   |      553 | size_density |          -0.763 |           -0.112 |
| large_tree_density_per_ha |      640 | size_density |          -0.883 |           -0.021 |
| live_tree_density_per_ha  |      640 | size_density |          -0.764 |           -0.103 |
| qmd_cm                    |      586 | size_density |          -0.72  |           -0.013 |
