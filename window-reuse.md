# Historical window reuse and reference pixel retention

Download [window-reuse.zip](window-reuse.zip). Verify its SHA-256 digest before extraction.

    fea8b6507fdfc38e957336d074bcabb56f5208b26224058c450cde6f2ec533b5

## Offline verification

Use Python 3 with NumPy and assertions enabled. Save the ZIP of the repository at the fixed revision cited in the paper as repo.zip. Keep it compressed. From the directory containing the extracted window-reuse folder and repo.zip, run

    python -B window-reuse/check_from_snapshot.py repo.zip

This command verifies the eight required parent archives by SHA-256, extracts them into a temporary directory and rebuilds five tables. It needs no source imagery, trained weights, network access or GPU.

If the eight releases are already extracted, run

    python -B window-reuse/replay.py detection-checks-v2 inspection-checks archive-checks survey-pairs direction-checks alert-queries record-audit site-components

## Results

The analysis uses 589 historical components from the original [EuroMineNet](https://doi.org/10.14278/rodare.4656) grid at 17 sites. The protocol uses 12 suffixes, a score floor of 0.05 and a match threshold of 0.50 IoU.

- **practice** compares reviewing old alerts, keeping every response from the same window calls and recovering the complete revised list. It separates missed alerts from unresolved answers and checks the number left unresolved at two fixed call budgets.
- **retention** compares local box correspondence with the fraction of historical labelled pixels retained at the same locations. It reports historical hits and list changes by detector and aggregation rule.

The replay checks every CSV header, row order, text field and integer exactly. It cross-checks the complete alert counts, changes and remaining unknowns across tables. The README in each directory defines the units and denominators.
