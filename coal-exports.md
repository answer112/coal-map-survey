# Coal waste detections | Binary export, connectivity and refitting

[Download coal-exports.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-exports.zip) (270,252 bytes)

SHA-256

    a60b3078ac3d4a217c14c279025348950c75b3809dd006694132cee03ec628a2

## Check saved records

Extract the seven files and use Python 3.10 or later in that folder.

    python -I -B count77.py

This standard-library check combines the saved counts and record identifiers. It checks the tile partition, three connectivity settings, inspection budgets and cross-fit overlap by annotation ID. These are retrospective sensitivity analyses of C/D on the same tiles. See the [control and wording archive](https://github.com/answer112/coal-map-survey/blob/9ba459778e0230713689468a674902db2eccbe6a/coal-competitors.md) and the [earlier index](https://github.com/answer112/coal-map-survey/blob/3314ab318e7ee8e7f6d015e333207accbe5c2d5b/coal-guide.md) for other comparisons.

## Preserving complete windows

For new computations from the saved predictions, use NumPy, SciPy and Pillow. Keep assertions enabled and use a fresh output path per command. Follow the [screening guide](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) for DATA, LIST, PAIRS, STABILITY and VAL_LABELS. SCREEN and DIRECT are the extracted [screening](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) and [direct comparison](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md) archives. Copy fits69.py and tie69.py from STABILITY, screen72.py from SCREEN and abstain74.py from DIRECT beside pass77.py. Use absolute paths.

    python -B pass77.py DATA LIST PAIRS VAL_LABELS DIRECT/abstain74.json out.json --jobs 4

Compare the parsed JSON with pass77.json. Component and localpair in this file select windowed predictions for each passing region and use Region and Known pair elsewhere, respectively. Tile uses the same test for the whole tile with Region as the alternative. The test always uses the two requests together. Freeze uses the initial visual components in failing regions. Initial always exports the original mask.

## Rechecking C/D after refitting

Use Python with assertions enabled, NumPy, SciPy and Pillow. Follow the [stability guide](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md) for DATA (merged records and geometry), PAIRS, SHAPE, STABILITY and VAL_LABELS (original CWDset labels/val TIFFs). SCREEN and DIRECT are the extracted coal-screening and coal-direct archives.

Copy fits69.py and tie69.py from STABILITY, screen72.py from SCREEN, and abstain74.py from DIRECT beside refits77.py. Use absolute paths for the uppercase arguments and a fresh output filename.

    python -B refits77.py DATA PAIRS SHAPE VAL_LABELS STABILITY/fits69.json DIRECT/abstain74.json replay.json --jobs 4

Compare replay.json and refits77.json as parsed JSON. The default rebuilds all gates from saved numerical predictions. If all four cached gate files from fits69.py exist for the same inputs, append `--gates CACHE`. CACHE must contain clear56.npz, clear29.npz, clear47.npz and buffer56.npz. These gate files differ from similarly named score files in SHAPE.

The script checks the published fit totals and seven spatial groups, then checks the original fit against the DIRECT candidate records. No RGB imagery, neural training or model weights are needed. The conditional rule keeps the Window copy masks only where the whole tile passes all export tests jointly for both requests. Otherwise it uses Region for that tile. Peak IDs are comparable only within a fit. Cross-fit overlap uses the original tile and annotation IDs.

## Edge connectivity on the main C/D masks

Use DATA, LIST, AUDIT and STABILITY as defined in the [inspection guide](https://github.com/answer112/coal-map-survey/blob/9af436b6628b6c6c7c1e68abcbb2e5c3db1e190e/coal-inspection.md). INSPECTION contains corner70.json. DIRECT is the [direct comparison archive](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md) with abstain74.json. VAL_LABELS is the CWDset labels/val folder. Use absolute paths, Python with assertions enabled, NumPy, SciPy and Pillow.

    python -B four77.py DATA LIST AUDIT STABILITY INSPECTION DIRECT VAL_LABELS out.json --jobs 3

Compare the parsed output against four77.json. All C/D binary maps, original peaks, source choices and initial reference assignments are fixed. The original eight-connected visual mask and eight-connected reference determine initial eligibility throughout.

- Eight uses eight neighbors for all tests.
- Patch4 changes only the connected patch test, for both direct differences and those with a supported path.
- Four also uses four neighbors for the displayed and unrestricted peak components, the competing peak test and the path in their intersection.

Each primary comparison excludes any record with an indirect change or a peak absent or merged in either displayed request. The optional diagnostic allow_indirect removes only the indirect-change exclusion. The separate bridge check toggles two cells in the D window copy on tile 1424. It does not alter the study outputs.

## Data and file digests

The numbers derive from model predictions and [CWDset by Dou et al.](https://doi.org/10.5281/zenodo.22950251) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The data were processed into tile statistics, component and path diagnostics, and record-level evaluations. No source imagery, label rasters, model weights or manuscripts are included.

    86d2896b6ac27c7790699b3726c1cd57251e5a60d32123b9a133848b4d7250a4  count77.py
    2d156f436c5a8d07e69b14fce7a6fdad97e59fcabd750325b13315a11db20f0d  four77.json
    f7b4d5532fc6e8d9a16da75db9ab9a5556c4057fc39e190c9b63f461c9b40427  four77.py
    a7520ad46fe9596cb5798cc19abac1548f6297702c3d7467c987d64a9bf79a5c  pass77.json
    a2f12da0ca17308e94046e507772781d4c8dfd901033ab9f9240fd157ccaf356  pass77.py
    41a2ee6bfca0e4442743160e291e474c9405702f374be09c51e6fb2de04b7e92  refits77.json
    6f802a3975bb12278e7102f4e7e0eb95b6256758b78fe97ca2998b55fb9799e0  refits77.py
