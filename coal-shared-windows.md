# Reusing one local observation across text-conditioned maps

[Code and per-query data](./coal-shared-windows.zip), 1238033 bytes, SHA-256 6c676ba2573d63f41ba220d4258d16189ed600f7492441b9c384a7fd50cbeb30. Derived from [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The zip contains numerical outcomes, choices, eligible locations and code. No source imagery, reference masks or model parameters are included.

### Verify the comparisons

In an empty extraction directory, with Python 3.10 or newer and assertions enabled, run

    python -B start125.py

The command uses only the standard library to verify results125.json and refits125.json from the per-query records. The checks of shared and differing foreground in shared125.json additionally require [the prediction masks](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md), the original reference and the preceding two archives. See guide_shared125.md for an independent exhaustive search over 8 by 8 windows.

### Read the results

In results125.json use the side length (4, 8 or 16) followed by Diff for peaks on different annotation components. Other strata are Same, BG, all, main and held (pools of Diff), matched (Diff with separate assigned boxes), eight and other (Diff by recurrence). For the separate layer analyses Depth, Count and Centered locate a square afresh on each joined layer. For a single shared square Minimum denotes Maximin, Total the eligible negative count summed across requests, and First D, First N and First C use the first joined layer in request order to select the Depth, count or centered location for all joined layers.

Cut, certificate, survives1, survives2, band and each of the three depths vectors list occurrence count, percentage with equal weights for pairs after averaging their joined layers, number of pairs with any success and number with all joined layers successful. Depths tests d greater than zero, one or two. Union counts pairs passing the common exception bound. Windows sums distinct locations within each pair. Unique also removes duplicates across pairs on the same tile. First is the success count on the first joined request. LimitLayer takes the best location separately per layer. LimitShared takes the highest number of successes from one location for the entire pair, both with reference access. Neither is a deployable selection rule.

Budget is keyed by pool, method and pixel budget. Entries give windows charged, occurrences reached, unavailable choices, unresolved occurrences, distinct endpoints, distinct background endpoints, distinct pairs on different annotations reached, and those with any or all layers cut. The large cap 1000000 gives the complete queue. The compare rows give pool, tile, peak IDs, number of layers, minimum depths over those layers, cut totals and the reference maximum with one shared square. Method positions follow the order listed above.

In refits125.json comparison entries give pairs attaining the upper bound from separate layer choices, summed shortfall, pairs attaining every individual layer optimum, pairs attaining the same reference ceiling jointly and separately, and the win/tie/loss counts of Maximin against that rule on number of cuts. These statistics concern the distinct-annotation cases, except the all key which includes all endpoint types. Main and Held are also supplied separately for fit 56 at side eight.

### Rebuild from archived input maps

See the [original window study](https://github.com/answer112/coal-map-survey/blob/81ead04e823c570c2779f9d335677805185cf139/coal-bridge-audit.md) for DATA, GEO, SHAPE, LIST, LOCAL, GRID, FIT and LABELS. SOURCE is that extracted archive. The [preceding evidence archive](https://github.com/answer112/coal-map-survey/blob/4b6e69ed8e1760cba71741181a724ef2b2dfcb33/coal-window-evidence.md) supplies the unmodified cert-main, cert-held, order124 and strata123 files. With NumPy, SciPy and Rasterio installed use a fresh output directory.

    python -B sizes125.py DATA GEO SHAPE LIST LOCAL GRID FIT SOURCE fresh --jobs 5
    python -B verify125.py DATA GEO SHAPE LIST LOCAL GRID FIT SOURCE fresh LABELS fresh --jobs 5
    python -I -B stats125.py fresh . check.json

Compare the last output to results125.json. Repeat both of the first two commands with --seed 29 and --seed 47 for the additional Main fits. For --seed vit use the freshvit folder described in the original window study. Copy bridge123.py and reject123.py from SOURCE into freshvit. Use freshvit as SOURCE and freshvit/model as DATA and FIT. Use the same output folder fresh to collect all the runs. Then run

    python -B refits125.py fresh . checkrefit.json

Compare with refits125.json. Each sizes row lists side, two one-based peak numbers, five shared choices, and per-layer details. Each of these has a zero-based layer index, three separate choices, the full eligible list and pairs of depth and negative count for all eight placements (zero scores outside the eligible set). Each verify row lists side, both peaks, category, background flags, reference maximum count for the pair, union exception counts and individual checks. In a check the values are layer index, number of successful squares, and results by square giving depth, exceptions, observed reversal cost, and reversal cost under two-pixel boundary exclusion. Squares use 512 times the top row plus the left column. The source and output are on a 512 by 512 grid with zero-based coordinates. Missing choices use -1. The primary run verifies the earlier full 8 by 8 eligibility lists, three chosen positions and counts of reference successes. All sizes use complete windows and keep both peaks.
