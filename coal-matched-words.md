# How much does the wording of a request matter?

Download [coal-matched-words.zip](./coal-matched-words.zip), SHA-256 0e5d98f489e81fc6c3e5d855bfadbced3481263553fe1973471bfe8263d159bd. For the definitions, geometry checks, training code and companion archives see the [reproduction guide](https://github.com/answer112/coal-map-survey/blob/944fd4c0787c5b8fdef36283b1f4de917f380118/coal-inspections.md) and [inventory comparison](https://github.com/answer112/coal-map-survey/blob/25dd90859ae14bffd8303560b490b1cec05749ce/coal-bounds.md). To recompute the new numerical comparisons, extract to a separate directory, change to it, and use Python 3.10 or later.

    python -I -B summary97.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results97.json')"

### Reading the files

The two .npz files contain only image identifiers and score grids. Four repeated coal requests check the computation. The next eight concern mine roads, the final eight refer to library books. The original eight coal descriptions are supplied by the LIST and LOCAL archives. The two controls target different concepts, with the same numbers of visible tokens as the corresponding coal requests. The detector, head and planning priorities remain fixed. See words97.json for the order and plan97.md for the analysis choices. The two Scaled versions impose the coal mean at each grid position plus the centered control scores multiplied by a single positive factor per tile to match the total squared variation in the coal bank. These are synthetic inputs for a sensitivity analysis. The study has only coal waste annotations.

The raw files contain one row per detection with the number of supported pixel-pair differences in Full, an indicator for at least one 64-cell patch with support, Pass at 64, any overlap of the representative patch with its assigned reference, and complete inclusion. Results under raw_checks sum these fields. The remaining per-tile files give the norm of the centered stack before resampling, number of records, window union area, and counts of differences and changes in pixel error in windows and across the tile for Full and Joint. Path is the total supported pixel-pair count in Joint.

Matched rows give the initial detection number starting at one, reference area, initial eligibility, largest raw opportunity in the window capped at 64, number of merging layers, whether partners vary and the pair details. For pairs with at least 16 connected visible cells the entries give the zero-based pair index in combination order, largest visible area, largest supported area, success on reference tests and intersection of the largest supported patch with the assigned annotation (only evaluated from 16 cells).

Threshold rows give total matches, raw opportunity, eligible opportunity, visible area test, supported area test, Pass, Hit, In, any passing pair hitting, any passing pair contained and the number of passing pairs. Shared counts overlap with the coal bank among records with varying partners, Pass at 64 and any merger, respectively. Zones and omit use the archived spatial groups. These numbers describe repeated measurements on the same images.

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Run the following commands in the new archive directory, replacing MODE successively with coal, road, book, roadScaled and bookScaled. Run locate97 once for the original requests. Copy groups81.json into DEST before summarizing.

    python -B protected97.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode MODE --gates CACHE/external.npz --jobs 6
    python -B locate97.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode coal --gates CACHE/external.npz --jobs 6
    python -I -B summary97.py DEST check2.json

### Optional grid regeneration

For this step only use the RGB files, a local Qwen3-VL-4B-Instruct snapshot and the working tree ROOT described in [the training archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md). Use its training directory as ROOT with Python 3.11 or later. Set CWDSET_ROOT to the dataset folder containing images and labels. Set COAL_QWEN to the snapshot directory and use the original model environment and two new output folders. The commands check exact score agreement with A and B on the reference setup. Kernel or checkpoint changes can affect exact equality.

    python -B main97.py ROOT words97.json DATA MAINOUT --lock a71bbd4b88eb1443c90fddcade841d24b2c6b69b994aff691fdb452bd6e4e37a
    python -B held97.py ROOT words97.json STABILITY HELDOUT --lock a71bbd4b88eb1443c90fddcade841d24b2c6b69b994aff691fdb452bd6e4e37a

The analysis is retrospective. A high response to road or book terms only shows sensitivity of the fitted coal model. It is not a test of road or book detection.

