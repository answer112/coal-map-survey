# What can a reader see?

Download [coal-reader-tests.zip](./coal-reader-tests.zip), SHA-256 370812a63d87eb9dd36cb1799fcb573eecb25a07b22eeaa6066f56c877999ca3. Extract in a fresh folder. Numerical replay requires standard Python 3.10 or later.

    python -I -B summary102.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results102.json')"

This retrospective analysis reuses the [link audit](https://github.com/answer112/coal-map-survey/blob/0520fe176580191c9dd26dc47684adc2881059fd/coal-link-breaks.md), [support flags](https://github.com/answer112/coal-map-survey/blob/1d6f7fe5b48619b30552c82099baaf5ce6bd1907/coal-path-flags.md), [patch comparisons](https://github.com/answer112/coal-map-survey/blob/145ff40fe58bb50f31c2ddbd68bbc664418738d0/coal-path-updates.md) and [request controls](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md). Those guides give the earlier input formats. No images, label grids, proprietary software or model weights are included. Read plan102.md for the analysis sequence.

### Summary format

Each workload row gives prefix length, number of distinct observed intersection edges and their occurrences, number of actual peak pairs and their occurrences, and target pairs reached. Prefixes stop at the first record that would exceed the scope. A zero additional edge cost permits another record. Limits are the corresponding entries of the Contact order after 59 or 31 records. Steps contains an initial row and each increase in targets. Only the eight original requests are used here.

Each groups row gives record count, number with a visible patch reaching 64, path, pass, hit, inclusion, total visible differences, supported differences, count reaching the visible threshold but having no supported difference of any size, and median supported fraction assigning zero where no differences occur. Matched_support is the list of supported and visible amounts on assigned extra records.

Each visible input record gives zero-based prompt pair, maximum visible area in Independent, number of artificial cells within that winning patch, largest surviving area there, then the largest area anywhere in the same comparison and anywhere on that record after excluding artificial cells. Summary rows give the number with an eligible patch, with any artifact in the winning patch, entirely artificial, below threshold in the original winning patch after excluding artificial cells, below threshold on that comparison and below threshold on the record.

Words inputs give one-based record ID, zero-based coal pair index, coal patch area, largest raw difference in the planning window, then a triplet for each control (largest supported area on that pair, intersection with the coal patch and largest raw difference). Words summary rows give all cases, raw and supported counts at 64, any overlap, overlap at IoU >= 1/2, median and mean IoU. Order is unadjusted, mean transfer alone, centered norm transfer alone, both. Transitions gives row indices and counts crossing the half threshold upward and downward. Paired and fixed fields use independently selected pairs in the original archived inputs, on common passing records and on cases retaining the same library pair. Each gives sample size, counts above or at the half threshold before and after both adjustments, and upward and downward crossings.

## Rebuilding from the original labels and saved prediction grids

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Extract the [matched terms archive](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md) into CONTROLS. Run from the directory containing protected102.py. Use fresh output names and keep assertions on.

    python -B protected102.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --controls CONTROLS --mode visible --gates CACHE/external.npz --jobs 6
    python -B protected102.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --controls CONTROLS --mode words --gates CACHE/external.npz --jobs 6

Add both links-eight, eight, patch, coal and support files from this package to DEST, then run summary102.py using DEST as its input directory. Timing logs are excluded from the summary.

