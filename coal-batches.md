# Reconstructing batches of detection maps

Numerical checks of map repair, extension from an earlier release, and losses relative to separate cleanup. The same initial mask, geometry and prompt grids underlie all comparisons within each setting. No raw imagery, annotations, checkpoint files or research drafts are distributed.

## Recalculate from the recorded experiment

Download [coal-batches.zip](./coal-batches.zip) and verify SHA-256 c511a6877858b4da7aecdb6dfaa5655338d7b3e58ad195337cd18230d175652a. Extract to BATCH and run from that directory with Python 3.10+ and assertions enabled.

    python -I -B toy84.py
    python -I -B count84.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results84.json')"

These commands need only the standard library. In order the example columns give width, height, triples checked, triples where forgetting the old pair's removed locations changed a final map, and triples in which the visible conflict list differs from the full removal list. Expected rows are (7,1,4096,647,3413) and (4,2,4096,621,819). The example verifies the identities on two small grids. The tabulation checks the quantities derived from saved measurements. Recreating the map operations on real tiles requires the larger inputs below.

## Reconstruct the maps

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

Run the command below three times, replacing SETTING with eight, base and double. Use one new DEST. On base and eight the optional --gates CACHE/external.npz from the [inspection comparison](https://github.com/answer112/coal-map-survey/blob/496327e5e058226b7d75578b09d8041cb0a0014b/coal-queues.md) reduces preparation time. Double recomputes all gates regardless of that flag. Compare the six setting-pool files by parsed value. The job logs record machine-dependent times separately.

    python -B records84.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode SETTING --jobs 6

The script compares the full masks with orders forward and backward, two separately committed batches, and repair from only visible conflicts on independently cleaned layers. The receiver inputs are Boolean images and lists of coordinates. Assertions check exact equality to the simultaneous computation, including the cumulative removal list for extendable releases. Failure of any assertion interrupts the run. Timing is not an endpoint. For the separate spatial footprint check, install rasterio and use the directory containing the original images/val and images/train folders as IMAGES (i.e. point IMAGES at images).

    python -B overlap84.py DEST IMAGES footprints.json

This last check uses bounding extents in UTM 49N and only tests possible overlap of the selected tiles. It cannot establish the identity of a heap across tile boundaries.

## Definitions

- Pool main uses 911 development tiles and held uses 435 tiles in four geographic refits. Eight uses the related eight descriptions rebuilt together. Base uses all fourteen. Double uses fourteen and doubles visual logits. The two batches split eight into the first and last four, and fourteen into the related eight followed by the other six.
- The per-tile modes and meta fields follow [the inspection archive](https://github.com/answer112/coal-map-survey/blob/496327e5e058226b7d75578b09d8041cb0a0014b/coal-queues.md). The two methods are single (Independent) and bank (Joint pruning). One field appended to each event gives the largest connected introduced patch, recorded down to 16 pixels. The final field of each row counts path-supported pixels over all pairs at the peak. The fields of by_peak are conflict locations, pairwise artificial differences, original differences suppressed by joint cleanup, and path support under Independent.
- In trans, flags is the number of visible conflict positions, d the union of individual orphan positions, removed the size of the final removal set, and delta the number of positions removed from at least one independent map. The field art counts introduced differences across pairs. Lost counts original pairwise differences removed by joint pruning and cascade counts those outside flags. Changed_bytes counts compressed TIFF payloads only for changed layers. Single_flags is the payload of all singleton removal lists, including their counts. Truncated and missing count different layer cells when transmitting only the visible removals of the left batch or omitting its removal list entirely. The right batch always carries its full state.
- Results give totals separately at 64 and 16 pixels. For each stratum, s and j denote the two methods. Suffixes v, p, f and in denote the visible queue, path queue, pass and representative inside. Out and add refer to leaving or entering the first 59 or 31 by visible area. Pairloss is the number of detection-pair combinations losing a qualifying supported component. Fake counts affected detections, events counts detection-pair combinations. The events list records numeric tile, one-based initial raster component, match flag, count of large artifact events, largest artificial patch on the detection, path-queue exit, pass exit, pass entry, top-list exit and entry. The field fake_max within aggregated counters sums per-detection maxima and is not a global maximum. Groups use the identifiers in groups81.json.

