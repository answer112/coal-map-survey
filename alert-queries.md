# Verifying archived alerts in repeat surveys

Download [alert-queries.zip](alert-queries.zip). The SHA-256 digest is

    eceb81d56037d80d7b83553675694b34075a23e2de5d666af720017372a6e709

Extract this archive and releases 2, 3, 5, 6, 8, 9 and 11. Run from their common parent directory with Python 3, NumPy and pycocotools, keeping assertions enabled. The original environment used NumPy 2.5.5 and pycocotools 2.0.11.

    python -B alert-queries/replay.py detection-checks-v2 inspection-checks archive-checks coverage-checks filter-checks survey-pairs direction-checks

The offline CPU replay regenerates 11 tables in a temporary directory. It checks the headers, row order and values, using exact counts and relative and absolute floating-point tolerances of 1e-9 and 1e-10.

- **triage** verifies old records, complete directional alerts and withdrawals of existing alerts across 17 [EuroMineNet](https://doi.org/10.14278/rodare.4656) sites.
- **sets** compares ways to certify which reference records are covered before executing a revised query.
- **performance** evaluates detection quality and reference coverage on the screened images and annual surveys.
- **clock** checks saved decisions, calls, transfer sizes and elapsed-time summaries for the 229 screened images. It does not repeat the GPU measurements.

No network, source imagery, trained parameters or GPU are needed for replay. The archive includes numerical predictions, token sequences, derived indicators and timing logs. The original measurement code is provided separately from the CPU entry point.
