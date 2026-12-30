# Reproducing the regional comparisons

[Download spatial-audit.zip](spatial-audit.zip). Verify SHA-256

    3d54134233cfd789a324e9ae8d1fe95eb5db661c3c859455b76d098f9f8b25f2

Extract it to obtain V27. The first command does not need any other download.

Run in a fresh folder with Python 3.11 or later and NumPy, assertions enabled. For the last two checks keep the [original numerical snapshot](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) compressed beside V27 and name it repo.zip. No earlier analysis directory is required.

    python -B V27/replay.py V27/input OUTVAL
    python -B V27/independent.py V27/input OUTVAL
    python -B V27/fj.py repo.zip V27/replay.py OUTFJ
    python -B V27/grid/grid.py repo.zip OUTGRID
    python -B V27/check.py OUTVAL OUTFJ OUTGRID

The second command independently verifies per-fragment matches under all four filters and checks the mixed and revised regional answers directly. The last command compares regenerated CSV fields and the input digests. The output directory names must be new. No connection to a hosted inference service is made. The paired outputs already reflect the fixed precision, window layout, prompt suffix batch and prediction heads used in the experiments. These commands do not measure latency or apply a newly trained model to images.

## Separate sites (OUTVAL)

The 14 sites on the official validation list were evaluated separately after rules, model and comparisons were fixed on the test archive. See protocol.md for the dated local plan. This is a within-dataset split. No validation labels from this dataset were used for model fitting. The input/paired files use the format of the dataset in survey-pairs.zip. Grid fields are row, column, height and width. The year suffix 0 means 2019 and 1 means 2024. b and z give pre-suppression coordinates in token units and logits. The text dimension is original then scope, with three fitted models ordered 11, 29, 47. Coordinates are scaled to an 800-pixel grid. pid fixes the proposal order. lo and hi are nested rectangle bounds in grid pixels, z0 is the visual quality prior. ref0 and ref1 give local rectangles and counts. No training examples, fitted tensors, visual embeddings or scenes are included.

For summary.csv the output is Y, the union of fragment alerts across fits. In g_summary.csv it is G, which vetoes a fit if a current match exists anywhere in the same component. Use rule=s05 and bound=adjacent for the main comparison. M is the mixed list, with zero additional historical queries. N is the full update. TP, FP and FN use a strict loss of more than half the original labelled pixels. Static is the fixed schedule, index is early stopping in canonical order, count prefers the most unresolved regions, mixed prioritizes known earlier alerts before coverage and index. Hindsight is computed after the full output is known. Trace records each online selection. See sites.csv and omit_site.csv for geographic breakdowns. Every policy is evaluated against its own fully processed result.

input/objects records the fragment mapping and the component totals. To independently rebuild these using original labels, NumPy, rasterio and SciPy, run python -B V27/val_map.py /path/to/EuroMineNet OUTLINKS. The site name Portuga_1 follows the source release. members.json gives checksums for each of the 56 source files. Site footprints, gaps and intersections use the same conventions as the prior test archive. For gap checks we used all 278 GSCM windows from [Global Surface Coal Mine Polygons](https://doi.org/10.5281/zenodo.20759680) and the associated Sentinel-2 frames.

## Previously evaluated sites

OUTFJ holds the 17-site analysis of frozen historical coordinates. Joint and FJ share current Joint matches and updated historical scores. FJ keeps the original historical coordinates for both suppression and matching. A decision agreeing with its own full inference can still differ from Joint. The two suffix schedules have distinct numerical targets.

OUTGRID uses the same 2019 connected components on the intersection of two full-window grids. The script reuses the replay functions with the corresponding clipped reference and candidate rectangles for matching. See grid/README.md for the common extent and the optional label check. Query selection never uses the counterfactual revised answers of unopened windows. Retrospective minimum certificate sizes are separate from these schedules.

The paired detections and derived region labels use [EuroMineNet](https://doi.org/10.14278/rodare.4656), Yu et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modified Copernicus Sentinel data (2019 and 2024) were processed into detector outputs. No original imagery or fitted parameters are redistributed.
