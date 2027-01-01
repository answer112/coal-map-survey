# Comparing four and eight neighbors in a fixed set of eight predictions

Download [coal-adjacency.zip](./coal-adjacency.zip). SHA-256 83b794e35da97dd9b9d41e54be44761edd89cb57ee1d805631b88f1b040f100c. Retrospective comparison using the same image tiles and frozen responses as [the merger audit](https://github.com/answer112/coal-map-survey/blob/18656a817e4029b1bd9d75083541722fc73c3479/coal-mergers.md). Only scripts and derived numerical measurements are included.

## Recalculate the tables

Extract and run from the archive directory in Python 3.10 or later with assertions enabled. This stage uses only the standard library.

    python -I -B summary90.py . . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results90.json')"

The eight and four files use each connectivity rule throughout. Mergers and groups81 are the earlier eight and groups81 measurements from the merger audit. Comparison is the eight file from the [priority archive](https://github.com/answer112/coal-map-survey/blob/88b7a401c0bc3204cdc531e3ebb13a9528e24d17/coal-priorities.md). The script tests eight-neighbor assignments, identity, measurement of changes and stability against the earlier analyses.

Each group in results90 has original and introduced pixel differences counted once per pair. For the geographic figure plot 100 times bad_match/matched, 1000 times single.fake/(single.kept+single.fake) and 1000 times lost/single.kept. Group numbers for the refits run from zero to three in West, South, East, North order. The matched strata give [mean record mask IoU, Stable, Path, Pass, mean over prompts with a merger, number of records with a merger]. Means give equal weight to each included record. Distinct and Same use the failure sets of the earlier merger audit under eight neighbors. Conflict conditions only on there being an artificial difference anywhere on the tile. Protected entries give error changes per 10,000 layer pixels across all and matched windows. Pass overlap counts Full only, both and Joint only. Concurrent requires passing, complete readback and stability on all layers.

## Rebuild the per-tile results with CWDset labels

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3



Use the unmodified scores files beside rebuild90.py. These store peak coordinates and mean sigmoid confidences, preserving ranking outside the stored logit band. For four neighbors the code uses the original scores in the active band and regenerates every component, assignment, window and gate. The TRACE argument is unused, retained for interface compatibility. Use a fresh DEST. The second argument to summary90.py below is the unmodified archive directory.

    python -B rebuild90.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode eight --gates CACHE/external.npz --jobs 6
    python -B rebuild90.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode four --jobs 6
    python -I -B summary90.py DEST . check2.json

Compare check2.json against results90.json. Timings are not used. If the continuous detector logits are available separately, compact90.py DATA STABILITY MAIN FOLDS NEWDIR regenerates the two score files from MAIN/logits.npy and FOLDS/fit0/logits.npy through FOLDS/fit3/logits.npy. Both arrays and tiles must follow the archived order. The helper checks the band and sign bits and the original eight-neighbor peaks. The score files suffice for replay.

Rows in each four or eight tile record follow initial raster order. Fields are initial reference ID (zero if absent), correct readback, initial overlap, stable, path, pass, supported difference count, initial mask counts, layer mask counts, and per-layer merger indicators. Each mask count is [intersection, union] with the assigned annotation. For Full the positive side of a change must contain the single peak. A passing pair needs both sides to meet the reference checks. Disappearance gives zero intersection.

