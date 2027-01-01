# Comparing area and contact on identical inputs

Download [coal-raw-windows.zip](./coal-raw-windows.zip), SHA-256 cf0f0e6d0a698169802cb53d3f72229f96c9c2e26fa14304d55a87a635a837fa. Extract it into a fresh directory and run from there with standard Python 3.10 or later.

    python -I -B summary100.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results100.json')"

The stored data cover every initial detection in the original and two repeat fits, and all geographic refits of the original fit. These are retrospective diagnostics, as detailed in plan100.md. The assigned pairs have separate initial reference matches. Their physical identity and time to review remain unmeasured. The spatial groups are the same as before.

### Reading the numbers

The four areas files give, for every tile in initial raster order, the window area, initial component size inside the window, 28 largest connected differences on raw predictions within that window, 28 within the corresponding Joint record, eight raw differences from the initial map within the window (largest component), and the maximum of the analogous 28 visible areas from Independent. Prompt pairs use zero-based lexicographic order. The summary checks both protected maxima against the previous package, validates changed partners using the peak lists and checks their raw and visible areas.

The lists use all records with descending priority and final ties by numeric tile then raster order. Raw uses the maximum of the first 28 differences, fraction divides by window area, base takes the maximum difference from the initial map, and size uses initial component area. Alarm prioritizes records incident to an intersection edge and orders them by score. Alarm plus another metric replaces the score by that metric. Occurrences count an edge at most once per prompt.

In results100.json each inspection total, budget row and geographic row contains, in order, the numbers of records selected, their tiles, distinct incident alarm edges, alarm edge occurrences over the layers, actual peak pairs reached, selected endpoints of separately assigned peak pairs, unmatched selections, and separately assigned pairs reached intermittently merged, always merged and in all. An edge or pair is counted once as soon as either endpoint is selected. Steps is the list of first ranks of distinct assigned pairs, including repeated ranks if a new record reveals multiple pairs. Swaps counts replacements in equal-length lists using Independent versus Joint area.

Event rows give comparisons, unique record IDs and distinct tiles at seven successive stages: all, raw in the entire window, visible on the protected record, supported by a path, passing reference agreement and the path test, intersecting the annotation, and fully inside. All refers to record comparisons with changed partners. Unchanged includes merged (the same nonempty set) and apart (both empty). See the [earlier archive](https://github.com/answer112/coal-map-survey/blob/5980a61246d8b0d634c20935a62031f16d1fb439/coal-alarm-lists.md) for the other fields, input definitions and underlying generation scripts.

Matched assignments, record categories and groups used only in scoring come from the [request controls](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md) and [partner tables](https://github.com/answer112/coal-map-survey/blob/de1db6561e33b1232076b0d429b80481b13c9312/coal-prompt-links.md). The [preceding package](https://github.com/answer112/coal-map-survey/blob/145ff40fe58bb50f31c2ddbd68bbc664418738d0/coal-path-updates.md) verifies the record-level counts and the [guide](https://github.com/answer112/coal-map-survey/blob/944fd4c0787c5b8fdef36283b1f4de917f380118/coal-inspections.md) links the model code. No source label masks, satellite images or model weights are included here.

## Rebuilding from the original labels and saved model outputs

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Extract [alternate geometry](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) to SHAPE. DATA includes the two subdirectories clear29 and clear47 from the archived detector traces. For SETTING use eight, clear29 and clear47. The modes clear29 and clear47 can reconstruct the planning masks from scratch, which takes longer. Leave assertions enabled and use fresh destinations.

    python -B protected100.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --shape SHAPE --mode SETTING --gates CACHE/external.npz --jobs 6

Copy the two coal files, the two eight files, both clear files, groups81.json and results91.json from this download into DEST. Run summary100.py with DEST as its input directory. The execution time logs are excluded from the summary.

