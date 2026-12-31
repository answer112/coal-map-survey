# Coal waste records | Path support across descriptions and inspection budgets

Four scripts recheck candidate eligibility and foreground paths on stored predictions. The results cover English comparisons, six English-Chinese pairs, three visual score scales and score-ranked inspection on the original and geographically separated refits. These analyses reuse the same source dataset.

[Download coal-screening.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-screening.zip) (280,978 bytes)

SHA-256 of ZIP

    3bed3f4966a8ff1e236c4e657105e50e931206ff8d6c25f815d39ac06c239020

## Files and inputs

Follow the [inspection guide](https://github.com/answer112/coal-map-survey/blob/9af436b6628b6c6c7c1e68abcbb2e5c3db1e190e/coal-inspection.md) for DATA (records plus geometry), LIST, PAIRS, AUDIT, SCOPE and STABILITY. Extract [foreground paths](https://github.com/answer112/coal-map-survey/blob/d67b607b184305049c974d33673b1ba5653361ce/coal-paths.md) into PATHS and [scale inputs](https://github.com/answer112/coal-map-survey/blob/74a0966afef6fd7f11662b80dc86959e3d6a6018/coal-updates.md) into UPDATES. Keep the original directory contents. Each linked guide identifies its input versions and ZIP checksum.

Use Python with assertions enabled, NumPy, SciPy and Pillow. Replace uppercase paths with absolute paths. Use the original CWDset labels/val and labels/train TIFF directories for VAL_LABELS and TRAIN_LABELS. Work in the extracted screening folder. Copy fits69.py and tie69.py from STABILITY and path71.py from PATHS into this folder alongside the four scripts. The commands use the CPU and require no RGB imagery or model weights. Give each output a new filename.

## Replay

    python -B bilingual72.py DATA LIST PAIRS AUDIT STABILITY PATHS VAL_LABELS bilingual2.json --jobs 2
    python -B english72.py DATA LIST PAIRS AUDIT VAL_LABELS PATHS/owned_main.json english2.json --jobs 2
    python -B scale72.py DATA LIST SCOPE UPDATES/rescale_band.npz scales2.json --rank PATHS/rank71.json --path PATHS/owned_main.json
    python -B screen72.py DATA PAIRS VAL_LABELS main2.json --list LIST --jobs 2
    python -B screen72.py DATA PAIRS TRAIN_LABELS held2.json --held STABILITY --jobs 2

Compare the parsed outputs in order with bilingual72.json, english72.json, scale72.json, screen_main.json and screen_held.json. The scale command uses archived numerical inputs only. The two optional checks compare against the earlier ranking and path records. The held command reconstructs gates for 435 tiles using the four spatial refits.

## Counting units

A candidate identifies a method, description pair, numeric tile and original peak. Repeated comparisons can involve the same peak. In english72.json, pair 0 is C/D, pairs 1 to 4 are rewordings and pairs 5 and 6 change the target scope. The six bilingual pairs follow the ordering in AUDIT/phrases65.json. The screening files use D for Known pair.

Path support requires a unique original peak in the unrestricted foreground component and a path to that peak in its intersection with the displayed component. The 64-pixel test uses the largest eight-connected patch after filtering. Inspection queues use the original detector score in descending order with numeric tile and peak as tie breaks. Read the notes in each file for the eligibility, reference and location tests.

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modifications include path and patch classifications, detector scores and reference overlap counts. Source imagery, reference rasters and model weights are excluded.

## SHA-256 of the nine extracted files

    90f9dfafef2f705d7ba95f6f970cbedb9233a5319236ac93b44605447873b54a  bilingual72.json
    5412065e9d60ba15ebcc2621eae726230ef0c25cdb194e3c6f2a8f0424d15380  bilingual72.py
    ce6b523667f3729501e83c725977f1a47e4a537aabb230bddd183ead7bfc910e  english72.json
    5872219edb97027892e1ea335bb6a3c6c673d8c90d0b851617e6cc1da4ec8541  english72.py
    1f9ce443f47a80805375abe71405a9ebbc3c65b4c814c5cf55514dc4774ffa22  scale72.json
    c8fe0ae2e6752573cca435667bd369eda01322e5a227e338155315155ba8e0f2  scale72.py
    2b907c172889a425599e77d351a151daeb4af2361f35fdd0628f6ecdf2f1dd9a  screen72.py
    c250d4fb719f4fd5c3797abf86726d90b04a6e004d40a9c8b81eff2e0961159b  screen_held.json
    ca88d0526d1efc9366b4243ecf6893c3aa57772a7994d3eb67bc9c23d7a16b3e  screen_main.json
