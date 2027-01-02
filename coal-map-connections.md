# Where does a change of description separate detections?

[Download code and derived counts](./coal-map-connections.zip), 110739 bytes. SHA-256 b44492fa53ba7d91ce38b918bdf9fee868cba9df204097fb77427099c43eb93a. These calculations use research predictions on [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No imagery, ground-truth grids, or trained parameters are included. Results describe prediction geometry. A connected mask is not a field observation of one deposit.

## Quick check

Run in the extracted directory using Python 3. The first command checks every reported aggregate against the row files without network access, additional dependencies, labels or model downloads. The second prints the complete report.

```
python -I -B report116.py results116.json
python -I -B report116.py
```

|Query|Observations|Path in results116.json|
|---|---|---|
|Table 1, another description|1846 ordered comparisons, 167 peak pairs|raw.eight.all|
|Table 1, cleanup|2050 occurrences, 341 peak pairs|clip.eight.all and groups always, switch and absent|
|Minimum additions by output|2050 occurrences per output|splits.P, J, X give total, one, at most four and summed cost|
|Mask matches|1096 two-peak groups|splits.count gives groups, merged, nearest, initial, jointly pruned and clipped matches. Use one prediction per merged group and two per split.|
|Locations|4086 detections|sites.all, matched and small give N and Site/Intact for raw, Joint, uncut with fallback and Clip. Small uses actual pixel area for the assigned annotation.|
|Coverage among matched detections|105 merging, 51 unmerged in at least one layer|sites.merging and sites.opportunity|
|Budget of four added pixels|1846 ordered comparisons|splits.four_budget gives minimum restoration, shortest spatial paths with cost ties resolved optimally, and visual uncertainty|
|Neighborhood change|Same source layer, same pair, same reference|raw.grid and clip.grid give the two matrices. Bins are 1, 2, 3–4, 5–8, 9–16 and 17 or more. See common8, common4, lost and new.|
|Grouping and controls|As labeled in each block|eight and four contain all, main, held, isolated, greedy, two, many, Same, Diff and BG where applicable. controls count original merging slots also merging under road and book captions. Use the clip.eight groups to count each merged slot once.|

The arrays counts, pair, component and tile list success at one pixel, at least one required pixel, unique minimum set, connection after adding the largest patch, intersection with any minimum set, and attainment of a global minimum within that patch. The first array counts comparisons. The others first average within each unit, then weight those units equally. A component key includes its source layer. Pairs and tiles include the fit pool. For one, miss and empty the two entries mean at least once and always for a pair. A pair can occur in both group sizes. Group totals need not add across arbitrary strata.

## Recompute from released prediction rasters

Obtain the following archives separately. Keep the per-tile ZIPs in MAPS compressed. Use Python with NumPy, SciPy and Rasterio. Use fresh output paths. Do not disable assertions.

|Directory|Contents|
|---|---|
|MAPS|[Predictions](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md)|
|COMP|[Selection rules, unmodified component results and rebuild111.py](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md)|
|REPLAY|[Source events, replay, control and diagnostic records](https://github.com/answer112/coal-map-survey/blob/8db4499693431c94d57d07a5f8744b4f8e8e79ad/coal-connection-replay.md)|
|LOC|[Location and scale records](https://github.com/answer112/coal-map-survey/blob/5c25e2c4eaaca80317e292d3cd4686ee7eb1d914/coal-location-checks.md)|

```
python -B grid116.py MAPS COMP REPLAY fresh --jobs 4
python -B extract116.py COMP REPLAY LOC fresh/offsets.json
python -B flood116.py MAPS 4
```

Compare the three JSON files in fresh with the supplied files by parsed value. The independent flooding calculation reads the supplied two sensitivity files. It checks 1846 and 1863 raw comparisons, including a separate test allowing shortcuts through all reference foreground. It requires only NumPy and SciPy and returns [1846, 1863]. Training and refitting are separate from replay. The archive guides above give the upstream data and command dependencies.

## Record keys

A sensitivity row contains neighborhood, source layer (0–7), two one-based peak IDs, lowest group ID, group size, original annotation class, number of missing references, two control flags and reference-indexed results. X denotes the same layer after clipping. Numeric keys denote other raw layers with both endpoints present but separate. Results give minimum cost, union size, mandatory count, unrestricted cost, number of missing pixels, patch count, largest area, tie count, whether the selected largest patch intersects any optimum, minimum cost within that patch or zero on failure, and intersection and reconnection flags when all tied patches are included.

In offsets.json each tile stores membership of the greedy and isolated subsets, one site row per detection, and one event row per merger. A site row records a box match, a size flag used only for matched records, the original patch size and three surviving sizes. Each event has layer, two IDs, spatial and uncertainty controls by raw reference, initial, Joint and Clip costs, then five match counts only for two-peak events. See plan116.md for the retrospective design.
