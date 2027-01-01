# Coal waste detections | Visible changes, footprint overlap and edit errors

[Download coal-recipient.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-recipient.zip) (194,465 bytes)

SHA-256

    b009a99e666b49bf734138414eefd3932ce038b6491e19fb37d4467dadb4d176

## Checking the numerical results

Extract the eight files. With Python 3.10 or later run the following in the extracted directory.

    python -I -B count79.py

No third-party modules or additional files are required for this check. The script verifies counts from the retained records, evaluates queue prefixes, checks the error totals and decomposes the difference between the two pools by zone. These post hoc diagnostics use the same predictions and annotations as the earlier C/D comparison.

## Ranking detected changes without producer metadata

Download and extract the [TIFF reader and examples](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md). Copy reader78.py beside rank79.py. With NumPy, SciPy and Pillow installed, replace TRIPLES by the absolute path to that extracted folder.

    python -B rank79.py TRIPLES/examples/1424/initial.tif TRIPLES/examples/1424/pair_C.tif TRIPLES/examples/1424/pair_D.tif

The returned areas should be 68, 12, 9 and 2 in descending order. The function reads only the three co-registered binary maps. Each triple is ranked by its largest eight-connected displayed foreground difference on either revised component. Ties within the tile use raster component number. Component IDs belong to the raster scan. They need not equal the original peak index.

## Reproducing the inspection queues

Follow the [binary export guide](https://github.com/answer112/coal-map-survey/blob/ea8350bcf3191db6f0fe8ad84d0f2029cfa3dce9/coal-exports.md) and [screening guide](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) for DATA, PAIRS, LIST, STABILITY, DIRECT and EXPORT. Use the [direct comparison](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md) and [stability](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md) versions cited there. Use absolute paths, fresh output files and Python with NumPy, SciPy and Pillow. Copy fits69.py and tie69.py from STABILITY, screen72.py from the screening archive and abstain74.py from DIRECT beside queue79.py, rank79.py and reader78.py.

    python -B queue79.py DATA PAIRS LIST STABILITY DIRECT TRIPLES newqueue.json --jobs 4

If the held gate cache was already built on the same inputs, append --gates CACHE/external.npz. Compare parsed JSON with queue79.json. Inspection sorts only on visible patch area, numeric tile and original raster component number. The list uses a cutoff of 64 pixels. The original peaks, path and reference checks determine credit after selection. The producer comparison uses decreasing initial detector score after filtering for path support. No original imagery, label rasters or weights are needed for ranking.

## Initial footprint overlap and size-by-edge counts

Run Python with NumPy, SciPy and Pillow. Use the merged records and geometry directory DATA, the geographic archive STABILITY, [DIRECT](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md) and TRIPLES containing triples78.json. VAL_LABELS and TRAIN_LABELS are the CWDset validation and training TIFF label directories. Use absolute paths and a new output name.

    python -B partition79.py DATA STABILITY DIRECT TRIPLES VAL_LABELS TRAIN_LABELS out.json

Compare the parsed output against partition79.json. Geometry files supply the fixed visual foreground and peaks. The script checks each Window copy peak code against the complete exports, intersects initial components with reference pixels and records all intersected reference identifiers. The unmatched partition distinguishes intersections with assigned references only, unassigned references only, both, and neither. Each peak counts once.

Among matched peaks the cross-tabulation uses reference area and contact with the tile boundary. The original disagreement sizes come from size74.json. The two Final counts use abstain74.json and held74.json, with Known pair also checked against size74.json. No new detector or source selection is required.

## C/D error counts in two window unions

Follow the [spatial group guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) for DATA (combined records and geometry), STABILITY, DIRECT, EXPORT, LIST and PAIRS. Extract the archives. GROUPS is the path to groups78.json from coal-triples. Use absolute paths and fresh output filenames.

### Arithmetic check

    python -I -B edits79.py DATA STABILITY DIRECT EXPORT GROUPS quick.json --saved edits79.json

This command needs only standard Python. Keep assertions enabled. It reads the tile counts in edits79.json, recomputes each spatial group and both pooled summaries, and compares the results with previously published records. Compare quick.json with edits79.json as parsed JSON.

### Rebuild tile counts

Copy screen72.py from coal-screening beside edits79.py. STABILITY supplies fits69.py and tie69.py. DIRECT supplies abstain74.py. Use NumPy, SciPy, Pillow and the original CWDset labels/val and labels/train folders for VAL_LABELS and TRAIN_LABELS.

    python -B edits79.py DATA STABILITY DIRECT EXPORT GROUPS replay.json --pairs PAIRS --list LIST --val VAL_LABELS --train TRAIN_LABELS --jobs 4

The command uses existing predictions, without RGB input or model training. An optional `--gates CACHE/external.npz` reuses the matching held gate cache from fits69.py. Compare replay.json with edits79.json. Both commands check the net changes per tile, the component sums, both areas, all four methods' net counts and normalized rates against groups78.json, and the three original methods' correction and new error totals against fits69.json and held69.json.

### Interpretation

Compute the full-tile distance bands on the union of all binary reference masks before intersecting either set of windows. The 7 by 7 neighborhood implements three eight-neighbor steps and ignores unobserved pixels. The four zones are disjoint. Each window union counts an overlapping cell once per request. Per_10000 uses twice the row area. A zone's contribution divides by twice the entire window-union area in that group, allowing the four contributions to sum to its rate. Lost and avoided here include single-request edits as well as shared edits, relative to Window copy.

## Source and file integrity

Derived from the prediction files and [CWDset by Dou et al.](https://doi.org/10.5281/zenodo.22950251) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We converted binary labels and scores into aggregate edit counts, contact summaries and per-record evaluations. No raw satellite samples, reference rasters, checkpoints, manuscript or author information are included.

    5b51821e2800b3890c00f6b3320743c29619d21e8d478257f95c23a7a91534a4  count79.py
    4d29e1fc18698cd37e50d711b3e35fe9e17d9f40d45a04156df1988f1c1ce86b  edits79.json
    4836c96e4f08422c9c8d5c321983f135e6bf7e47d63ffa91ebde13cc58155758  edits79.py
    acb75c0565c91d61569ff1418af02e7afa099264370fbc98b914631cff1ca295  partition79.json
    20c26b43f726761ff8250373db1c37f963c9e21601da97214a0ef7331bf3af30  partition79.py
    da63a85bfac4a79760be4131c4d3b574481b2f501cabedb7188b685b7362522d  queue79.json
    bf5d4ed859d61eadb2770be14cf849c05992ac0e208a7d61f066f558ce1d2d4c  queue79.py
    8f1a99843cc9a033a4f1ba1370df351185619f6a989eb32c03072e0fce0f67cd  rank79.py
