# Inventory checks by record density and output rule

Download [inventory-checks.zip](inventory-checks.zip) and verify its SHA-256 before extraction.

    3c4b3afda96bdc8211f5c41ba642af00dfb67ae3f60e7e81f37fdc0030e588d2

## Offline use

Use Python 3.10 or newer and NumPy with assertions enabled. Save the [fixed repository snapshot](https://github.com/answer112/coal-map-survey/archive/00d4b3b4b7c6af74fdd89fc9b9c15f83e81f132b.zip) as repo.zip and keep it compressed. From the directory containing repo.zip and the extracted inventory-checks folder, run

    python -B inventory-checks/verify.py repo.zip

To keep the five rebuilt CSV files, append `--out results` with a new directory name. Otherwise the script compares temporary files against tables/ and removes only its temporary directory. It checks the SHA-256 digests of eleven parent archives, reads their numerical files directly, uses one numerical thread and runs no code from the snapshot. It needs no network connection, imagery, weights or GPU.

## Inputs and corrections

- Releases 2 through 6 supply visual proposals, reference rectangles, side and score logits, proposal order and decoded coordinates for Hubei and Heilongjiang. Release 5 also supplies the separate screened test archive. Release 8 supplies its stored query mask. **Provincial batch correction.** In the release 10 budget tables, the label `archive12` on provincial rows denotes the earlier archived comparison. The original bank used 14 suffixes and the revised bank used 18, with six responses selected from each. The screened archive used both groups of six together. Provincial differences can include effects of the batch schedule.
- For the 17-site [EuroMineNet](https://doi.org/10.14278/rodare.4656) evaluation, release 9 supplies the paired prediction arrays, reference boxes, pixel counts and site and image quality flags. Release 13 supplies alert and call arrays for the twelve- and six-suffix schedules. Release 14 supplies current match indicators and local record keys. Release 18 supplies published totals. Release 19 supplies historical proposal coordinates and prior logits for requested fits. These are stored per-image outputs. The labels contain modified Copernicus Sentinel data (2019 and 2024).
- **Record numbering correction.** Record in the release 19 trace is one-based in site, row, column and local component order. Subtract one for the corresponding array index. Records 11, 42, 220, 280 and 409 correspond to indices 10, 41, 219, 279 and 408. The last is the Romania 6 example. Site-local window indices, pixel row and column offsets, component j and candidate indices start at zero.

## What is checked

The score floor is 0.05. Suppression in visual order precedes filtering and clipping. A match requires IoU of at least 0.50. The script checks headers, row order, identifiers and counts exactly. The five fractional columns in grouping.csv allow relative and absolute tolerances of 1e-12.

- **density.csv** and **sites.csv** report calls under physical, global (oscillation) and adjacent bounds. Each Chinese reference requests three fits. For Europe only current misses request historical answers. The status rows identify 41 inactive windows with no request. Count either all historical records or records with at least one request for the two European partitions. The revised_positive column counts images with a full-run positive. Retained counts requests positive both before and after revision. Skipped_positive and reused_hits give the respective subsets in skipped images. The last two site subsets apply the 50 km screen and its intersection with strict quality criteria.
- **grouping.csv** keeps each verified request fixed. A record is known if every fit it requests has a determined answer. For a window with c known records among n requested records, c/n is the skip probability for a uniformly selected single record. One_expected_skip sums those fractions. All_skip counts windows with c = n. Extra_calls equals the difference, computed using rational arithmetic. These are counts and expectations under a specified grouping, without measured durations.
- **calls.csv** checks Frozen, which retains each date's original coordinates and updates scores. Current_windows counts windows still needing information for the specified output after the current year. Open counts undecided outputs. Calls counts their distinct windows. Endpoint_witnesses counts windows whose outputs differ at the score bounds of minus and plus two logits. These endpoints refer to the specified relaxation.
- **frozen.csv** compares Joint with twelve suffixes (J12), Frozen with twelve (F12) and Joint with six (J6). Calls in the previous table apply to F12. Separate fit rows, all three fit bits (full) and three voting rules are reported. Voting follows alert formation within each fit. Changed_vs_J12 counts paired disagreements. The reference criteria concern local box correspondence and pixel retention.
