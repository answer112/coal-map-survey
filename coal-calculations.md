# Coal waste detection | Fixed records, crop calculations and scoring controls

These additional analyses distinguish changes to existing records from new components. They supplement the original [geometry replay](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) and [model and per-image evaluation records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md). They use the original predictions throughout. No refit, original imagery or new annotation is needed.

## Local use

Use Python 3.11 or later with NumPy and SciPy. Extract the records ZIP into an empty directory. Copy geometry56.npz and replay.py from the geometry ZIP into that directory. Extract the calculations ZIP into a separate directory. From that separate directory replace DATA by the directory containing the combined numerical inputs. Keep the source layout intact.

    python windows.py DATA
    python follow.py DATA
    python rank.py DATA
    python incumbent.py DATA
    python edits.py DATA
    python costs.py --root DATA --output verified_ids.json
    python costs.py --root DATA --output local_timing.json --benchmark

The last two commands require unused output filenames. The verification run checks the rollback decision against every recorded box, then recreates costs_id.json. Timing on a new computer will differ. Observed timings in costs.json include the preparation of each policy. The first four checks reproduce the window areas, counts of initially matched records, area strata, one-at-a-time ablations on positions and confidence scores, and sensitivity to the recall grid. The final column of the fixed-list arrays in incumbent.py is AP75. Columns in order are true positives at IoU 0.5, precision, recall, F1, AP50, AP50 integrated at each reference step, and AP75. The entries in areas are overall followed by areas 1–255, 256–1023 and at least 1024 pixels. The edits check counts failures among the three actual coal requests, including missing peaks, mergers and pairwise box overlap below 0.5. Peak-to-original-reference overlap in this check is evaluated without reassignment.

The inputs derive from Dou et al., [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The new measurements were computed after the primary analysis. No imagery or model parameters are in this archive.

[Download coal-calculations.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-calculations.zip) (36,310 bytes)

SHA-256 of ZIP

    46fd925bfe623937237b5cde617312ea1b4db8bca47b9df8d75f5780a062d425

Extract locally. The archive includes SHA256SUMS.txt.
