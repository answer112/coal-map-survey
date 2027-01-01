# Reading a collection of co-registered binary maps

This release extends the [fourteen-description comparison](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) with prompt deletions, a new set of eight descriptions, patch locations, inspection budgets, group omissions, score scaling and timing. It contains derived observations and scripts. It does not contain source images, label rasters or model weights.

## Recalculate from recorded events

Download [coal-vocabulary.zip](./coal-vocabulary.zip) and extract it to VOCAB. SHA-256 is 5a9c8109a4b476fc6ec296e5410fd7d3ebdb20a4dfd07dd8019364451240937f. From that directory run with Python 3.10 or newer, without optimization.

    python -I -B assess82.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results82.json')"

The standard library is sufficient. Compare JSON values, allowing machine precision in floating point calculations on other platforms. The timing summaries describe the actual runs on the original machine, not performance guarantees. The six job logs contain measurements for three vocabularies/scales and two pools. The recorded analysis plan followed the original results and the observed effect of removing the exposed-ground phrase.

## Reading the data

The six files named setting-pool.json contain one dictionary per image ID. Main uses the 911 development tiles. Held uses 435 tiles with four regional refits. Base uses 14 descriptions. Eight recomputes all vocabulary-dependent decisions after keeping only indices 2 through 9. Double uses 14 descriptions and twice the original visual logits, recomputing the gates and windows while keeping the original peak and score order.

- Index descriptions from 0 in the order C, D, then the left and right entries of each of rows 1 through 6 in order. In the eight-description run renumber the retained descriptions from 0 through 7. Pair indices start at 0 in lexicographic order of increasing pairs. The previous release supplies exact wording and code.
- In modes, fixed is Fixed list, bank is Joint pruning and panel is Panel. The arrays area and net use all windows first and matched windows second. Area includes the number of layers. Net counts additional pixel errors relative to the unchanged visual result summed over layers.
- Rows follow the initial peak order. Each row contains the one-based raster component number, original detector score, assigned reference ID (0 if absent), an indicator for retaining the match on every revision, and an event list.
- Each event has seven fields. These are the pair index, largest visible patch size (at least 16), largest supported patch size, eligibility under the peak and overlap checks, then counts of assigned, other and background pixels within the largest supported patch. The last three are populated only for eligible records with at least 16 supported pixels in that patch. At the requested threshold an eligible event passes if the supported size reaches the threshold. The largest event is chosen by supported size, pair order and then row-major first pixel. An inspection covers all pairs on a detection.
- For Independent on base, large_false counts pairs at each peak where introduced differences have a connected patch of at least 64 pixels. Rounds traces Joint pruning. Code stores packed Panel selections as hexadecimal. groups81.json is copied unchanged from the preceding release.
- In results82.json, near and core under base each give the number passing inside the specified pair family, the number passing among all other pairs and the intersection. Near here means the eight related descriptions. The near-window error fields are den_near, net_near and rate_near. Drop removes one layer from the recorded pairs without recomputing. Area0 and score0 give cumulative passes ranked by area or score after the visible test. Suffix 1 includes the path requirement. Each groups entry lists the group alone then its complement. Error and percentage point contrasts are Joint pruning minus Panel.

## Regenerate the events

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

From VOCAB repeat the following command three times, replacing SETTING with base, eight, then double. All three can share a fresh DEST. Cached held gates from fits69.py can be supplied with --gates for the first two settings. The doubling run ignores all cached gates. The elapsed times will differ. Compare the setting-pool files as parsed JSON objects.

    python -B records82.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode SETTING --jobs 6

The program checks the initial and revised component links, peak agreement, and reference areas. In base mode it also checks the stored Panel decisions, error totals, pass bit sets and number of large artificial patches against the earlier comparison. For a small run use --test with a separate destination. This subset cannot be used for the full tabulation.
