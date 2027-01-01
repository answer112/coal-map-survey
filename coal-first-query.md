# Selecting a response before checking the annotation

[Download coal-first-query.zip](./coal-first-query.zip), SHA-256 08df0efa2639d1e766d228924b264cc0e0f6d88ae7c97df6ec5207db47ea9c10. Extract to an empty directory and run there with standard Python 3.10 or newer.

    python -I -B summary107.py . check.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert f('check.json')==f('results107.json')"

This checks the measurements from the included derived records. For image-level processing and readback see the last section. There are no original images, annotation rasters, pretrained models or manuscript files in this package. The comparisons are retrospective. Geographic refits reuse training areas. None is a new regional sample.

## Interpretation

The archive uses the [same fixed list and four choices](https://github.com/answer112/coal-map-survey/blob/c6ac7d5775d0a7db8525c610c70b96b77189df6e/coal-patch-retention.md). The orig files are copies of the earlier coal files. We use no reference tests to choose the largest patch in the original supported sets, the largest visible patch in an export or the largest supported patch in an export. Only after the selections do we check initial assignment, agreement and overlap. Extension and text substitution use the same original reference-qualified Joint patches as the earlier comparisons.

For each record, the coal file lists the assigned index or zero, edge indicator, initial eligibility, largest originally supported component area, its zero-based pair index and intersection with the assigned annotation. Next come switches C (Fusion) and X (prioritize reaching 64 connected cells in that original patch). Zero denotes J (joint pruning) and one U (support-weighted first cut). T (Whole) uses the tile switch. X uses the same directed constraints as C with a unit gain in the number of retained patches weighted by one plus the sum of absolute changes in supported totals over the tile. E denotes the Joint layers after adding six requests.

The selection fields for J, U and E are visible area, pair and intersection with the assigned annotation, largest supported area within that visible patch, its intersection with the annotation and reference check on the fixed pair. The next four fields give the largest supported area anywhere, pair, intersection and reference check. The last three are the largest connected area remaining in the original supported patch, its intersection and reference check on that pair. For the original eight requests the extension rows list pair, area, reference check, revised area, revised reference check and largest remaining piece of the old patch. Rows are stored on initially eligible records for original supported areas at least 16 cells. All ties use lexicographic pair order then raster order.

Swap rows give detection, pair, different-row indicator, then areas and intersections with the original selected patch in the order coal, road and book. Each vocabulary uses the original indices then the swapped indices. The related wording test omits within-row comparisons. For the blind results the fields give the denominator, then three counts for visible patches (large, hit, inside), then three blocks of six counts for visible-then-supported, directly supported and original-then-exported (large, hit, inside, and these three with reference checks). The original block is preceded by the number initially large. The last three fields give the independent upper bound between J and U, the supported total and the number stable across layers. The lock field separates initial reference checks and output reference checks.

## Rebuilding from the original labels and saved model outputs

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy, Pillow and Rasterio (tested with 1.5.2 and GDAL 3.12.2). Keep the original grid and coordinate system in each source label file. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Extract the [word replacement release](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md) to CTRL, including main97.npz and held97.npz. Use a new output directory DEST.

    python -B protected107.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode coal --controls CTRL --gates CACHE/external.npz --jobs 6

Copy the two orig and two baseline JSON files from the download to DEST and regenerate the contact flags from the geographic headers.

    python -B gaps107.py VAL TRAIN DEST DEST/gaps107.json
    python -I -B summary107.py DEST check.json

Compare check.json with results107.json. Timing files do not enter the analysis.

