# Where to inspect a change in predicted connectivity

[Scripts, predicted coordinates and aggregates](./coal-inspection-blocks.zip), 86676 bytes. SHA-256 59724887f5103bc02722800198bd073e6dd75ca533d598b8844db4ab0291132e. Derived results using GaoFen-2 [CWDset](https://doi.org/10.5281/zenodo.22950251) from Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No original imagery, masks, training parameters or individual label grids are included.

### Recompute the inspection summaries

Extract [paired costs](https://github.com/answer112/coal-map-survey/blob/44f9527cce6915445e6c3e4d4752b4af07fddfa5/coal-replay-costs.md) to COST and run the following inside this archive with Python 3 and assertions enabled. The first command checks each hash and summary. The second prints the results.

```
python -I -B stats121.py COST results121.json
python -I -B stats121.py COST
```

For each side length and subset, units counts cases with an aligned square meeting every minimum set. Simple counts cases with an individually required pixel. Multi counts canonical solutions spanning more than one square. In each rule, pct gives the pair-weighted error fraction, any-error fraction, fraction meeting all minimum sets, false foreground and missed foreground in percent. Raw counts give distinct inspected locations (blocks), selections meeting all minimum sets (guaranteed), summed errors, selections with at least one error and identical selections to path. Each paired contrast gives three rows for error, any error and intersection with all solutions. Columns are the paired mean difference in percentage points, its omission range where available and counts of pairs favoring either rule.

Graph gives counts for the full and distance-class criteria, first cases, then qualifying squares summed over cases. Field 5 counts times when the selected square qualifies under the full criterion alone. The last three entries describe arbitrary complete 8 by 8 placements at any origin and are repeated for all side lengths. They count cases with any placement, cases with qualifying placements at all 64 grid phases and the total number of qualifying case-phase combinations.

### Rebuild from the detector scores and label files

Let FIT be [the path comparison archive](https://github.com/answer112/coal-map-survey/blob/52e31dd4dbdbc18a7e4a8c0f16923bde31cebb83/coal-path-baselines.md). The FIT guide specifies DATA, GEO, SHAPE, LIST, LOCAL and GRID. LABELS is the original labels directory with val and train subfolders. The first script uses no ground-truth masks to select a square. The second independently checks all answers via the tight arcs of the shortest path graph. The third reads labels only after selection. Use NumPy, SciPy and Rasterio. The destination fresh must have no prior outputs.

```
python -B select121.py DATA GEO SHAPE LIST LOCAL GRID FIT fresh --jobs 6
python -B cover121.py DATA GEO SHAPE LIST LOCAL GRID FIT fresh fresh --jobs 6
python -B score121.py DATA GEO LABELS fresh fresh
```

Compare all six new JSON files against the archive. Each block record is keyed by tile then endpoint IDs and two zero-based request positions. The entries for each side length are the eight choices in the order defined by methods in stats121.py, all squares meeting every minimum solution, squares containing a required pixel, and the number of squares visited by one solution's additions. Squares are numbered from zero in raster order. The sets records contain the graph and whole-class answers and the number of arbitrary origins and phases. The errors files contain the matching block hash and counts of false and missed foreground per inspected square. All counts refer to the initial visual foreground. They do not measure actual inspection time.
