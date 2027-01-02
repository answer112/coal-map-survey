# Recurrence across detector fits and comparison of path objectives

[Code and derived coordinates](./coal-path-baselines.zip), 155538 bytes, SHA-256 983ab97bfe34458d1743f72b17c7d4cacae3e2a5d1a5e551cc926d3f6ff9e7d8. Uses predictions for [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No raw imagery, labels or parameters are included. Coordinates mark model outputs, not independent field measurements.

### Summary checks

Extract the [cost records](https://github.com/answer112/coal-map-survey/blob/44f9527cce6915445e6c3e4d4752b4af07fddfa5/coal-replay-costs.md) into COST. Run inside the current archive with Python 3 standard library.

```
python -I -B stats119.py COST results119.json
python -I -B stats119.py COST
```

The first command verifies all results and the second displays them. In baselines each row lists the budget comparison as whole patch, fewest spatial steps, minimum additions. Lack of a feasible single patch counts as failure under the whole-patch rule. For the path with fewest steps, ties favor fewer additions. geo gives the distribution of excess additions compared with minimizing additions first, whole the same for feasible patches. Quantiles are minimum, 25%, median, 75% and maximum with linear interpolation. sumdiff is the total path excess. smaller counts strict reductions. In sizes, the last entry sums feasible patch sizes only.

In fit the sizes of the original lists, linked initial components, pairs ever joined and their layer occurrences appear in peaks, matched, merging and merged. raw gives the analysis for the current fit. For each alternate detector the pair sequence is the original 107 changing pairs, those with two links, those ever joined again, those joined and separated again and those with at least one identical ordered request comparison. The cases sequence starts with 1214 original comparisons, then the subset with both peaks linked, the subset with the same ordered states, and on this last subset the counts with equal cost, identical union of possible locations, overlapping union and the same largest-patch outcome. Only the Main tiles have alternate fits. No perturbation was chosen to improve results.

### Recompute from the archived fields

Use NumPy and SciPy. Follow the [cost guide](https://github.com/answer112/coal-map-survey/blob/44f9527cce6915445e6c3e4d4752b4af07fddfa5/coal-replay-costs.md) for DATA, GEO, LIST and LOCAL. Obtain SHAPE from the [alternate detector archive](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md), GRID from the [comparison archive](https://github.com/answer112/coal-map-survey/blob/5e40252d7425ab990ed9f1425e2bc6254411cb9d/coal-map-connections.md) and REPLAY from the [earlier connections](https://github.com/answer112/coal-map-survey/blob/8db4499693431c94d57d07a5f8744b4f8e8e79ad/coal-connection-replay.md). Keep assertions enabled.

```
python -B fit119.py DATA GEO SHAPE LIST LOCAL GRID REPLAY fresh --jobs 6
```

Compare the two resulting files by parsed JSON value. For the original fit the script verifies the actual costs, candidate counts, mandatory coordinates and selected solutions against the earlier records. To recover a path, call init in fit119.py for the pool, then base for the fit and tile, construct deltas as in tile and use run_fit. The second return value stores the ordered path keyed by lower and higher IDs and the two zero-based layers. For the examples use the lexicographically first qualifying merging and separating layer indices.

Each check file maps tiles and seeds to the peak count, links and events. A link gives original and new IDs with intersection and union counts. An event gives two IDs, merged layer, layers missing at least one peak and results for each layer with separation. These results give exact cost, additions on a fewest-step path, smallest feasible whole patch (0 if none), number of shared regions, failure of the largest patch, possible locations, mandatory locations, selected additions and the signed sequence of regions visited. Grid indices are zero-based row-major within 512 by 512. Positive regions are shared foreground, negative regions are patches missing from the separate reference. Only the first fit has geographic refits.
