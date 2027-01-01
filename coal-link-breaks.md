# What a missing mask link tells a recipient

Download [coal-link-breaks.zip](./coal-link-breaks.zip), SHA-256 56117af2dee70c5833d490ef81fb1a3b2412d17520bcd02012e30f34d3b98987. Extract in an empty directory. The numerical replay requires only Python 3.10 or later.

    python -I -B summary101.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results101.json')"

### Main figures and inputs

- [Map comparisons and support](https://github.com/answer112/coal-map-survey/blob/25dd90859ae14bffd8303560b490b1cec05749ce/coal-bounds.md) and [recipient flags](https://github.com/answer112/coal-map-survey/blob/1e877b1e53f386dae04f9c5bc0db483a7104eff4/coal-checks.md) give the underlying export comparisons.
- [Merger analysis](https://github.com/answer112/coal-map-survey/blob/18656a817e4029b1bd9d75083541722fc73c3479/coal-mergers.md) and [same-record overlaps](https://github.com/answer112/coal-map-survey/blob/24ccaaf9778dddf9ff8fa7e7f7d05c1a10d045d2/coal-adjacency.md) give the components of the mask-IoU comparisons.
- [Raw-window orders](https://github.com/answer112/coal-map-survey/blob/8971887eb5f7b7a2577bee6c164d280c2794d8f1/coal-raw-windows.md) give area and signal controls. The [earlier graph audit](https://github.com/answer112/coal-map-survey/blob/5980a61246d8b0d634c20935a62031f16d1fb439/coal-alarm-lists.md) supplies the intersections and membership lists.
- [Model guide](https://github.com/answer112/coal-map-survey/blob/944fd4c0787c5b8fdef36283b1f4de917f380118/coal-inspections.md) gives the experimental sources and fitting instructions. This package includes no imagery, training labels or weights. The numerical checks use previously recorded predictions. See plan101.md for the order of decisions.

### Numerical fields

Record IDs start at one and follow initial raster order. Files beginning with links contain groups of three numbers in missing (a missed peak or foreign peak in a linked component, number of missing initial links, and total number of failed comparisons including unavailable components). Only the last two counts enter the link rules. Candidates are admissible initial box assignments with indices of the detection and annotation, intersection area and union area. The edge fields give grid boundary flags.

For each fit, total, rules and budget rows report the numbers of selected records, records that ever merge, records with changing partners, incident intersection edges, actual merger pairs reached through either endpoint, intermittent target pairs reached, persistent targets reached, total targets reached, targets reached using score-free assignment, failed records found, distinct tile grids and occurrences of actual pairs over the layers. Here a target pair has two separate assignments. Wrong membership on a complete set of links and an incomplete set of links both count as failure. No reference assignment or membership test is used to rank records.

In results101.json each sequence under ranks gives the sorted first rank of either endpoint of each target. Expected gives mean coverage for uniform sampling without replacement of up to 75 records incident to a contact. The assignment checks give original and alternate match counts, numbers of competing detections, ambiguous detections and changed assignments and the size of the symmetric difference in target sets. Case rows identify tile and detection IDs, number of merging layers, indicators of a broken link for both endpoints, boundary flags for prediction and annotation at each end, and competition and ambiguity indicators. See distances101.json for coordinate system and number of edge cases per grid, then the complete pairs of tile IDs, grid intersection flag and separation in meters. To repeat that check use rasterio and shapely with the validation GeoTIFF directory VAL.

    python -B spacing101.py . VAL geo-check.json

## Rebuilding from the original labels and saved model outputs

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Extract [alternate geometry](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) to SHAPE. DATA includes the two subdirectories clear29 and clear47 from the archived detector traces. For SETTING use eight, clear29 and clear47. The modes clear29 and clear47 can reconstruct the planning masks from scratch, which takes longer. Leave assertions enabled and use fresh destinations.

    python -B protected101.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --shape SHAPE --mode SETTING --gates CACHE/external.npz --jobs 6

Copy the four areas files, the two eight files and both clear files from this download into DEST. Recompute the summary using summary101.py with DEST as its input directory. For an independent regeneration of the pre-existing inputs follow the two graph and raw-window packages linked above.

