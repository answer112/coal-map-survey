# A whole patch or individual pixels?

[Code and derived comparisons](./coal-replay-costs.zip), 47441 bytes. SHA-256 06542a3aee9dffcda66838a6a14db901e7b1e73628264c157527b2314935de54. These computations use predictions for [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No input imagery, complete annotations or weights are included.

### Offline check

Run these commands in the extracted directory. Only the Python standard library is needed.

```
python -I -B stats118.py results118.json
python -I -B stats118.py
```

Read scale.origin, scale.double, scale.common1 and scale.common2 for the two scores on all available comparisons and on identical keys. A key is the pool, tile, two one-based IDs and the ordered source and reference layers. lost and new record the nonshared comparisons. Read strata for assigned-box counts 0, 1 and 2, and for label relations Diff, Same and BG. cases lists all double assignments. many groups the cases in which one whole patch cannot suffice.

|Field|Meaning|
|---|---|
|n, pairs, tiles|Ordered comparisons, distinct pairs, distinct tiles|
|fail, fail_pairs|Largest patch alone fails, measured by comparison or by pair with at least one failure|
|cost1, only1|One addition suffices, and the subset with a unique one-pixel solution|
|counts|Largest fails and misses all minimum positions, fails but overlaps, succeeds without overlap, succeeds with overlap|
|rates|Pair-balanced largest failure, cost one, unique one, and unique given cost one. Last rate averages only pairs with at least one cost-one case.|
|omit, range|Same rates after dropping one of 11 pool-specific spatial groups, and range across omissions|
|best, opt, un|Smallest feasible whole patch, pixel minimum, union of minimum sets on the comparisons admitting one whole patch|
|delta, un_diff|Per-comparison difference best minus opt or best minus un|
|all_k, all_union|Minimum and union on all comparisons|
|multi|Number of comparisons, number of pairs, selected paths using third peaks, disconnected after deleting other peaks, higher finite cost, unchanged cost. Avoidance checks are available only for the native scale.|
|cuts|Number of compulsory positions summed across comparisons, number disconnecting the original source upon individual deletion, comparisons with at least one compulsory position, comparisons with at least one such disconnection|

For cost arrays the entries are minimum, inclusive quartiles (three entries), maximum, sum and counts at most four and at most sixteen. The summaries describe predictions and do not measure review time. Spatial omissions are descriptive checks.

### Direct raster checks

Obtain MAPS from the [prediction archive](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md). Follow the [scale archive](https://github.com/answer112/coal-map-survey/blob/5c25e2c4eaaca80317e292d3cd4686ee7eb1d914/coal-location-checks.md) for DATA, GEO (STABILITY), LIST and LOCAL. LIST supplies new63.npz and LOCAL supplies new81.npz. Keep the per-tile prediction ZIPs compressed. Use Python with NumPy and SciPy and a new output directory. Keep assertions enabled.

|Directory|Data|
|---|---|
|REPLAY|[Original connections](https://github.com/answer112/coal-map-survey/blob/8db4499693431c94d57d07a5f8744b4f8e8e79ad/coal-connection-replay.md)|
|GRID|[Raster comparisons](https://github.com/answer112/coal-map-survey/blob/5e40252d7425ab990ed9f1425e2bc6254411cb9d/coal-map-connections.md)|
|LOC|[Detection scores and scale checks](https://github.com/answer112/coal-map-survey/blob/5c25e2c4eaaca80317e292d3cd4686ee7eb1d914/coal-location-checks.md)|
|READER|[Spatial groups](https://github.com/answer112/coal-map-survey/blob/ae0a818b0d196a0f76ada7cf47dd26b0d6701127/coal-clip-reader.md)|

```
python -B cost118.py MAPS DATA GEO LIST LOCAL REPLAY GRID LOC READER fresh --jobs 6
```

Compare both costs files against the supplied files by parsed JSON value. Each stored tile has a spatial group, list of score and assignment ID by detection, and merged pair occurrences. Each occurrence gives scale multiplier, layer, two IDs, peak count in the source group, native endpoint annotation class, count of missing references and results by separating layer. Results give minimum cost, union size, compulsory count, smallest feasible patch size (zero if none), failure of the largest patch, no intersection with the union, number of individual deletions breaking the original connection, minimum cost avoiding other peaks and indicator that the selected path visits another peak. The last two only apply to native multi-patch cases. Deletion and avoidance are not evaluated for doubled logits. For doubled logits use the first six entries only.
