# Costs of local inspections and factors determining the selected window

[Code, coordinates and numerical observations](./coal-window-costs.zip), 126244 bytes, SHA-256 215e9bddf7ac0caff1a98d6240abdfa68d05be181154b41b277e1888e0f8517a. Derived from [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No source rasters or model parameters.

### Quick verification

Extract to an empty directory. Use Python 3.10 or newer with assertions enabled.

    python -B start126.py

This checks results126.json using the standard library and the per-query records. For spatial126.json and shift126.json follow guide_shift126.md with the additional linked files.

### Rebuild from earlier prediction fields

See the [first window guide](https://github.com/answer112/coal-map-survey/blob/81ead04e823c570c2779f9d335677805185cf139/coal-bridge-audit.md) for DATA, GEO, SHAPE, LIST, LOCAL, GRID, FIT and LABELS. SOURCE is the extracted directory of that guide. SIZES is the [shared observation archive](https://github.com/answer112/coal-map-survey/blob/2e38984fb795ce2c0494ef7102cbc9911874c179/coal-shared-windows.md). SCALE is the [map sensitivity archive](https://github.com/answer112/coal-map-survey/blob/5c25e2c4eaaca80317e292d3cd4686ee7eb1d914/coal-location-checks.md). Use an empty output folder and NumPy, SciPy and Rasterio.

    python -B choose126.py DATA GEO SHAPE LIST LOCAL GRID FIT SOURCE SIZES SCALE fresh --jobs 5
    python -B measure126.py DATA GEO SHAPE LIST LOCAL GRID FIT SOURCE SIZES SCALE fresh LABELS fresh --jobs 5
    python -I -B stats126.py fresh . check.json

Compare the last JSON output to results126.json. The first command uses predicted mergers, visual fields and the archived response arrays. It matches the original selection records at scale one and verifies the merged pairs at both scales. The second command uses the CWDset foreground, testing all candidate selections on all joined layers and checking the shortest-path decisions against direct pixel deletions. The third command uses the same order124.json from the preceding guide.

### Record layout

In choose1 and choose2 (original and doubled visual logits) rows give two one-based peak indices, ten shared choices, and per-layer entries. The latter list zero-based request index, fresh choices for that layer, separate optimal depth and the ten shared choices' depths. Method order is Maximin (sorted vector, then negative count), Minimum (minimum only, then count), Count (total eligible negatives), Positive (number of positive depths, then count), Sum (sum of depths, then count), VectorRaster and MinimumRaster (no negative count for ties), then FirstDepth, FirstCount and FirstCenter. The three fresh choices are Depth, LayerCount and Centered. All remaining ties use the smallest top-left index, 512 times the zero-based row plus column. In the measure files the same pair is followed by endpoint class, background flags, peak indices in the image (same convention) and rows for the joined layers. These contain the request index, a dictionary of [depth, exceptions, reversal cost] by location and, for each fresh method and prefix of purchases for the pair, the decisions from applying any purchased window singly or combining their observed background.

In results126.json normal and double use the original or doubled visual logits. All includes every pair. Diff requires separate annotated components. Positive and Zero partition Diff by whether the separate worst-depth upper limit is positive. Common uses the same pairs across both scores with each score's own joined layers. The method array uses zero-based positions as follows.

- 0 to 3 give cut occurrences, equal-pair mean percentage, Any and All.
- 4 to 7 give number of pairs attaining the upper depth limit, numbers with worst depth at least one or two, and summed worst depths.
- 8 to 12 give number of layers with positive depth, depth above one, a count certificate, then pairs with all layers certified by their own counts and pairs with all cuts surviving one change.
- 13 to 17 give pairs on which Maximin made more or fewer cuts, pairs selecting the same locations as Maximin, distinct windows, and distinct pixels per tile summed across tiles.

commonRows gives pool, tile, two peak IDs, layer counts at both scores, number of common layers, both separate depth limits and Maximin successes on the common layers in the two runs.

Queue is indexed by charging scheme, pool, method and pixel cap. 1000000 denotes a full scan. Window charges for distinct windows, pixels for the union of their pixels. The first variants query two endpoint flags before considering a pair and skip background endpoints. Context4 and context8 charge neighborhoods for those two checks using union costs. In window_first, endpoint readings have a separate cache. Point_reads counts new pixels for checking endpoints. Flagged_pairs counts skipped pairs, checked counts distinct endpoint positions queried for screening. Plan scores each committed observation as scheduled, reuse tries every purchased window of that pair on all its joined layers, and combine tests their union. A prefix can stop before all layer-specific locations for the last pair are acquired. Missing categories in the count dictionaries are zero. Pixel coverage is a property of a tile grid and does not measure acquisition or personnel time.
