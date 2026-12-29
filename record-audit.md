# Audit of record-level alerts and historical query decisions

Download [record-audit.zip](record-audit.zip). Verify the SHA-256 digest before extracting the archive.

    a6e34e22e4df2bd00f0ee2abd70cc75ca11a1656495d9e23500ec3464db45823

## Replay from a local snapshot

Use Python 3 and NumPy with assertions enabled. Save the repository ZIP for the fixed revision identified in the paper as repo.zip. Keep it compressed. From the directory containing the extracted record-audit folder and repo.zip, run

    python -B record-audit/check_from_snapshot.py repo.zip

This offline command reads the local snapshot, checks the SHA-256 digests of the six required parent archives, extracts them to a temporary directory and verifies the five deterministic tables. It needs no source imagery, trained weights or GPU and makes no network requests.

## Already extracted releases

If releases 2, 3, 5, 9, 11 and 12 from the fixed snapshot have already been extracted, run

    python -B record-audit/replay.py detection-checks-v2 inspection-checks archive-checks survey-pairs direction-checks alert-queries

## Results

- **events** reconstructs the 589 local 2019 records at 17 [EuroMineNet](https://doi.org/10.14278/rodare.4656) sites. The tables records.csv, cross.csv, alerts.csv and paired.csv give per-fit detection bits, box and pixel correspondence, alert changes, voting results, historical recall ceilings and matched detector comparisons.
- **steps/steps.csv** reports five nested planning checks for the same historical requests under the revised scope at a score cutoff of 0.05.
- **steps/timing.csv** preserves a single CPU observation. Its durations are excluded from reproduction comparisons.

Headers, row order, text and integer counts must match exactly. Floating-point fractions are checked with relative tolerance 1e-9 and absolute tolerance 1e-10. See the README in each directory for definitions and denominators.
