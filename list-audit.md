# Reproduce the historical list audit

Download [list-audit.zip](list-audit.zip) and verify this SHA-256 digest.

    62ef6b223809462880db35f4b499bf1fb9d3f360b0032096ecfd33b3bbad2652

The reference directory contains the four output tables, event and window counts, schedule comparisons and score transfers. Extract this new archive. Keep the [earlier numerical repository](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) compressed as `repo.zip`. Use Python 3.11 and NumPy with assertions enabled. From the parent directory run

    python -B list-audit/replay.py repo.zip OUT

Use a new output path. The script checks archive digests, runs the previous numerical verifiers locally and writes four tables. It does not require images, weights, a GPU or an internet connection.

* **table2A** lists side bounds with exact overlap tests. Oscillation denotes the global log ratio range.
* **table2B** gives the stages of verification. The previous ordered-cuts verifier checks the two sets of stage counts against the numerical inputs. The last screened row reads and cross-checks the archived feasibility counts from alert-queries. It does not run an exhaustive search again.
* **table2C** crosses old and new scores and boxes with the same 2024 detections, including the 32 changes at 0.05. See `historical/events.csv` and `historical/extra_cases.csv`. The column definitions follow below.
* **table2D** separates errors within one schedule from differences between schedules. See `schedule/definitions.csv`, `schedule/cases.csv` and `schedule/passes.csv`. The screened twelve-suffix row reconstructs a mask on stored full predictions. The screened six-suffix row starts from the same original twelve-suffix baseline. Only the European data include schedule-specific mixed lists.

For the additional score transfers use a separate output directory. The previous evaluator requires pycocotools. Installation of both NumPy and pycocotools is recommended for this option.

    python -B list-audit/replay.py repo.zip EXTENDED --scores

Read `scores/transfer.csv` with source `equal_province`. The visual residuals use components 49–192 (sep_visual) or 1–144 (leading). The alternatives are paired mining descriptions (sep), unrelated descriptions (sep_other), fixed random directions (fixed) and individual descriptions (unpaired). The controls use common visual boxes. Levels transfers sorted score values. Order transfers within-image ranks. The bootstrap resamples images within each province and uses shared draws across all methods and fits. All analyses are retrospective. Running the frozen detector on the provider imagery is a separate task.

## European historical alert changes with the current decision held fixed

### Reproduce only the event tables

Use Python 3.10 or later and NumPy with assertions enabled. Keep the [release 21 repository snapshot](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) compressed as `repo.zip`. Run in the directory containing this script and choose a new output folder.

    python -B events.py repo.zip OUT

The script checks the SHA-256 digests of `survey-pairs.zip` and `historical-passes.zip` inside the snapshot. It reads the paired arrays, reference labels, pixel counts and archived outputs in memory. It uses one CPU thread and requires no network connection, image files, model parameters or inference. The geometry and data-loading functions follow `date-controls/swap.py` in the same snapshot. The current gate, historical substitutions, witness checks and summary tables are computed directly from the arrays. Every reconstructed Joint alert and its shared historical query mask must agree with the archived passes. All fixed and Joint decisions must also agree with replay after replacing skipped windows with their certified values.

## Endpoints

The original grid contains 589 fixed 2019 records in 412 occupied windows at 17 sites. Each record has three fitted models with seeds 11, 29 and 47. We use twelve suffixes per call, a score threshold of 0.05 and a reference IoU threshold of 0.50, both inclusive. Greedy suppression follows the original visual order and uses pairwise IoU strictly above 0.50 before clipping. Reference IoU uses clipped boxes. We scale candidate coordinates by float32(800/24) before promoting to double precision. Reference coordinates use five times the native pixel units.

For each record and fit, `d` is the 2024 Joint hit using revised boxes and revised scores. A historical hit produces an alert only when `d=0`. The four columns hold this gate fixed. Rows vary only the 2019 outputs.

| Alert | Historical hit column | 2019 boxes | 2019 scores | Alerts |
|---|---|---|---|---:|
| A | old_old | original | original | 186 |
| F | old_new | original | revised | 171 |
| G | new_old | revised | original | 183 |
| B | new_new | revised | revised | 168 |

The paired arrays use index 0 for the original output and 1 for the revised output along the revision axis of `b_0` and `z_0`. The corresponding 2024 arrays end in `_1`. The visual prior `z0_0` is used only to calculate the score interval. Swapping outputs is a conditional comparison at the same candidate slots. It does not estimate performance after retraining or the cause of a geographic change.

An old alert here means A, the original historical hit gated by the revised current miss. For comparison, `original_both` uses the original 2024 hit `c` as its gate, yielding 193 alerts and differing from A on 21 cases. F keeps the revised 2024 geometry, so a two-date frozen-box total answers a different question.

## Reading the results

The four alert columns in A, F, G, B order yield exactly five patterns.

| A F G B | Cases | Interpretation | Box losses | Pixel losses |
|---|---:|---|---:|---:|
| 0 0 0 0 | 1,574 | no alert | 202 | 91 |
| 1 1 1 1 | 161 | retained | 29 | 19 |
| 0 1 0 1 | 7 | added when scores change under either geometry | 2 | 0 |
| 1 0 1 0 | 22 | withdrawn when scores change under either geometry | 3 | 3 |
| 1 1 0 0 | 3 | withdrawn when boxes change under either score set | 1 | 1 |

All 32 changes occur in the 209 windows queried by both rules. The seven additions cover five records at four sites. Two additions fall inside the 107 verified old-alert review calls. Record 390 gains a fit and record 543 gains its first alert. Records 26, 255 and 361 account for the five additions outside the old-alert windows. All seven additions retain every original mining pixel on the aligned grids.

The three geometry withdrawals occur under both sets of scores. At record 11, fit 11, slot 3 survives but its reference IoU falls from 0.502180 to 0.495202. At record 409, fit 29, slot 0 survives and falls from 0.511163 to 0.495455. At record 42, fit 11, slot 13 retains adequate reference overlap but slot 2 suppresses it as their IoU rises from 0.489816 to 0.519744. The fixed rule proves a hit for 409 at fit 29. Its window is still queried for fit 11.

### What the additional 42 windows return

Forward verification shares each call across records and fits. The fixed schedule calls 209 windows and the Joint schedule calls 251, including all 209. The additional 42 windows contain 64 records and 192 cases. Twenty cases have a current hit. The fixed rule resolves all 172 requests without a call. Joint resolves 115 in advance, comprising one positive and 114 negatives. The 57 remaining requests return six positives and 51 negatives. The seven positives occur on five records in five windows. All seven persist under every substitution. Three have box loss and none have pixel loss.

Only record 311, fit 47, Germany_4, changes its historical hit in these 42 windows. Its score change removes a hit under both geometries, but the 2024 hit masks the change. All 192 alert decisions therefore agree across the four outputs. The 42 calls cover 16, 22 and 17 window requests if the three fits run separately, saving 13 calls through sharing. These are retrospective comparisons. Agreement on observed outcomes alone does not certify that the Joint rule could have omitted these windows in advance.

### Table and field guide

* `events.csv` gives the 32 gated changes. `history_changes.csv` includes all 48 historical changes, including 16 masked by the current hit. `all_cases.csv` gives all 1,767 cases. `extra_cases.csv` and `extra_windows.csv` give the 192 cases and the 42 window summaries for the additional calls.
* `summary.csv` groups windows as common, extra, verified (requested and skipped by both) or no_request. Counts refer to cases unless a field names another unit. `patterns.csv` reports combinations of the four gated alerts. Distinct records, windows and sites can overlap across patterns.
* `record` is one-based in sorted site, grid and component order. `window0` indexes occupied windows from zero across sites. Grid origins `row` and `col`, local component `j`, candidate slots and blockers are zero-based. A blocker of -1 means survival. Blank witness fields indicate an unchanged historical hit or an inapplicable comparison.
* `old_window` and `old_record` use any positive A across all fits in that window or record. `review_call` means at least one old alert in that window remains open under Joint. `request` indicates a current miss. The low and high columns bound the gated bit before the historical call. A mismatch means the bit is open. The fixed and Joint call masks include any open bit in the window. `joint_added_open` counts bits open only under Joint, including those in shared windows.
* Each votes field sums the gated bit over the three fits of the record. The fits fields list the positive seeds. The summary fields ending in `atleast1`, `atleast2` and `atleast3` count records meeting each vote threshold after gating. They do not change the full per-fit query schedule.
* `box_loss` requires all 2024 reference boxes in the same window to have IoU below 0.50 with the 2019 reference, including the empty case. `pixel_loss` requires strictly less than half of the original labelled pixels to remain labelled at zero displacement. These describe map correspondence. Neither is an independent interpretation of mining activity.
