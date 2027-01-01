# Coal waste detection | Shared maps for a finite vocabulary

[Download coal-local.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-local.zip) (11,005,785 bytes)

SHA-256

    8b9734436d049381924f462db3e9f4a51a40490b1666253e7857de30d0546ddf

This archive adds a finite-vocabulary comparison and an error audit to the previous releases. It contains numerical outputs, code and the plan written before the twelve additional responses on the geographic refits. It contains no source imagery, annotation rasters or pretrained weights. The models and the four geographic groups are the previously reported ones. This is a retrospective extension.

## Start with the archived numerical records

Extract the archive. In the extracted directory, with Python 3.10 or later, run

    python -I -B stats81.py > spatial.json
    python -I -B count81.py > prompts.json
    python -I -B proof81.py

No numerical dependencies or data download are needed for these commands. The first two produce JSON. The third exhausts 4,096 prompt triples in a two-row grid and 512 in a line, checking greatest feasible sets against enumeration. The commands refuse to run with assertions disabled.

In spatial.json the main and held pools are distinct evaluations. The two pools must not be treated as independent replications. Under all and groups, fixed is the fixed list, panel is a common minimum-cut selection of overlay or fixed components, single prunes independently in each prompt and bank removes switches jointly. Each method has one output per prompt. On the fourteen English prompts the 91 pairs are in lexicographic order of prompt indices starting at zero. Indices 0 and 1 are C and D. Indices 2 through 13 are the twelve strings in phrases63.json in order.

- sites counts distinct tile pixels whose exported label varies among the fourteen prompts. In single, this includes artifacts. bad_sites counts pixels with an introduced difference for at least one comparison. A site can show both genuine model variation and an artifact across different prompt pairs.
- f and u count original differences and those supported by a common path to a unique raw peak, summed over pairs. fm and um restrict these counts to initial matches. spurious counts displayed differences where the original labels agreed. spurious64 counts peak-pair comparisons with an eight-connected artifact of at least 64 cells. visible excludes spurious differences before applying the direct patch threshold even in single.
- all_kept requires separate matching footprints and boxes under every prompt at the same initial match. queued comparisons (queue) have 64 connected supported differences. queried counts distinct detections in the queue. final requires the original peak and reference tests as well. hit counts distinct original detections with any final pass. A path is a property of the model output, not a material label.
- error and near_error are added errors minus corrections on all windows and initially matched windows, relative to the visual map repeated fourteen times. The denominators all_area and near_area include all fourteen layers. A pixel in overlapping windows is counted once per layer. near is a subset of all. Paired triples give shared, gained and lost counts for bank versus each comparator.
- In scope81.json and geobank81.json, peaks stores all-layer retention, varying sites, direct differences, matched direct and supported differences, number queued and number passed. Each hex string in success encodes 91 flags with the first pair in the least significant bit. Each single example gives maximum artifact size, one-based peak, and the two zero-based prompt indices for that tile.
- In prompts.json, fixed is the original fixed list. pair applies joint pruning to just the two current requests. bank applies the shared fourteen-layer gate. In the C/D tables in total81.json, pair instead denotes the earlier two-candidate optimizer. local chooses Window in passing regions and Region elsewhere. Tile uses the same decision for whole tiles.

## Rebuild from existing scores

The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md) and [AUDIT](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. All output JSON files can be compared as parsed values. No training or RGB input is needed for these replays.

    python -B local81.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION local_check.json --pairs PAIRS --list LIST --val VAL --train TRAIN
    python -I -B total81.py DATA STABILITY DIRECT RECIPIENT RETENTION local_check.json total_check.json
    python -B family81.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST VAL TRAIN family_check.json
    python -I -B summary81.py family_check.json RETENTION/paired80.json RECIPIENT/edits79.json summary_check.json
    python -B vocab81.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST AUDIT VAL vocab_check.json
    python -B scope81.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST TRACE/panel66.json VAL scope_check.json
    python -B geobank81.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST TRACE/panel66.json VAL TRAIN new81.npz held_check.json

The geographic replay regenerates the fixed and planning gates unless a matching fits69.py cache is provided with --gates. Adding --main to the last command independently recomputes the prior Panel flags on development tiles and checks them against panel66.json. That output includes the extra field selection. In local81.json, the 24 codes are a 2 by 4 by 3 grid in row-major order. The first split is matched windows versus the rest of the window union. The second distinguishes passing tiles, passing regions in failed tiles, failing regions with a Tile retention gain over Window and remaining failing regions. The third marks background, a reference whose detection gains retention under Tile and other foreground. The two initial entries per row are area and initial errors. Three four-entry blocks give C repairs and harms then D repairs and harms for Window, Region and Known pair.

## Regenerate the additional Qwen3-VL scores

This step needs the [training source kit](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md), the original imagery, the indicated local model and GPU environment. ROOT contains plan/anchor56 and plan/paired33. Configure COAL_QWEN and CWDSET_ROOT as in the source kit. Use a fresh destination. The following invocation uses the original fixed text list and the four fitted response heads.

    python -B encode81.py ROOT LIST/phrases63.json STABILITY DEST --lock f37a4298a115fff2800f8650cdf729b1438e03c9560afcf0ea3ae0d4d1ca10b0

Verify the numerical arrays stems and scores against new81.npz. The encoder checks 870 original A/B responses and produces 5,220 additional score grids. The uncompressed arrays are the comparison target because ZIP container metadata can vary.

