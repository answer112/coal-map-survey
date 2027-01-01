# Inventory effects, spatial groups, aligned chips and selection cost

[Download coal-inventory-cost.zip](./coal-inventory-cost.zip), SHA-256 54961bc98dce61dbda8c97a3fdf6d2d12259a449d6735d133ac11a46c2a7faa6. Extract to an empty directory and run there with standard Python 3.10 or newer.

    python -I -B summary108.py . check.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert f('check.json')==f('results108.json')"

This checks the measurements from the included derived records. For image-level processing and readback see the last section. There are no original images, annotation rasters, pretrained models or manuscript files in this package. The comparisons are retrospective. Geographic refits reuse training areas. None is a new regional sample.

## Interpretation

The baseline and selected records are from the [first-query experiment](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md). The geometry files for the reduced list are from the [inventory comparison](https://github.com/answer112/coal-map-survey/blob/25dd90859ae14bffd8303560b490b1cec05749ce/coal-bounds.md). J, U, T and C are Joint, the first support-weighted cut, Whole and Fusion. All comparisons start from the same eight unrestricted predictions. The score filter changes the peaks that count for ownership and the geometry that controls edits.

In each coal file a row gives assignment index (zero when unmatched), high-score flag, original winning pair index in lexicographic order starting at zero, original area and nearest edge distance in cells (negative if empty). The next field gives four lists in J, U, T, C order. Each list contains the total number of supported pixel and pair combinations for the record, surviving largest connected area at the original site, and remaining cell count there. Rows above the threshold add the rebuilt pair and area, then output scores after rebuilding on the original sites and on the new sites. High scores include 0.90. The analyst never uses an assignment to select a site.

In results108.json the groups, parts and inventory counts are ordered as number of records, assignments, failed readbacks for the unrestricted masks, initial patches reaching 64, then four triples in J, U, T, C order giving supported total, retained sites and intact sites. The last two entries count C-only and T-only sites. The three inventory rows are original high-score objects on the full list, the same proposals after rebuilding, and original proposals reselected after rebuilding. The two following counts give new proposals meeting the size threshold and original proposals switching pair. The inspection arrays give shared chip count, false and missed foreground, their sum, chips with more and fewer errors than visual uncertainty, errors at 10, 25 and the earlier short-list budgets, differences in location from T and the previous budget after omitting each group. V scores by visual uncertainty and R by the original differences.

Times are descriptive measurements. The cost files record the common preparation time in seconds, four samples per selector in seconds and peak extra allocations in bytes with Python tracemalloc. Each array of three in sample or conflict in results108.json gives median, mean and maximum of per-tile statistics. The order is common stage in milliseconds, T then C, with milliseconds and KiB for each choice. The assignment thresholds, chip rule and hardware are documented in the plan or the paper. The sample is systematic and the eleven tiles with contact conflicts are also measured. No assumption of independent pixels or groups is needed to reproduce the sums.

## Rebuilding from the original labels and saved model outputs

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy, Pillow and Rasterio (tested with 1.5.2 and GDAL 3.12.2). Keep the original grid and coordinate system in each source label file. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Use a new DEST and keep assertions on.

    python -B protected108.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode coal --gates CACHE/external.npz --jobs 6
    python -B protected108.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode cost --gates CACHE/external.npz --jobs 1

Copy the groups81, selected, baseline and filtered JSON files from this download into DEST. Run summary108.py with DEST as input. For a new timing run, compare only non-timing fields to results108.json. To reproduce the original summarized times, use both cost JSON files included in this archive.

