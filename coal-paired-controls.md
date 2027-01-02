# Candidate locations, paired budgets and vocabulary controls

[Download scripts and numerical prediction records](./coal-paired-controls.zip), 144797 bytes, SHA-256 ff1b27982ccda5ac5d2d70d646cd883668bf8f626d5c80fca2ad7f775c370030. Derived from GaoFen-2 [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Pixel indices describe predictions. The archive excludes raw images, labels and model parameters.

### Recompute the tables

Extract the previous releases into separate directories. Replace directory tokens with paths. Python 3, standard library, with assertions enabled.

- FIT is [path baselines](https://github.com/answer112/coal-map-survey/blob/52e31dd4dbdbc18a7e4a8c0f16923bde31cebb83/coal-path-baselines.md)
- COST is [earlier paired costs](https://github.com/answer112/coal-map-survey/blob/44f9527cce6915445e6c3e4d4752b4af07fddfa5/coal-replay-costs.md)
- BATCH is [batch comparison](https://github.com/answer112/coal-map-survey/blob/00e1ebf4a03e5bb5d01c4b818813194ab8aa0f5b/coal-batches.md)
- INVENTORY is [record costs](https://github.com/answer112/coal-map-survey/blob/5de4a70dc7a4a4cdfff737a168a5e92d973d38fd/coal-inventory-cost.md)
- COMP is [component comparisons](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md)

Run in the extracted directory. The first line checks the spatial, path and vocabulary results. The second also verifies the delivery and prompt expansion counts. Omitting the final filename prints the results.

```
python -I -B stats120.py FIT COST results120.json
python -I -B stats120.py FIT COST BATCH INVENTORY COMP results120.json
```

- In paired each budget lists peak pairs, comparisons, successes by fewest steps and by minimum additions, pairs and tiles gaining at least once, equal-pair success percentages and their difference, then the range of differences when leaving out one spatial group. The suffixes -4 and -8 indicate common comparisons under different adjacency rules. Keys starting with a numeric tile are the six doubly assigned pairs.
- Each links row lists fit, tile, original peak IDs, merging and separating indices starting at zero, original and new minimum sizes, intersection and union counts for possible locations, minimum and symmetric Hausdorff distances between those sets, then the two peak displacements. All distances are Euclidean in pixels.
- In terms the first six fields count all within-tile pairs, merged, separate and absent layer occurrences, pairs with a change and ordered changes. Fields 7 to 11 give the same first five counts on the original changing pairs. The remaining five give identical ordered changes, pairs with such a change, cases with overlapping and identical candidate sets, and mean Jaccard for recurring comparisons. In slots the 24 counts of recurring ordered changes follow the lexicographic order of all permutations preserving visible token lengths.
- In delivery each ordinary row shows passing combinations and distinct records. Old restricts the expanded stack to its original 28 comparisons. The delivery rows show total records, readable records before protection, supported differences for Full, Joint and Clip. Detail checks the region on tile 2551.

### Reconstruct the controls

Use NumPy and SciPy. The FIT guide specifies DATA, GEO, SHAPE, LIST, LOCAL and GRID. WORDS is the [alternative vocabulary archive](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md). The destination must have no existing control files.

```
python -B paired120.py DATA GEO SHAPE LIST LOCAL GRID FIT WORDS fresh --jobs 6
```

Compare the resulting two JSON files with controls-main.json and controls-held.json. Each tile stores initial peaks by fit in row and column order, results by peak pair, and edge-only costs. Vocabulary order is coal, road, book, matched road and matched book. Each record gives endpoint IDs, eight joined (M), separate (S) or absent (X) states, then the recurring ordered events with layer indices, pixel cost, cost along a fewest-step path, and possible locations in raster order on the 512 by 512 grid. Each edge-only row lists the peak IDs, layer indices and both costs.
