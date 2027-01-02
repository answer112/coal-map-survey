# Detection confidence and patch selection

[Scripts and derived tables](./coal-patch-tests.zip), 154980 bytes, SHA-256 d58dab145a654fa2cbaa1c7afc097e6f8fb4db89f4ecf76bdd50fd8f241434a0. Based on provisional predictions for [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No raw imagery, label arrays or trained weights. The analyses are retrospective. They check how reported detections reconnect, without assigning physical ownership.

## Summary checks

Extract the ZIP and run the following with the Python standard library. The first command checks all reported fields against per-tile records. The second prints the complete result.

```
python -I -B stats117.py results117.json
python -I -B stats117.py
```

Read coal8-0, road8-0, book8-0 and coal4-0 for complete lists. Replace the final 0 with 0.75 or 0.9 to filter detections by visual score. Group membership is rebuilt on the fixed rasters, without removing any foreground. The main counts are records, tiles with mergers, distinct merging pairs, merging pair occurrences and missing endpoint comparisons. The all entry covers ordered comparisons with two eligible endpoints. Results from shared restrict to identical keys across vocabularies, including the tile, pair of peaks and ordered layer indices. All counts include repeated observations of the same pair. No independence is implied.

The fields counts and per_pair are comparison counts and pair-balanced proportions in the following order.

1. Largest patch fails, choosing the first in raster order for equal sizes.
2. A different single patch succeeds after failure.
3. More than one patch is necessary.
4. One pixel suffices.
5. One pixel suffices and its location is unique.
6. At least one pixel is mandatory.
7. The set of added pixels is unique.
8. At most four pixels are needed.
9. At most sixteen pixels are needed.
10. Exactly one patch suffices by itself.
11. Multiple patches each suffice by themselves.
12. The second largest is the first to succeed.
13. The first success follows a failure and has the same area as the first patch.

The sizes histogram gives exact costs. attempts counts distinct pairs with at least one instance of the first three outcomes. For the same pair, different prompt comparisons may give different outcomes. The extent vectors give group count, original pixels, delivered pixels, additions, removals, groups with additions, groups with removals and groups of equal area. These counts use all groups under coal prompts with eight neighbors, once per layer and component. Case 1650 lists the layer, member IDs and four area counts.

## Raster reconstruction

Obtain each archive separately. Preserve individual tile ZIP files in MAPS. Use Python with NumPy, SciPy and Rasterio. Use fresh output paths, keep assertions enabled and compare the two JSON outputs with the supplied group files by parsed value.

|Directory|Contents|
|---|---|
|MAPS|[Raster archives](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md)|
|COMP|[Component and window data](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md)|
|DATA and GEO|[Geometry and spatial refits](https://github.com/answer112/coal-map-survey/blob/8db4499693431c94d57d07a5f8744b4f8e8e79ad/coal-connection-replay.md) under DATA and STABILITY in that guide|
|WORDS|[Matched alternative vocabulary responses](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md)|
|REPLAY|[Vocabulary merger lists](https://github.com/answer112/coal-map-survey/blob/8db4499693431c94d57d07a5f8744b4f8e8e79ad/coal-connection-replay.md)|
|LOC|[Original detection scores and box assignments](https://github.com/answer112/coal-map-survey/blob/5c25e2c4eaaca80317e292d3cd4686ee7eb1d914/coal-location-checks.md)|
|GRID|[Raw comparison events and distance calculations](https://github.com/answer112/coal-map-survey/blob/5e40252d7425ab990ed9f1425e2bc6254411cb9d/coal-map-connections.md)|

```
python -B group117.py MAPS COMP DATA GEO WORDS REPLAY LOC GRID fresh --jobs 6
```

The group files index each tile by its original name. The first list contains box scores and one-based assignment IDs, with zero for unassigned. The second lists vocabulary, neighborhood, merged layer, two peak IDs, members of that component, absent endpoint count, original peak annotation class for coal, and separating layers. Per separating layer, the eight entries give minimum cost, union size, mandatory count, rank of the first successful whole patch (zero if none), number of feasible patches, area of the first successful patch (zero if none), largest area and number of ties for largest. The third list contains area rows and the last field gives per-layer counts of merging pairs and absent peaks on tiles with two or more detections.
