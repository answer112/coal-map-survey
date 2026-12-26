# Numerical inputs for replay

`core.npz` contains 138 survey windows. Load it with `numpy.load("core.npz", allow_pickle=False)`. The archive holds numeric, Boolean and Unicode arrays only. It supports recomputation from fixed prediction maps. Rebuilding the imagery and retraining the prediction heads require separate inputs.

## Array layout

| Key | Shape and stored type | Meaning |
| --- | --- | --- |
| `ids` | (138,) Unicode | Window IDs for joining the tables. Original occupies positions 0–61 and Added positions 62–137. Each group is sorted by ID. |
| `country` | (138,) Unicode | Registry country used for country weighting and deletion. |
| `original` | (138,) bool | True for the Original 62. Its complement selects the Added 76. |
| `shared` | (138,) bool | True for the 58 Original windows retained by the revised screen. Use these for cross-window calibration. The revised 134 comprise Shared and Added. |
| `seeds` | (3,) int64 | Prediction-head fit order, 11, 29, 47. |
| `pred256`, `pred1024` | (3, 138, 256) and (3, 138, 1024) float32 | Unshifted Qwen predictions indexed by fit, window and block. Each grid has its own native predictions. |
| `maus`, `tang` | (138, 32, 32) float64 | Fractions of each block covered by the union of polygons from the respective inventory, indexed by window, row and column. |

Each window spans 20.48 km on each side. Blocks run west to east in each row, starting in the northwest and proceeding south. The fine grid uses 640 m blocks. For 1280 m reference blocks, use `y.reshape(138, 16, 2, 16, 2).mean(axis=(2, 4))`. Use `pred256` directly on that grid. Cast predictions to float64 before summation and ranking. Score each fit separately before averaging variances.

Equal window weights give each selected window the same mass. Equal country weights first average within country and then across the countries represented in that sample. A zero reference fraction means zero area in that inventory. The target includes mapped mining land of all commodities in the window. Original and Added contain respectively 26 and 73 windows with positive Maus area, and 15 and 68 with positive Tang and Werner area.

## Sources and terms

The source archive records the following credits and terms. Each applies to its corresponding material.

- Window metadata derive from Global Energy Monitor, [Global Coal Mine Tracker](https://globalenergymonitor.org/projects/global-coal-mine-tracker/), April 2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The selection flags and ordering are study calculations.
- The `maus` array adapts Maus V, da Silva DM, Gutschlhofer J, da Rosa R, Giljum S, Gass SLB, Luckeneder S, Lieber M and McCallum I (2022), [Global-scale mining polygons, version 2](https://doi.org/10.1594/PANGAEA.942325), PANGAEA. The derived array retains [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- The `tang` array adapts Tang L and Werner TT (2023), [Global mining footprint mapped from high-resolution satellite imagery, version 2](https://doi.org/10.5281/zenodo.7894216), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Both inventory adaptations project polygons onto the local UTM grid, form their union and aggregate intersected area by block.
- The prediction arrays are outputs of the study heads using a frozen [Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) encoder, modified Copernicus Sentinel data (2019) and training labels derived from Yadav P (2026), [Global Surface Coal Mine Polygons, version 1](https://doi.org/10.5281/zenodo.20759680), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The compact input omits source imagery, coordinates, polygon geometries, individual registry records and model weights. This note grants no additional rights over third-party materials and assigns no new license to the study code or predictions.

## Geographic and image-quality subsets

The derived flags in groups.csv apply only to the 76 added windows. A denotes the 22 sites clear of the earlier Global Surface Coal Mine candidate windows. O denotes the 37 intersecting one such window in a country represented in Shared, and N the 17 intersecting one in a country absent from Shared. Strict (lowercase in the table) excludes three A sites that also intersected a dropped Original window. The flags seen, overlap and recorded mark membership in a Shared country, intersection with a Global Surface Coal Mine candidate window and positive area under Maus, respectively.

The two cloud flags derive from the Copernicus Sentinel-2 scene classification. Each marks at least 10% cloud or shadow. The denominator is the area recorded by Maus for cloud_maus or the classified window area for cloud_window. Sites with no Maus record have cloud_maus set to zero. Use the exclude_cloud_maus and exclude_cloud_window rows for the corresponding exclusions. The flags identify subsets. Source geometries, scene classifications and raw pixels are excluded from this compact distribution.
