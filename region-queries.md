# Regional queries in a repeat survey

Download [region-queries.zip](region-queries.zip). The SHA-256 digest of the ZIP is

    946a78a80d020b51db189c7f69c9b145bc29a7d72dde6e8268cca34f58c994cb

This package checks the two European execution schedules, the effect of changing scores and boxes, review workloads, sensitivity to individual Chinese images, and the cost of recovering regional alerts. It uses stored numerical outputs. It checks saved traces from 15 timed passes. It does not train a model or run image inference.

## Run offline

Use Python 3.10 or newer with NumPy and assertions enabled. Keep the [fixed public snapshot](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) compressed as repo.zip. Extract region-queries.zip in the same directory. Choose a new output directory.

    python -B V25/replay.py repo.zip OUT
    python -B V25/timing/check.py OUT

The program uses one CPU thread per numerical library and runs the checks in sequence. It checks the SHA-256 digests of the required component archives before using their data. It executes only the scripts in this package. The snapshot supplies releases 2 through 6, 9 through 15 and 19. No other downloads are needed.

The reference directory contains compact tables. The manifest checks all generated CSV files, including the detailed outputs omitted from the package. Checks preserve record order, integer counts, strings and binary masks. For portability the two tables with floating fields use nine decimal places for those fields in the digest only. The generated files retain full precision. See each analysis directory for input definitions and file descriptions.

## What to inspect

1. regions joins 589 historical fragments to 73 connected regions and pools fragment alerts within each fit before counting votes. The 12-suffix union falls from 36 to 34 regions. The six-suffix union falls from 36 to 33. The mapping, per-fit bounds, supporting records and query masks are regenerated.
2. revision exchanges coordinates and scores independently for 1,767 fragment-fit decisions in each schedule. It checks the four combinations against the fixed current gate. Of 35 distinct switches, 28 occur in both schedules. The six-suffix archive lacks original-wording detections for the current date.
3. workload separates historical window requests from the number of distinct fragment alerts under four selection rules and two description sets. The number of alerts is a review count if each record is checked once.
4. influence omits each Chinese image in turn without refitting. It recomputes the proportions of certain records and fully skipped images for each envelope.
5. controls compares current hits alone, physical limits, a global log ratio bound and adjacent log ratio limits. The four historical envelopes are paired with the same three adaptive policies. The replay checks every decision trace against a separate implementation.
6. adaptive recovers only the union of regional alerts. With adjacent bounds, the static plans use 95 and 123 historical windows. The policy prioritizing earlier alerts uses 38 and 39, with no discrepancies against full regional answers.
7. certificate independently verifies the adjacent plans, all policy traces and the minimum certificates of 37 and 38 windows for the observed outcomes. It also checks all 19,683 three-region, three-window incidence and response arrays.

8. timing checks every query selection, returned bit, regional vote and elapsed-time sum against the measured passes. See timing/README.md for the policy interface and measurement boundaries.

The regional analysis is retrospective. A current detection excludes an alert in the same fit and fragment. A window call supplies all its revised historical answers. Lower bounds assume that the remaining open bits may vary independently. Hindsight uses the observed answers and cannot determine a query order in advance. Loss of mapped pixels does not establish closure.

European regional records derive from [EuroMineNet](https://doi.org/10.14278/rodare.4656), Yu and colleagues, CC BY 4.0, with modified Copernicus Sentinel data for 2019 and 2024. See the fixed snapshot for the data sources and coordinate conventions of each collection.
