# Coal waste detections | Screening individual records and retaining full inventories

## Quick check

Extract this archive and leave the other two ZIP files below compressed. Use standard Python 3 with assertions enabled. No image, label, model weight or external package is needed to read the precomputed inputs and check their arithmetic.

- [coal-screening.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.zip)
- [coal-limits.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/19e5211249f16b32a0d463a8a14fd52534d408cd/coal-limits.zip)

    python -B quick74.py coal-screening.zip coal-limits.zip output.json

Run from this extracted directory or pass absolute paths to the ZIPs. The script checks both input hashes. It recounts queues and rank budgets from peak records, compares the upper bounds with the observed sets, and omits each geographic group in turn. Compare output.json to quick74.json as parsed JSON. This is an arithmetic check on saved data. The following commands reconstruct the underlying comparisons.

[Download coal-direct.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-direct.zip) (284,383 bytes)

SHA-256 of ZIP

    4f0d1c8df05e41db0ef24125fb374b0486b947a7a121656bef4aae61eb16beac

## Files and inputs

Follow the [screening guide](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) for the merged input DATA, and for LIST, PAIRS and STABILITY. SCREEN is the extracted screening archive. VAL_LABELS and TRAIN_LABELS refer to the original CWDset validation and training annotation TIFF folders respectively. Use absolute paths. Copy fits69.py and tie69.py from STABILITY and screen72.py from SCREEN next to abstain74.py. For these commands use NumPy, SciPy and Pillow in addition to Python. Use new output filenames. No neural retraining or RGB data are needed.

    python -B abstain74.py DATA PAIRS VAL_LABELS SCREEN/screen_main.json main.json --list LIST --jobs 4
    python -B abstain74.py DATA PAIRS TRAIN_LABELS SCREEN/screen_held.json held.json --held STABILITY --jobs 4
    python -B size74.py DATA LIST PAIRS STABILITY SCREEN VAL_LABELS TRAIN_LABELS size.json --jobs 4

Compare the decoded files to abstain74.json, held74.json and size74.json respectively. An existing compatible held gate cache from fits69.py can be supplied using --gates in abstain74.py or --held-gates in size74.py. Without those flags the held gates are reconstructed.

## Definitions

Full and Window skip a peak when either request loses or merges it or the comparison changes membership at any location with unchanged foreground status. The status arrays record the first applicable reason. The full-inventory checks precede skipping. They also require geometry, local edit consistency and no unanchored component. Direct and supported pixels include separate peaks before any exclusion for indirect changes. The ordering uses the original detector score. A score tie uses the numeric tile and peak identifier.

For each budget, common, method_only and pair_only identify successful peaks relative to Known pair. The reason for an exclusion is the first one encountered. Other conditions may fail on the same record. Size strata and three-step boundary counts are computed after selection. Data are derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include per-peak flags, reference overlaps and inspection counts. No original imagery, label rasters, weights, manuscript or personal details are included.

## SHA-256 of the seven extracted files

    54058516a0950ce0a1be7a060cd4478625348a67b52e7e7719e9afaebe2ce4eb  abstain74.json
    3d49fb4dd4dd34a6f0074257cd3ecfea066862cf54fe0f7a98644f7f720cc224  abstain74.py
    1f7c80ae96d5dce7b288d7766d0c0ba5a4072f0170b775af70e2001b1f4fd624  held74.json
    ca81c5b461fbb26c151cfdb63b07eff35f5572e86b3e35f733237366d518f786  quick74.json
    a2b8b7223429f086f058889af073c995e61c3343684a71035bf98b777f4123f6  quick74.py
    e77435c20b6b6cd2a5dbb4d12bdd06c041d7900672a0e4e9083bd85983b1676f  size74.json
    08afebe9cef3f6cd0159d8bd6a193a270a45b922f68ec177745ec5633ae5d5de  size74.py
