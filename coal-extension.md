# Changes to an earlier eight-map release

Download [coal-extension.zip](./coal-extension.zip), SHA-256 b31eb5d670cc6d86d314751b23422ba12c8b5e0c301f3aa97eaf7814893468ce. The tests extend the [map error comparison](https://github.com/answer112/coal-map-survey/blob/904f28f719abba34cd3fa7d318c245c7ce5dd331/coal-errors.md). All evaluations reuse CWDset predictions. The comparison of additional detector seeds is on the same development images. The archive contains scripts and derived measurements. It excludes images, reference rasters and model weights.

## Recalculate the tables

Extract to UPDATE. Run these commands from that directory with Python 3.10 or newer. Only the standard library is needed for the numerical tables.

    python -I -B summary86.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results86.json')"

The primary files cover development and held refits. Clear29 and clear47 change only the visual model seed. Within a tile, single denotes Independent, veto applies the global conflict list only to visible differences between independent files, bank is Joint with eight descriptions and expanded uses just those same layers after processing fourteen descriptions. There is no change to the mask or supporting paths of the single method under the veto. Veto locations are omitted from the displayed patch. Rank ties use ascending numeric tile and then initial raster component ID.

- The eight entries of changes give previous foreground, deletions, deletions within the annotation union, deletions in matched windows, deletions in matched windows within the annotation union, and counts by detection. Layers use the two entries each of pairs 1 to 4 in order.
- The 28 rows in pairs follow lexicographic combinations of the eight layer indices starting at zero. The four triples give visible, direct and supported counts under single, veto, bank and expanded. The last two fields split losses of direct and supported pixels from bank to expanded by record.
- Rows under modes have the schema used in the map error comparison. In cases, the fields are raster ID, pair index, largest connected introduced difference, initial assignment (zero for no match), left, top, right, bottom (half-open), touches tile edge, counts on background and annotations, and four sets of measurements. For each method these measurements give total visible, direct and supported differences and largest visible and supported patches for that detection and pair.
- In results86.json, changes to sets give departures then entries. Rank comparisons give shared members, shared members changing position and largest absolute shift among them. Inspection triples are pass, overlap and containment. Each displayed case uses the largest connected introduced patch, ties going to the earliest pair. The summary prepends tile ID and appends ranks in area and score order and pass indicators. Rank 0 means below the visibility cutoff.

## Reconstruct from stored predictions

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

Extract the [alternate detector geometry](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) to SHAPE. Use each of primary, clear29 and clear47 for SETTING in turn, with the same fresh DEST. TRACE/panel66.json is retained for command-line compatibility. No optional caches are needed. To reuse exact caches, --gates accepts the external.npz from the [inspection comparison](https://github.com/answer112/coal-map-survey/blob/496327e5e058226b7d75578b09d8041cb0a0014b/coal-queues.md) and --fitcache accepts the directory produced by fits69.py with clear29.npz and clear47.npz (masks only, distinct from SHAPE). Timing files are incidental. Compare the four non-timing JSON files with the archive.

    python -B records86.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --shape SHAPE --mode SETTING --jobs 6
    python -I -B summary86.py DEST check-from-predictions.json

