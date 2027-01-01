# Tracking the same response through changes of footprint

[Download coal-patch-retention.zip](./coal-patch-retention.zip), SHA-256 b15770e16b662f9af657e16db3a96bb64fba0371401a3b81310f7acaf7cbb7e5. Extract to an empty directory and run there with standard Python 3.10 or newer.

    python -I -B summary106.py . check.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert f('check.json')==f('results106.json')"

This checks the measurements from the included derived records. For image-level processing and readback see the last section. There are no original images, annotation rasters, pretrained models or manuscript files in this package. The comparisons are retrospective. Geographic refits reuse training areas. None is a new regional sample.

## What is held fixed

See the [footprint guide](https://github.com/answer112/coal-map-survey/blob/4784724604f2533fc45da2cd7f0b618b854ba885/coal-stack-choice.md) for the four selections. J denotes joint pruning and U the first cut weighted by path support. T chooses the higher supported total between J and U for a complete tile (J on ties). C chooses per peak with the second cut. P denotes the initial map and R the unprotected raw predictions. Here the starting set comes from R. A raw response at a record has foreground in the single-peak component and background in the opposite request. The two raw masks must satisfy the reference tests for the pair to pass. Neither of the two cuts uses these tests.

The coal and double files refer to the original visual coefficient and its doubled value. Both keep the original initial assignment. Error arrays give counts of missed and false foreground over the union of the fixed windows within a run, summed over eight requests. For each detection in peak order the five fields are

1. Reference ID (0 if unmatched), edge indicator, eligibility, raw stability, group by peak partners, initial mask intersection and union with the reference, then eight pairs of raw counts. The raw mask follows the peak even if merged. Absence gives zero overlap.
2. Largest passing raw patch size per unordered pair in lexicographic order (eight layers, numbered from zero). Values under 16 are stored as zero.
3. Each output gives the number of supported pixel and pair combinations, stability, reference overlaps and pair evidence. Each event contains pair index, largest output area (values below 16 stored as zero), pass of the reference checks, largest connected surviving area in the original patch, surviving cell count, intersection of the two selected patches, and number of cells of the output patch in its assigned reference. We store eligible events with raw or output area of at least 16 after the indicated filters. The new output can pass under a different pair even if the largest original patch splits.
4. Positive part of C minus T at each cell in supported pair counts, summed over the record, initial false positives, initial missed foreground of any label and initial missed cells of the assigned reference.
5. Same with the two outputs reversed.

In results106.json, id and pair use the same column order for the original winning patch per detection and for one winning patch per passing comparison. Ties use the first pair then the first raster cell. Entries give denominator, any passing pair at this identifier, same pair, threshold reached in the original patch, original patch intact, selected output intersects the original patch by at least the threshold, identical selected patches, failed reference checks, failed area only, initial area, surviving area, and surviving area with reference checks. New passes absent from the starting set are counted separately. Results include original and doubled visual scores with the same thresholds. Groups refer to the archived spatial design. The baseline files are copied from the [adjacency experiment](https://github.com/answer112/coal-map-survey/blob/24ccaaf9778dddf9ff8fa7e7f7d05c1a10d045d2/coal-adjacency.md) to cross-check record-level outcomes.

## Rebuilding from the original labels and saved model outputs

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy, Pillow and Rasterio (tested with 1.5.2 and GDAL 3.12.2). Keep the original grid and coordinate system in each source label file. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Use coal and double in turn for SETTING. Use the same new empty DEST for both. The second setting rebuilds the geometry. Keep assertions enabled.

    python -B protected106.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode SETTING --gates CACHE/external.npz --jobs 6

Copy groups81.json and the two baseline files from the download to DEST, run summary106.py using DEST as input and compare with results106.json. Timing files are ignored.

