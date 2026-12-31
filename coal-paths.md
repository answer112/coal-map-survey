# Coal waste records | Paths, merged footprints and inspection order

These checks use fixed predictions from the 911 development tiles and four spatial refits on 435 other tiles from the same dataset. All comparisons are retrospective.

[Download coal-paths.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-paths.zip) (536,084 bytes)

SHA-256 of ZIP

    874a8e9a47e080e734e7f5b10b9780756f1021074e190db7c6110c27f9252ec0

## Files and inputs

Use the [inspection guide](https://github.com/answer112/coal-map-survey/blob/9af436b6628b6c6c7c1e68abcbb2e5c3db1e190e/coal-inspection.md) to prepare DATA (records plus geometry), LIST, PAIRS, AUDIT, TRACE, SCOPE and STABILITY. Extract the inspection ZIP itself into INSPECTION. Extract [shared edits](https://github.com/answer112/coal-map-survey/blob/da6395d270259ef76270998d0468b665d872a6bc/coal-edits.md) into SHARE and [scale inputs](https://github.com/answer112/coal-map-survey/blob/74a0966afef6fd7f11662b80dc86959e3d6a6018/coal-updates.md) into UPDATES.

Use Python with assertions enabled, NumPy, SciPy and Pillow. Replace uppercase paths with absolute paths. VAL_LABELS and TRAIN_LABELS denote the original CWDset labels/val and labels/train TIFF directories. Use new output files. These commands run on the CPU. No RGB imagery, training or model weights are needed.

## Foreground paths

Copy path71.py into STABILITY beside fits69.py and tie69.py. Run both commands there and compare the parsed output with owned_main.json and owned_held.json, respectively.

    python -B path71.py DATA PAIRS VAL_LABELS main2.json --list LIST --jobs 2
    python -B path71.py DATA PAIRS TRAIN_LABELS held2.json --held STABILITY --jobs 2

The first command uses archived gates. The second reconstructs gates from the held predictions. Read path-plan71.md and the notes in both results. F counts displayed differences. U requires a unique original peak in the unrestricted component and a path to it in the overlap of the unrestricted and displayed foreground. R also checks uniqueness after taking the union with the displayed map.

## Coverage, selection and ranking

Return to the directory containing this package. The following commands reproduce union71.json, phases71.json and rank71.json. Keep the spatial tags of the original label TIFFs. The rank comparison takes main.json and held.json from INSPECTION, the earlier budget analysis.

    python -B union71.py DATA LIST AUDIT TRACE STABILITY INSPECTION VAL_LABELS union2.json
    python -B phases71.py DATA LIST AUDIT TRACE SCOPE SHARE VAL_LABELS phases2.json
    python -B rank71.py INSPECTION/main.json INSPECTION/held.json STABILITY/groups69.json rank2.json --data DATA --scope SCOPE --list LIST --band UPDATES/rescale_band.npz

The union analysis compares complete component footprints on identical peak sets, with separate scores against individual assignments. The selection check measures disagreements and inventory errors. The ranking check orders candidates by detector score both within and across refits, with additional visual-logit scales. The notes in each output specify the counting units.

## Offline reader

Open record-paths.html locally to inspect the 143 primary Known pair candidates. It displays model-derived component maps, path classes and evaluation summaries. To rebuild it, copy view71.py into STABILITY beside path71.py, fits69.py and tie69.py. Run the following command there. PATHS denotes the directory containing this extracted package. The viewer needs no original labels or network access.

    python -B view71.py DATA LIST PAIRS INSPECTION/main.json PATHS/owned_main.json reader2.html

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modifications include model-derived path classifications, component overlaps, inspection records and spatial summaries. The package excludes source imagery, reference rasters and model weights.

## SHA-256 of the extracted files

    8e55b27d54869cac52302ea68d45faff2823f287c018118a4e3a4f37a80b4ea8  owned_held.json
    f8fad0cb9df93074991633baf5fc19392fa814618f415b1fb1a52424ae2b0813  owned_main.json
    f524b34d414d82764d4f6e5a50da80587dc81db085e7eda013b03e4d7312c9fd  path-plan71.md
    0b76868398bb3ff42f695eb4d0e60dc30d700ac7929f300f9aac06212819a213  path71.py
    6e1d69b49abc775df637ecade24a10786eb63b2cfefaf1a1294a8e3327a89022  phases71.json
    6561c997ca18e3a88fea56f853123cb3944533f9e8d46e3b4f954f764848cf56  phases71.py
    2f00fd19cf66bdd4e3c4020dacf9d839e46f63655d0277bb5444be9b49c141c1  rank71.json
    5bcc09bafd06a7b0519abc325f09365faf91c12c418e056102aedc1f2892a844  rank71.py
    1bbdfbb55968380e011059a0e6b08501a7b275bf0605dd62f8bdabb45a2cc6f9  record-paths.html
    f72d2116616d00d75423963808254bb5f87b6c6b6225e8a93a7d27d80977a725  union71.json
    f812b872ec4318f659b91b6a09ae97b4230f9f1442cc3e7bd3fe67987811442e  union71.py
    a2549163fae5e5ea81f2ae4768a84c99516874fb194afc735aa8ddbdc884382e  view71.py
