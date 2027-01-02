# Connections in different fits, detours and annotation support

[Scripts, predicted inspection indices and aggregate counts](./coal-crossing-checks.zip), 280037 bytes. SHA-256 4dff63d782a4aa63a699e2bf9209a3da66821516f2660b941a980b010d9db0ff. Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No image or annotation tiles, parameter files or manuscript material are included.

### Table checks

Use Python 3.10 or later. FIT is the [three-fit predictions](https://github.com/answer112/coal-map-survey/blob/52e31dd4dbdbc18a7e4a8c0f16923bde31cebb83/coal-path-baselines.md) and COST the [assignment strata](https://github.com/answer112/coal-map-survey/blob/44f9527cce6915445e6c3e4d4752b4af07fddfa5/coal-replay-costs.md). Extract each separately. Run from this folder with assertions enabled.

```
python -I -B stats122.py FIT COST results122.json
python -I -B stats122.py FIT COST
```

The first command verifies every summary. The second prints them. Group 56 pools the original Main and Held results. Groups 29 and 47 are separately fitted visual detectors on Main only. Each side length is indexed by pixels.

For each selector the pair and tile arrays give percentages for meeting all minima, initial errors, presence of any initial error, meeting every path needing at most one more addition and meeting every path needing at most two more additions. The denominators for these percentages are pairs or tiles after first averaging queries within each unit. The onCandidates and onPath arrays give the number of contributing pairs, then mean percentages for annotated foreground, initial disagreement, all background and all foreground, conditional on nonempty intersections. In totals, three successive groups refer to the whole block, possible additions and the chosen minimum solution's additions. Each group gives pixel count, annotated foreground count and initial errors. The changed field is the number of different choices from Common. The one and two fields count queries with shortest bypass requiring exactly one and two additional pixels respectively. The disconnected field counts impossible bypasses. Contrast rows give changes for coverage, error fraction and coverage at one and two further additions. Entries give the pair-mean change and numbers of pairs with positive and negative changes, then the range after spatial omissions where applicable.

The links rows identify the fit, tile, original pair, request indices, both chosen Common blocks and displacement in pixels. The truth summary gives counts and then pair-weighted percentages for the minimum and maximum annotated fractions across optimal choices, the annotated fraction among possible, selected and all missing locations, then initial discrepancies among possible and selected locations.

### Rebuild from archived fields

The FIT guide lists DATA, GEO, SHAPE, LIST, LOCAL and GRID. ORIGINAL is the [frozen inspection study](https://github.com/answer112/coal-map-survey/blob/aecdda2f6ccf505fd64a30567a73469ac0754aa5/coal-inspection-blocks.md). LABELS is the original directory of train and val reference files. Use NumPy, SciPy and Rasterio. Start with a fresh output directory.

```
python -B avoid122.py DATA GEO SHAPE LIST LOCAL GRID FIT ORIGINAL fresh --jobs 6
python -B score122.py DATA GEO SHAPE FIT ORIGINAL LABELS fresh
python -B check122.py DATA GEO SHAPE LIST LOCAL GRID FIT LABELS fresh --jobs 6
```

Compare the six JSON outputs to the archive. The avoid files list group, ordered events and decisions by block side. Each decision stores the choices in stats122.py order, whole-class blocks and extra additions after exclusion of each block on the reference solution. A value of -1 denotes disconnection. A zero denotes a bypass at the same cost. The assess files store the hash of the decision file and the tile summaries by event. The truth files give event keys followed by the original cost, least and most annotated additions at that cost, minimum cost restricted to annotated foreground (-1 if impossible), missing pixels and annotated missing pixels. These are diagnostics of the recorded predictions.

An optional run of avoid122.py replacing --jobs 6 with --timing measures original individual queries serially, writes clock122.json and prints quartiles and the 95th percentile. Columns in the file give nanoseconds for graph and distance preparation, candidate counting, the class shortcut and all-path exclusion with detour selection on the eight-pixel grid. Timing excludes model inference, disk access, label checks, block uncertainty precomputation and common path inputs. The archived times are descriptive and will vary on another machine.
