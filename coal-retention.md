# Coal waste detections | Retention and inspection with the same initial matches

[Download coal-retention.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-retention.zip) (222,822 bytes)

SHA-256

    6fb3bf1faff3c2b7b00d026ea4166698627353c7e77b440a6ddf2c815620e6aa

## Check the archived results

Extract the five files. In the resulting directory run

    python -I -B count80.py

Use standard Python 3.10 or later. This verifies paired counts by original detection, changes relative to two baselines and passing sets within queue prefixes. These are retrospective evaluations of saved C and D predictions on the development and geographic refit images. The package includes only numerical outputs and code.

## Separate the effect of ranking and path screening

See the [recipient comparison](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md) and [binary map archive](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) for earlier releases. DATA combines the numerical records and geometry. STABILITY, DIRECT, TRIPLES and RECIPIENT refer to extracted coal-stability, coal-direct, coal-triples and coal-recipient respectively. Use absolute paths and a fresh output file.

    python -I -B order80.py DATA STABILITY DIRECT TRIPLES RECIPIENT order-replay.json

Compare the parsed output with order80.json. Visible uses the area of the largest connected patch of visible differences. The score ordering uses the same candidates and the initial detector scores. A score per original raster component suffices to reproduce this ordering for these images. Score ties resolved by raster label versus original peak index gave identical orders here. Covered tests complete three-map correspondence over the whole tile, without using the original peaks. The other filters require producer information. In the Window comparison a partial triple list can exclude records even when the producer could inspect them.

## Reference overlap and supported differences on the same records

Use the [spatial group guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) for DATA (combined records and geometry), STABILITY, DIRECT, LIST and PAIRS. TRIPLES is the directory extracted from coal-triples.zip. Use absolute paths and new output filenames. Keep assertions enabled.

### Check the counts in standard Python

    python -I -B paired80.py DATA STABILITY DIRECT TRIPLES quick.json --saved paired80.json

This reuses each record's intersection and union counts, peak state, path areas and TIFF codes. It recalculates the endpoint flags and all comparisons. It checks exclusions and eligible patches against abstain74.json and held74.json, TIFF codes against triples78.json, and group Final identities against groups78.json. Compare quick.json and paired80.json as parsed JSON.

### Rebuild the records

Place screen72.py from coal-screening alongside paired80.py. Use NumPy, SciPy, Pillow, and the original CWDset labels/val and labels/train folders as VAL_LABELS and TRAIN_LABELS. STABILITY supplies fits69.py and tie69.py, DIRECT supplies abstain74.py, and TRIPLES supplies reader78.py and triples78.py.

    python -B paired80.py DATA STABILITY DIRECT TRIPLES replay.json --pairs PAIRS --list LIST --val VAL_LABELS --train TRAIN_LABELS --jobs 4

An optional `--gates CACHE/external.npz` reuses the corresponding fits69.py held gate cache. The replay requires no RGB imagery or training. Compare replay.json with paired80.json.

### Units and outcomes

Each tile/peak key keeps its initial box match throughout. C and D each store the peak state followed by box and mask intersection and union counts with that same reference. Tests compare twice the intersection with the union. A requires a distinct peak on each update and all four IoUs at least 0.5. Loose tests the same overlaps on the whole component even after a merger. Read requires A and a closed, peak-consistent triple after TIFF decoding. The TIFF codes come from triples78, with a fresh round trip for cleaned Overlay and exact identity for Initial. These record-level tests do not imply that every component in the tile is readable.

Aligned adds reference containment of the peak and initial mask IoU at least 0.5 to A. B is the full-queue Final flag. It also requires eligibility and a connected common-path difference of at least 64 pixels. Initial repeats the original mask in both requests and therefore has no B. Clean removes all components lacking an original peak on each Overlay side. If that removal creates a displayed disagreement absent from the unrestricted pair, the affected peak is ineligible for B.

Read each endpoint's gain and loss against the named baseline on that same endpoint. In the Window merged stratum, A_vs_loose.retained counts method A successes that already passed the merged overlap test, while A_vs_loose.gain counts successes that also repair an overlap failure. Matched peers are defined by an additional initially matched peak on either merged side. Group window and match_window areas are copied from groups78 and count each covered pixel once. Group tiles includes tiles without initial matches. Other stratum tile counts include only represented tiles.

Failure counts include a pass cell. A tests loss before merger and then the box and mask thresholds. Loose tests ignore merger. In either geometric breakdown, both means at least one box and at least one mask miss the threshold, possibly on different requests. The public key for Known pair is `pair`, for cleaned Overlay `clean`, and for Fixed list `list`. Counts of induced disagreements cover initially matched peaks only.

## Source and integrity

Derived from [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and recorded model predictions. We converted component pairs and ground truth assignments into intersections, union counts, peak tests and rank lists. The package includes no source imagery, label rasters, learned parameters, manuscripts or author details.

    444f4817d686c07af5f55affc64ebd283e2181dd08d6bbf1e75708a91e260ebd  count80.py
    26ca8e70a5523e0111d30958a2f31b01e764660a887db172fc6c8a38f94ada54  order80.json
    d6ed079b39c289158123a93cf6f66d81aaca154207714e287f37cf691a2187a7  order80.py
    cc3e4c600d96eccf92ed7646643e7c8e828e04c306d1006e9d6f0aa8ea5227e8  paired80.json
    8291b461201441ebcc2aa143567485037a1b4fd740cb511317198d711a210868  paired80.py
