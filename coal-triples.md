# Coal waste detections | Correspondence across binary maps

[Download coal-triples.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-triples.zip) (95,451 bytes)

SHA-256

    10332a7a8caea9cab8ca3dd4262db7c5ae1459b0bd64ae12f5a672519c1b70bd

## Decode the maps without the detector

These three examples are binary model outputs derived from GaoFen-2 tiles. They contain neither the original satellite samples nor reference labels. The files are lossless one-bit TIFFs in tile pixel coordinates without map projection or georeferencing. Use Python with NumPy, SciPy and Pillow. Extract the ZIP, change to the resulting folder and run

    python -B reader78.py examples/1039/initial.tif examples/1039/window_C.tif examples/1039/window_D.tif direct.json
    python -B reader78.py examples/1039/initial.tif examples/1039/pair_C.tif examples/1039/pair_D.tif protected.json

The reader takes only three co-registered one-bit TIFF files in the order initial, first and second. Preserve the same pixel grid, orientation and extent. It labels maximal eight-connected foreground components, links masks at intersection over union of at least 0.5, and returns all closed triples, unassigned components and tight boxes. Coordinates are zero based, left and top included, right and bottom excluded. Local IDs follow raster order in each layer. The reader cannot infer original peak coordinates, model scores or the physical nature of a deposit. A complete grouping covers every component in all three maps.

Tile 1039 gives two triples for Window and three for Known pair. Tile 703 gives five and eight. Tile 1424 gives three and four. An output can pass mask overlap while failing the original peak check, which uses additional information. Use a fresh JSON filename for each command.

## Check all summary records

    python -I -B count78.py

This command uses only standard Python 3.10 or later. It checks the per-record indicators and tile totals for readback and the aggregation of eleven spatial groups. The two pools are the original development tiles and geographic refits from the same inventory. These analyses were added after the earlier comparisons.

## Regenerate readback records from saved predictions

Use the [screening guide](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) for DATA, PAIRS, LIST, SCREEN and STABILITY and the [direct comparison guide](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md) for DIRECT. Copy fits69.py and tie69.py from STABILITY, screen72.py from SCREEN and abstain74.py from DIRECT beside triples78.py and reader78.py. Use absolute paths and Python with NumPy, SciPy and Pillow.

    python -B triples78.py DATA PAIRS LIST newtriples.json --held STABILITY --jobs 4 --examples newexamples

The optional examples argument takes a new folder name. Compare newtriples.json to triples78.json as parsed JSON. TIFF compression may depend on software version. Compare decoded pixels. The default rebuilds the geographic gates. If an external.npz for exactly those inputs was previously computed by fits69.py, append --gates CACHE/external.npz to reuse it. Ground truth rasters are unnecessary for this step. We use initial match flags only after decoding.

## C/D spatial groups and normalized edit counts

Use the [binary export guide](https://github.com/answer112/coal-map-survey/blob/ea8350bcf3191db6f0fe8ad84d0f2029cfa3dce9/coal-exports.md) and [stability guide](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md) to obtain the original archives. Replace uppercase arguments with absolute paths. DATA combines records and geometry. STABILITY, DIRECT, EXPORT and PAIRS contain the extracted coal-stability, coal-direct, coal-exports and coal-pairs archives. Keep Python assertions enabled and supply a new output file.

### Arithmetic check

    python -I -B groups78.py DATA STABILITY DIRECT EXPORT quick.json --saved groups78.json

This uses only the Python standard library. The saved file contributes just the 435 held tile inputs. The script recomputes all eleven group summaries and the two pooled rows. Compare quick.json with groups78.json as parsed JSON.

### Rebuild held tile contributions

Copy fits69.py and tie69.py from STABILITY, abstain74.py from DIRECT and screen72.py from the coal-screening archive beside groups78.py. Use NumPy, SciPy, Pillow and the original CWDset labels/train folder as TRAIN_LABELS.

    python -B groups78.py DATA STABILITY DIRECT EXPORT replay.json --pairs PAIRS --labels TRAIN_LABELS --jobs 4

The script rebuilds the masks, tests both Window outputs jointly per tile, computes edit contributions from the original labels and checks the held window areas. A matching held gate cache created with fits69.py can be supplied via `--gates CACHE/external.npz`. No RGB data or model fitting is required. Compare replay.json with groups78.json. The original validation tile contributions remain from EXPORT/pass77.json and are checked against EXPORT/refits77.json. DIRECT supplies the C/D candidate records for both pools.

### Denominators

The main area is stored under clear56.groups in fits69.json. The held area is under external.groups in held69.json. Within each group, counts.coverage.window is the sum of the per-tile unions of all review rectangles. A location in overlapping windows of the same tile counts once. The two requests double the denominator for corrections per 10,000 pixels. Positive means fewer errors than two copies of the initial visual map. Gains and losses use the full Final sets at 64 pixels, aligned by tile and original peak against Window copy. Only initially matched peaks enter the denominator for net gain per 1,000. The two pooled rates use sums before division.

## Data and integrity

The derived masks and counts use [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We processed the data into binary predictions, component assignments, per-tile indicators and grouped counts. No original imagery, label rasters, model weights or manuscript files are included.

    5996684bdac3368710fc8f66baba1ace1cb75a98c97035800d5eb989c33f9efe  count78.py
    98526c4c3810da1a25a81310babcce47dd8e443d1f3dcc2878da94011b76f6d5  examples/1039/initial.tif
    cc7a3dce5e62a3e0bbe328645a229ff646b906f8b5bdf7bd0dfbe16871c178d5  examples/1039/pair_C.tif
    ba5daa0c1535502ce5633a347eff1f331f01301508c61170da3e5b8412817049  examples/1039/pair_D.tif
    cc7a3dce5e62a3e0bbe328645a229ff646b906f8b5bdf7bd0dfbe16871c178d5  examples/1039/window_C.tif
    2352703365d1c406e3b56508a78a9b8eb31ead55e20317e633343c384cf6b093  examples/1039/window_D.tif
    744e7e079bb65f1d177797e69ddc5076fec7b839237c86576e3ba0c8b730e0b1  examples/1424/initial.tif
    ac7d82ac09a311258a7fc82551bae4ffdedc8d0e4406151cf0b6a46ad522dd32  examples/1424/pair_C.tif
    65f182418e6b89ea6f146eab6f312f78ce1113b4c9c325ea26253f61b66785bf  examples/1424/pair_D.tif
    ac7d82ac09a311258a7fc82551bae4ffdedc8d0e4406151cf0b6a46ad522dd32  examples/1424/window_C.tif
    9e9e58923451eaf96c488aaacb4f87cad762afae5352b2fdc9a7d699709d0904  examples/1424/window_D.tif
    1dfbb86bb3af211547e46cafd65d98508edf936fcff368fd9c9c004abf28eab9  examples/703/initial.tif
    a40d8129b45f173f4f67c9fee9012d09aaa93e859e5d665c47b272e136f23b98  examples/703/pair_C.tif
    2018eb17f2ca436679a2e24210ea98a6ee6733a24feb9e97f8481658993e57f3  examples/703/pair_D.tif
    acd0dcd88f35897f0d6933388eb338dbd3e4b7e2058d937e386dc6aaedc9b037  examples/703/window_C.tif
    5ab91b266601b42159a82a9d06d04296a4bca94f5ce5afa191c120a33e5376a4  examples/703/window_D.tif
    34a9dd82953422e76f5fd679dd3c9bea55afd4eb0b2cf65c43c9d47c46088b56  groups78.json
    69f9699874e7221cae00a5c3f2bd112741a0342c4d1f4f9ba7b452664c34c850  groups78.py
    d8fd4f2768c2c44ba44fa99a7c4194daaf5d9ed39463cacedd4c0e12bbcf9e23  reader78.py
    0d7d4b174c01ad969e4a125d663829b93144e7d84d2714d9f5dd51cb295f3f5f  triples78.json
    99ded294e09bc2624b904e685fb27dbf21a681998765b0ec4cd159ff531392de  triples78.py
