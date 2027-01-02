# Coal waste detection across descriptions

[Code and derived observations](./coal-components.zip) (206,344 bytes, SHA-256 9b434bd2df1f3c1fe4ef134b06c1e703bf5ef87bdaa912216763671abd3f8793). These are retrospective comparisons of predictions on [CWDset](https://doi.org/10.5281/zenodo.22950251), Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We derived predicted components, local reference associations and counts. The original image bands and annotation rasters remain with the data provider. A detection identifier does not establish a separate physical deposit.

### Quick check

Unpack the archive and run these commands there using Python 3.10 or newer. Leave assertions enabled. The first two commands need only the standard library and the small archive.

    python -I -B changes111.py . changes-check.json
    python -I -B pair111.py events111.json detection-check.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert all(f(k+'-check.json')==f(k+'111.json') for k in ['changes','detection'])"

In changes111.json, select both / 64 / J / all. This compares Joint with Clip at 64 cells. The first row lists records, starting sites, baseline retained, Clip retained, both, lost, new, intact on Clip, total supported on Clip and its increment. The second and third rows describe the gains and losses respectively. Empty rows denote zero cases. Entries count sites, cells, initial errors, sites with an initial error, sites entirely on background, sites touching assigned and unassigned annotations, sites meeting the reference conditions, sites touching or entirely inside their own assigned patch.

In detection111.json the all, Diff, Same, BG and inner groups refer to all peak pairs, distinct positive labels, one shared positive label, at least one background peak and the interior subset of Diff. Pair frequencies cover all merger sizes. Strict mask matches use events with exactly two peaks. The five counts in tp follow raw, nearest peak, initial, Joint, Clip. Events count once per layer. Subtract tp from the event count (twice that count for every split) for unmatched predictions. In events111.json each row gives the zero-based layer, two one-based record numbers, label class and interior flag. Only two-peak groups include the five further counts. Signs are increase, tie and decrease of Clip relative to raw. Pair signs use total matches over the relevant events.

### Read the actual rasters

Extract the [prediction pack](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md) and replace MAPS with the folder containing main and held. Use NumPy, SciPy and Rasterio. The first command writes eight Byte GeoTIFFs for one tile to an unused directory. The second checks all 1,346 tiles. The optional third rebuilds strict matching and mean overlap with the original labels. LABELS has val and train subfolders containing the CWDset label rasters.

    python -B rebuild111.py MAPS --tile held/1650 --out NEWDIR
    python -B rebuild111.py MAPS --jobs 4
    python -B rebuild111.py MAPS --jobs 4 --labels LABELS --mergers new-events.json

The reader applies the selected windows, checks every original positive path and group tag, and checks both support inclusion and the original-patch counts on the delivered masks. It uses windows.json for the rectangles and selection bits. JSON comparisons should ignore dictionary order. To regenerate selections independently, follow the last section.

### Check the partitions and rankings

Use the extracted [link records](https://github.com/answer112/coal-map-survey/blob/0520fe176580191c9dd26dc47684adc2881059fd/coal-link-breaks.md) as LINKS, [footprint choices](https://github.com/answer112/coal-map-survey/blob/4784724604f2533fc45da2cd7f0b618b854ba885/coal-stack-choice.md) as CHOICES, [original queries](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md) as QUERIES, [geometry](https://github.com/answer112/coal-map-survey/blob/25dd90859ae14bffd8303560b490b1cec05749ce/coal-bounds.md) as BOUNDS and [overlap classes](https://github.com/answer112/coal-map-survey/blob/1d6f7fe5b48619b30552c82099baaf5ce6bd1907/coal-path-flags.md) as SUPPORT. Use absolute paths. Compare each output to the file ending in 111.json with the same stem.

    python -I -B ranking111.py events111.json LINKS prefix-check.json
    python -I -B retab111.py . QUERIES BOUNDS SUPPORT retab-check.json
    python -I -B summary111.py LINKS CHOICES QUERIES SUPPORT results-check.json

Each prefix row lists unique pairs, events, the five match totals and the three signs per pair. For the record prefixes we inspect pairs incident to a selected endpoint. The other orders budget 57 Main and 27 Held pairs. The retab counts give records, failures, starting sites, geometry and all tests for raw, geometry and all tests after clipping, then eligible Overlay proposals. The selection rows list proposals chosen, supported differences, sites, intact, reference passes, touch and containment on the assigned patch, touch on any assigned or unassigned patch, entirely background, containing initial errors, total site cells and initial errors in those cells.

### Recreate the decisions from the score fields

Use the directory layout, software and cache from [paired patch processing](https://github.com/answer112/coal-map-survey/blob/c6ac7d5775d0a7db8525c610c70b96b77189df6e/coal-patch-retention.md). Supply a new DEST, and the original VAL and TRAIN label directories for evaluation.

    python -B protected111.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode comparison --gates CACHE/external.npz --jobs 6
    python -B windows111.py DEST LIST/masks63.npz CACHE/external.npz new-windows.json

Compare the two comparison files and windows as parsed JSON objects. In the two-letter selection names R, W and O indicate raw, window-clipped or ordered proposals. P, F and J indicate initial, fixed switches and Joint fallback. WJ is Clip, RJ is Raw/J and OF is the support-weighted Panel. T chooses OF or J by the whole tile. OJ considers Overlay directly against Joint. Each query has reference ID, initial overlap class, original area, pair index, and geometry and full local eligibility flags for R and W. Values give choice, supported count, surviving area, reference eligibility, overlap with own annotation, all assigned, unassigned and background cell counts, and initial errors. ROI and pairing decisions are label-free. The overlap and match scores use the annotations.
