# Historical and current coordinate controls

Download [date-controls.zip](date-controls.zip) and verify its SHA-256 before extraction.

    1964a5a27b1b05668494c812ef644967ce37b725f7c9d3ea01cb63d45a4b8a5a

## Run the checks

Use Python 3.10 or newer with NumPy and assertions enabled. Save the [fixed repository ZIP](https://github.com/answer112/coal-map-survey/archive/c7169818ad9b96b2c705571c5d4f7b1bd801782b.zip) as repo.zip and keep it compressed. In the directory containing repo.zip and the extracted date-controls folder, run

    python -B date-controls/swap.py repo.zip OUT

Use a fresh output directory in place of OUT. The script verifies the SHA-256 digests of releases 2, 3, 4, 5, 6, 8, 9 and 13. It joins numbered parts in memory and reads numerical arrays directly from the archives. It runs on one CPU thread, with no network connection, imagery, model weights, inference or timing study required.

The command rebuilds six CSV files and compares them with the copies in date-controls/tables. Headers, row order, identifiers, counts and flags must agree exactly. The five probability and overlap columns in cases.csv allow relative tolerance 1e-12 and absolute tolerance 1e-14. The script also checks the recorded Joint alerts and shared call masks across nine passes of each European schedule. A failed check stops the command.

## Inputs and comparison

The original [EuroMineNet](https://doi.org/10.14278/rodare.4656) grid includes 589 local 2019 reference records in 412 occupied windows across 17 sites. The source is licensed under CC BY 4.0 and contains modified Copernicus Sentinel data (2019 and 2024). Release 9 supplies reference boxes, historical bounds, detector outputs, site separation and retained pixel counts. Release 13 supplies the six-suffix detector outputs and both schedules' archived calls and alerts.

The first letter denotes the 2019 geometry and the second the 2024 geometry. J uses the revised coordinates. F fixes the original coordinates for that date. All variants use the same revised scores within a schedule and date. JJ and FJ share every 2024 decision, so they have identical requests before historical verification. Each comparison uses JJ from its own schedule as the baseline.

**Why the six-suffix rows contain only JJ and FJ.** In release 13, live/six/before.npz holds original 2019 and revised 2024 outputs. The companion after.npz holds revised 2019 outputs. Neither file contains original 2024 coordinates decoded under the six-suffix schedule. JF and FF would therefore require a different schedule's coordinates. Release 9 supplies both coordinate banks for each date under the twelve-suffix schedule, allowing all four combinations there.

For each fit, form an alert if a hit on the 2019 reference is followed by a miss on the same rectangle in 2024. Greedy suppression uses fixed visual order and IoU strictly above 0.50 before clipping. A surviving prediction qualifies at a score of at least 0.05 and reference IoU at least 0.50. Forward verification for historical J uses exact overlap bounds with the stored visual score range of plus or minus two logits. Historical F uses the original suppression result and exact original overlaps with the same score range. Both use margins of 0.000001. Current detections and bounds determine calls before the script checks revised historical answers.

## Reading the four European tables

- **summary.csv** reports the three independent fit outputs together (full) and the unions, majority and unanimous votes (any, majority, unanimous). Voting follows alert formation within each fit. Active windows have at least one output requiring historical information after the current results. Calls count distinct active windows with unresolved outputs. Errors are false positives plus false negatives against each reference criterion. Far denotes 11 sites at least 50 km from the earlier survey windows.
- **paired.csv** compares each alternative with JJ over its own active windows and over the common active windows. Shared_calls is the intersection of the actual call sets. A change of the second letter can alter the initial active set.
- **changes.csv** gives every disagreement with JJ, listing fit IDs for the full comparison and the contributing fits for each list. Record numbers start at one. Site-local row, column and component indices start at zero. JJ_query and method_query indicate whether the historical window containing the record required a call under each policy. A value of one marks a call shared across the window. A zero includes windows that had no request after processing the current image.
- **cases.csv** traces suppression for records 56 and 280. Earlier and later are zero-based positions in visual priority order. A blocker value of -1 indicates survival. The two scores are the revised scores in that schedule. The reference criteria describe local map correspondence and pixel retention.

For the European hybrid that returns JJ on all FJ call windows, count only rows of changes.csv with method=FJ and method_query=0 within each schedule and rule. All other FJ disagreements are resolved by the call.

## Fixed-geometry queries on single-date images

Release 5 provides the original coordinates, visual logits, references and archived revision for 229 screened images. Release 8 supplies two alternative revised outputs from the twelve- and six-suffix schedules. Both keep the same release 5 cache for planning. Each alternative uses its own revised scores and coordinates when computing J and its own revised scores on the fixed boxes when computing F. Releases 2, 3, 4 and 6 supply the corresponding inputs for 405 images in Hubei and Heilongjiang. The two collections are reported separately.

For each reference and fit, keep original boxes surviving greedy suppression with reference IoU at least 0.50. Apply the confidence filter after suppression. The lower decision requires a retained box whose visual logit minus two yields a probability above the cutoff plus 0.000001. The upper decision requires one whose visual logit plus two yields a probability at least the cutoff minus 0.000001. At cutoff zero there is no score filter. Query an image if any reference in any of its three fits has unequal lower and upper decisions. Only after fixing these image sets does the script compare with revised answers. It checks the F bounds and reproduces the archived hit counts and score-only contrasts in release 8.

- **single.csv** compares fixed geometry (F) and the hybrid (returned) with full revision (J). The hybrid returns J for every record and fit on a queried image and the known F decision elsewhere. F_changed, F_missed and F_extra describe F alone. Changed, missed and extra describe the hybrid relative to J. These are differences in detector decisions, without an independent assessment of correctness. Images count once across fits.
- **single_changes.csv** lists all F disagreements with J. Rows with query=0 are residual disagreements of the hybrid. Image, record and in_image are one-based. The screened set follows the release 5 array order. The two provinces use a single sequence sorted by province code and then image index from release 2. Within images both sets follow the stored reference order. Each reference has one record number shared by all three fits.

The fixed-geometry bounds guarantee the F decisions on skipped images. Agreement with J is empirical. A disagreement in Hubei at the 0.05 cutoff illustrates the distinction.
