# Coal waste detections | Competing peaks, control requests and ranked screening

[Download coal-competitors.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-competitors.zip) (463,382 bytes)

SHA-256

    d6fb7147e0b270e611b5c1e5a3c059f7d53755970d9bd8de2b7cdd6539c0223a

## Read and check stored records

Extract this ZIP. In a Python 3.10 or later environment run the following command in the extracted folder. This check uses only the standard library. It does not require any additional data, network connection or GPU.

    python -I -B count76.py

The script counts records from the included JSON files, checks passing sets at stated budgets and identifies comparisons present only in one method. It also recomputes the overlap of supported locations for two different pairs of requests. This is an arithmetic check. To rebuild the underlying files from saved scores, use the commands below. See the [previous archive index](https://github.com/answer112/coal-map-survey/blob/3314ab318e7ee8e7f6d015e333207accbe5c2d5b/coal-guide.md) and the [window cross-check](https://github.com/answer112/coal-map-survey/blob/ed3435ef9b580ba4b1732fc88d4b055e8ed7054d/coal-cross.md) for related analyses. These additional checks were designed after the earlier comparisons.

## Equal inspection budgets for twelve prompt pairs

Use standard Python with NumPy, SciPy and Pillow. Keep assertions enabled. Follow the [screening guide](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) for DATA (merged records and geometry), LIST, PAIRS, AUDIT, STABILITY and VAL_LABELS (the original CWDset labels/val folder). SCREEN is the extracted coal-screening archive. DIRECT is the extracted coal-direct archive.

Copy fits69.py and tie69.py from STABILITY, screen72.py from SCREEN and abstain74.py from DIRECT into the folder containing compare76.py. Use absolute paths for uppercase names and choose a new output filename.

    python -B compare76.py DATA LIST PAIRS AUDIT VAL_LABELS SCREEN DIRECT/abstain74.json replay.json --jobs 5

Compare replay.json with compare76.json as parsed JSON. The run uses saved score fields and masks with no refitting or RGB imagery. It reconstructs Full, Window copy, Region and Known pair, checks C/D against DIRECT, and checks the other Region and Known pair queues against the two SCREEN records files. C/D is excluded from the twelve test pairs.

Both screens require at least 64 connected pixels. Scores rank the path-filtered queue separately within each pair. The shortest budget uses the smallest of the four queue lengths for that pair. The common budget uses the minimum over all 48 queues. See notes for the eligibility codes, peak identifiers, set differences and location counts.

## Competing peaks at fixed C/D outputs

Use the same inputs as size74.py in the [direct comparison archive](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md). DIRECT is the extracted archive containing size74.json. Use absolute paths and a new output filename. Python requires NumPy, SciPy and Pillow, with assertions enabled.

    python -B rival76.py DATA LIST PAIRS STABILITY SCREEN DIRECT VAL_LABELS TRAIN_LABELS out.json --jobs 3

The script imports fits69.py and tie69.py from STABILITY and screen72.py from SCREEN. It rebuilds the held gates from stored scores. If the same held predictions were already processed by fits69.py, an optional `--held-gates PATH/external.npz` reuses those gates. No retraining or RGB inputs are needed. Compare the parsed output against rival76.json.

For each pool the script checks all original per-peak size and location results against size74.json and the category counts against Table S82. The records contain three sensitivity settings and all other peaks connected to each focal peak under each original request. The primary setting counts every competitor. The other settings change only the competing-peak test, keeping both the focal peak and the displayed masks unchanged. In each summary, cross partitions the window mergers of initially matched peaks by request and by whether any window partner was also matched. The single category combines C only and D only.

## Substituting unrelated requests while keeping the response fit fixed

Copy the same four companion scripts as for compare76.py into the extracted folder. Use the same input locations and a fresh output path.

    python -B slots76.py DATA LIST PAIRS VAL_LABELS DIRECT slots-new.json --jobs 3

Here the unrelated terms are slots 6 and 7, glass violin and red curtain. The arrays token_wrongCode from the geometry archive and other from band59.npz supply their scores with the primary fitted head. The detector, reference slot, two planning fields and both planning masks are identical for both pairs. Selection is repeated for each pair. The output includes per-peak patch sizes and location, supported overlap on the same peak regardless of direction, and analyses by reference size and boundary contact. Compare the parsed object to slots76.json.

For the original 16-slot feature cache on 911 validation tiles the time log in seconds was 8.1 at tile 1, 77.7 at tile 100, 206.0 at tile 300, 292.6 at tile 600, 494.6 at tile 900 and 502.3 at tile 911. This includes feature transfers and file writing after loading the model. It is not a timing for a single new request.

## Data and checksums

Numerical summaries are derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include per-record comparisons of candidate areas, intersections and locations. No original imagery, annotation raster, full checkpoint, author details or manuscript files are included.

    bfdfb0b1eff505d53ba90ac5281392b7f7af6b3f71e7c730da1012ad3001e30e  compare76.json
    47b2f052e4139fe81b59c3fa2e07d481c78317e57c24ea8d4f0f20e37406c37a  compare76.py
    24bbbca4862ced547b79ed3a4d3a3b93120c2a7875814b99b3b20c341200d74b  count76.py
    508d710e57202565d610aad75cbb08a9db99a75707e1001a90a2712feb16abd6  rival76.json
    ee46661ef2a1833fe4cca45fab1ec27826053c6fdda8215647616599e15f7d32  rival76.py
    ac2d9438d0b5b92c5336a69eee776ad7e253cff6e07159a347fd294b5063fb51  slots76.json
    be3a188360a71ede823c456067b6b838d0e4ce5a0219da68cb4e4f85361d6c89  slots76.py
