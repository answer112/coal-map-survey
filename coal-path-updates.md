# Updating path evidence after merging releases

Download [coal-path-updates.zip](./coal-path-updates.zip), SHA-256 240463bcf7a4e8e08bc31b3b1b9e295b766d970a991e4ed5a71b7613599a69b9. Use Python 3.10 or later. Extract the archive in its own folder and run these commands there.

    python -I -B toy98.py
    python -I -B summary98.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results98.json')"

The archive includes the numerical inputs and reconstruction scripts. No source images, reference rasters, model weights or text of a paper are included. The previous [request controls](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md), [alarm calculations](https://github.com/answer112/coal-map-survey/blob/bef714f6a25e6966b6344bdbb6114adc62681b60/coal-alarms.md) and [record links](https://github.com/answer112/coal-map-survey/blob/de1db6561e33b1232076b0d429b80481b13c9312/coal-prompt-links.md) give the origins of coal, groups, audit and results91 files. See the [index](https://github.com/answer112/coal-map-survey/blob/944fd4c0787c5b8fdef36283b1f4de917f380118/coal-inspections.md) for the underlying experiments.

## Records

Cross tabulates the same initial matches, in order giving group size, local alarms, complete links, visible area test, supported area test, Pass, Hit, In and both locations allowing the largest patch from any passing pair. Linked and broken split the varying group by all 36 links. Distinct is a separate overlapping group defined by any merger with an independently assigned detection. Thresholds are 16 and 64 cells.

The patch files contain one row per initial detection passing with both coal and a particular control at 64 cells. Each row gives detection number, the two patch summaries, intersection size, intersection in the assigned annotation and initial errors on common cells. Each patch summary gives size, area inside the assigned annotation and any annotation, number of initial errors corrected and introduced by switching the bit, and pair index in zero-based combination order. Pixel totals count a location again if selected on another record. Mean and median use equal record weights. The middle example is selected as specified in plan98.md.

## Batch updates

The producer records one support bit for every foreground cell per layer. The recipient uses the current masks, initial mask, peaks, removal sets and these bits. The merge function does not receive the original predictions. It removes the newly forbidden positions and retains components of the clipped support set that contain a peak. The join function compares all maps, removal sets and full support masks with a single run on the combined requests. Equality at this level checks all within-batch and cross-batch differences, including flags where no difference is yet visible. A separate five-by-five example in toy98.py checks why clipping alone can fail.

Sizes entries correspond to four, four, eight, six and fourteen layers. Each vector gives TIFF bytes, removal bytes, compressed varying-position flags, compressed all-foreground flags, compressed raw masks and compressed XOR of raw and delivered masks, followed by a foreground pixel count. Peak coordinates cost an additional three bytes per record once. The eight plus six computation concatenates the eight main requests and C, D and the last four requests. Only order-independent measurements are compared with the fourteen-request study. Compression uses zlib level nine with one stream per tile per batch and data type. Flags are in raster then layer order and baseline bitmaps in layer then raster order. The use of raw masks or XOR differences preserves more information than path evidence.

Each left and right vector counts visible and supported differences within the indicated batch after merging, visible and supported cross-batch differences whose foreground belongs to that batch, foreground entries not coded by old varying-position flags, comparisons needing those entries and the subset supported, clipped entries failing the subsequent path test and the comparisons affected, then deletions in the delivered layers. Missing and clipped count affected tiles. No part of this analysis measures time spent on visual interpretation.

## Rebuilding from the original labels and saved prediction grids

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Extract the [matched terms archive](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md) into CONTROLS. Run from the directory containing protected98.py. Use fresh output names and keep assertions on.

    python -B protected98.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --controls CONTROLS --mode patch --gates CACHE/external.npz --jobs 6
    python -B protected98.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --controls CONTROLS --mode merge --gates CACHE/external.npz --jobs 6

Copy both audit files, both coal files, groups81.json and results91.json into DEST, then run the summary there. Files ending in -time.json are local execution records excluded from the summary.

