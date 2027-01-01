# Reading eight prompt layers against the initial detection map

Download [coal-identity.zip](./coal-identity.zip), SHA-256 31874bae25694c9c93cb8b7c64a416d377f9d4ae5589cb1c8cb0d11f670830ae. Recalculate from per-tile observations using only the Python 3.10+ standard library. The release includes derived measurements, scripts and the two numerical primary files from the [extension study](https://github.com/answer112/coal-map-survey/blob/8dc9b26181ac4f64485491e39412ba51b4eaa0e8/coal-extension.md). It does not contain imagery, label rasters, individual manuscript figures, model weights or review files.

## Quick check

Extract and run in the resulting directory with assertions enabled.

    python -I -B summary88.py . . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results88.json')"

## Detailed reconstruction

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the image ordering, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Run once with SETTING eight and again with SETTING image. The planning input is the only change. The parser retains the trace path for compatibility with the queue scripts. Use the same new destination. From the extracted directory run the following commands.

    python -B records88.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode SETTING --gates CACHE/external.npz --jobs 6
    python -B case88.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST/case88.json
    python -I -B summary88.py DEST . verify.json

Compare verify.json with results88.json. Compare case88.json separately. Optional timing logs are not inputs. The case analysis computes all 36 intersection and union areas, with initial layer zero and the following layers in table order. For the initial component numbered 2 it gives the list of original peak identifiers present in each matched component. Do not replace an initial component identifier with the index of a peak in an internal array. Identifiers here use the initial label raster.

## Field definitions

- In the identity section of each eight file, full, window and joint use the same initial mask. Full uses the eight raw requests. Window copies predictions within the union of windows only. Joint uses the common gate.
- Each row gives initial raster component, assigned annotation (0 for unmatched), prompt count losing its peak, prompt count merging it with another, eight links to the original, all 36 links, number of returned partners without the correct singleton peak set, correct closed group, then box and window tests in succession. The final field is a separate assessment of agreement with the initial annotation on all eight revised layers. It does not require the initial-to-output correspondence test. The TIFF matching step uses only the binary arrays. Peak coordinates and annotation assignments are applied afterward.
- Lost and merge may overlap. The disjoint counts in results88.json use missing first, then merged, unlinked, open, different and correct. Misread is closed minus correct. Stable gain and loss compare Joint with the corresponding row. Rescued counts initially matched records failing correct recovery, regardless of the cause. Conservative uses the window or full release only where every component passes window, box, linkage and peak conditions with no orphan, reverting the whole tile otherwise.
- Text and image use the same eight predicted fields. Geometry counts the union of windows, fixed switches, expanded switches and switches after pruning. Changes and path sum over 28 comparisons. Cutoff and ranks entries give visible, initially matched among visible, supported, Pass, Hit and In. Ranks use area followed by score. Common64 and common16 give shared passes, text-only passes and image-order-only passes. Positive net means additional errors relative to the initial map, first all windows then matched windows. Identity adds a third total over the whole tile.
- Concentration vectors give artificial, visible, direct, direct lost under Joint, supported, supported lost under Joint, direct lost under viewer veto and supported lost under viewer veto, each relative to Independent. Local pools all affected tiles. Worst selects the largest count of artificial disagreements. No repeated pair, tile, detection or list entry is treated as an independent replication.

