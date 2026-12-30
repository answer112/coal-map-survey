# Checking query limits, coverage and inspection budgets

Download [verification-kit.zip](verification-kit.zip) and check SHA-256 before extracting it into a new folder.

    0d65089806d4e3848cdc99401f6440afea3832c5d7c5078181e43219590b99ed

Run with Python 3.11 or later and NumPy, assertions enabled. For the first command, also extract [archive-checks.zip](archive-checks.md) alongside V31. The remaining commands use this download alone. Run from the folder containing V30 and V31.

    python -B V31/witnesses.py archive-checks/external/external.npz V31/witnesses.csv
    python -B V31/inspection.py

    python -B V30/verify.py

## Paired survival masks and regional checks

The first command reconstructs the 969 forward decisions or pairs of feasible assignments using numerical inputs from V5. It checks the CSV row by row. See V31/README.md for the bit encoding and replay procedure. The claim of minimality is conditional on independent comparisons. The assignments need not correspond to realizable text edits.

The second command reads one row per region and setting. A6 and A12 refer to the six- and twelve-suffix scope updates at 17 sites, N12 to the near synonyms and B12 to the 14 additional sites. The script reports mapped loss in flagged and unflagged groups, the number of losses with any historical hit and the range after deleting one site at a time. Inspection draws are uniform without replacement and matched by overall, site or site-by-fragment budgets. Each distribution row gives the number of strata, the number with nonconstant yield, the mean, discrete 2.5% and 97.5% quantiles and the chance of finding at least the observed number. These are random inspection probabilities conditional on the listed regions.

## Unequal suffix lengths

The third command writes three CSV files under V30. It checks stored image and fit indices, the skip mask, boxes and logits for repeated queries, and 969 screened decisions from two runs with six unequal suffixes. It checks the three CSV files against checksums of the original tabulations after normalizing newlines to LF. No image encoder runs here. The full run was made after the selective one. The numerical replay does not test tokenization or measure execution time.

## How to read the tables

- **strong.csv** uses unchanged Faster R-CNN detections after suppression. The two provinces appear in Hubei and Heilongjiang order. The inputs in transfer are the relevant columns of [the detection archive](mine-detection-v1.md). Compare mine and wrong at 0.05 without re-fitting. The maximum score among boxes with IoU at least 0.50 determines the decision. The visual prior and a logit allowance of two give the interval used to skip images. The code prints the number of images and totals for labels, boxes, skips, positive skips, settled decisions, original and new hits, lost and added hits, and changed images.
- **coverage.csv** uses the 32 historical boxes for each original query set before suppression. Complete coverage means every active fragment and fit has a qualifying original box after clipping. The final columns give the number of complete windows, skipped windows among those, windows with an alert and skipped windows with an alert. The log also gives partial and absent coverage and the within-site random inspection expectation.
- **ablation.csv** counts historical calls for all fragment alerts (frag), a fixed regional plan (fixed) and a regional plan with first-witness stopping and earlier alerts for priority (priority). C uses current misses, G uses global bounds, and I, P and A use adjacent bounds. I uses inclusion and one pass. P uses exact extrema and one pass. G and A propagate with exact extrema. Every regional answer and every resolved historical decision is compared with the saved complete run.

The original 17 sites and the additional 14 sites are separate groups. For the first group there are two edits. The historical input arrays omit windows with no 2019 labels. Offsets in the array of retained windows differ from window identifiers in cases.csv. Use site, row, column and local component index to join, with fits 11, 29, 47 within each record. The site arrays contain original refined boxes, score priors, stored side limits, reference coordinates and window geometry. The computation starts at these limits, before overlap tests and suppression. To check earlier processing stages see [the paired survey](survey-pairs.md), [regional edits](regional-edits.md) and [additional sites](spatial-audit.md). Image pixels, model weights and names of individual authors are absent.
