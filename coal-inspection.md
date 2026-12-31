# Coal waste records | Inspection budgets and component connectivity

This package contains two queue evaluations, an audit of candidate selection and a post hoc connectivity check. All use existing C and D predictions. The main pool consists of 911 previously examined CWDset validation tiles. The four spatial refits contribute 435 held predictions from the same dataset's training pool. The results describe retrospective checks on these two pools.

[Download coal-inspection.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-inspection.zip) (221,297 bytes)

SHA-256 of ZIP

    e57a80d3c3f3adf2b925d95137fa7bbb5b20438fa0dc9d0bd6eabbc8af033231

## Files and inputs

Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Extract [known pairs](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) into PAIRS. Extract [record comparisons](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md) into AUDIT. Extract [mask and vocabulary results](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md) into TRACE. Extract [scales and locations](https://github.com/answer112/coal-map-survey/blob/428dd060f2d68990820a6f7f5e8b81d25595c955/coal-scope.md) into SCOPE. Extract [geographic refits and selection rules](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md) into STABILITY. Check downloads against each archive's SHA-256.

Use Python with assertions enabled, NumPy, SciPy and Pillow. Replace uppercase paths by the corresponding local directories. For VAL_LABELS and TRAIN_LABELS use labels/val and labels/train from the original CWDset distribution. Supply the original binary TIFFs with their numeric stems. These commands run on the CPU without model weights, RGB images or feature extraction. Use new output paths.

## Inspection queues

Read budget-plan70.md. Copy budget70.py into STABILITY alongside fits69.py and tie69.py. Run these commands there using absolute input paths.

    python -B budget70.py DATA PAIRS VAL_LABELS main2.json --list LIST --jobs 2
    python -B budget70.py DATA PAIRS TRAIN_LABELS held2.json --held STABILITY --jobs 2

Compare the parsed outputs with main.json and held.json, respectively. The first command reads the archived list masks. The second reconstructs the gates for each held tile from the supplied predictions. The held pool combines scores from four separately fitted detectors. Its group field gives the four test folds. The main group field uses the seven spatial identifiers. Group counts use the 64-pixel cutoff.

A record is a numeric tile ID and a one-based peak index for one method. The primary queue retains separate predictions for both requests with no indirect ownership changes and a direct difference patch of at least 64 eight-connected pixels. The other cutoffs are 16 and 1. Area is the largest such patch size. Tied patches use the first pixel in row-major order. Queues are formed before checking outcomes.

For each cutoff, filter records by method and minimum area. Rank by descending detector score, breaking ties by increasing numeric tile ID and then increasing peak index. The area control substitutes decreasing area for score. The tile control uses increasing tile ID and peak index alone. The stored record order is not a ranking. The expected strict count under uniform sampling equals the budget times the fraction passing the strict checks in the full queue. The common budget is the smallest available queue across List, Region and Known pair at that cutoff. The other budgets are 10, 25, 50 and 100 where available.

Matched indicates an initial box assignment. Both requires box IoU of at least 0.5 for both updated components against that same assignment. Strict also requires the original peak in its assigned reference mask and mask IoUs of at least 0.5 before and after both updates. The area cutoff remains a separate filter on the individual records. Inside, cross and outside describe the selected patch's intersection with the assigned reference or the union of all references. The counts measure records inspected. They do not establish review time or the number of correct revisions.

## Candidate selection and connectivity

Return to the directory containing phases70.py and corner70.py. Compare the resulting JSON values with phases70.json and corner70.json.

    python -B phases70.py DATA LIST AUDIT TRACE SCOPE phases2.json
    python -B corner70.py DATA LIST AUDIT TRACE STABILITY VAL_LABELS corner2.json

The first command uses archived numerical records only. It compares the exact cut with repeated removal of positive choices that violate an implication, a region decision, a fixed list and a raw/list rule. Violation denotes a tile with an initially violated implication. A change of candidate can leave the set of differing pixels unchanged.

The second command fixes the original binary predictions, peaks, assignments, windows and eight-connected reference components. It first changes only the connectivity used to measure patches of direct differences. It then extracts four-connected components containing the same peaks from the fixed predictions and measures four-connected patches. Read the notes field for the denominator, edge definition and transition keys. The contacts section includes paired C and D scores for each original peak sharing a window-copy component with another initially assigned peak. Merged overlaps describe the shared footprint and do not count as separate detections.

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modifications include derived candidate summaries, tile and peak identifiers, component overlaps and geographic group counts. Source images, reference rasters, pretrained weights and encoders are excluded.

## SHA-256 of the eight extracted files

    74219937b5e152f06672049f28f5fca9aa8e80134173299042fb3f5b506a02f4  budget-plan70.md
    0f2418411b9d36bd239adae5818e1fcfcf0cac72ac16c2624a4807baca7f56dd  budget70.py
    a4c9d441d9508ea9f24f8c4d278011f018946c6d0cf4afec382d69250313de45  corner70.json
    f9243e57e35bdd2b7d4446b4160092bf90384e00eeaaeea92fb90dee27385b73  corner70.py
    7909e60f48a91cd6c8614142c9b746841a677669c85efd621e484edfb4067bfd  held.json
    8ad797134d1563bafde73a63d5693c06a8c7636bb0e3a2b4de1d89e63264189d  main.json
    dc2aa4b9d06f78ed934cb74c4acef6216e1eaec00df2d286216484b63a11efeb  phases70.json
    781a3ebb14df49955f3fe26e9436cd80d42ad3c5a67a4ea6a561f4bf46871af3  phases70.py
