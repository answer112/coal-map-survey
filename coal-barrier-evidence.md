# From sparse observations to complete detection assignments

[Download the checks](./coal-barrier-evidence.zip) (3,877,783 bytes). SHA-256 0cc2c0b4b51efcd556df3fbe398dd8359d1c6dabc77df5cb525465ab418592f4.

This archive adds retrospective tests on predictions derived from [CWDset by Dou et al.](https://doi.org/10.5281/zenodo.22950251) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). It includes code, derived score grids, component geometries, assignment records and numerical checks. It contains no source rasters or model parameters.

Extract this archive, [planning and first round](https://github.com/answer112/coal-map-survey/blob/84c4f077da7d3b983e1450eb3df57942f679a967/coal-prompt-barriers.md), [second round](https://github.com/answer112/coal-map-survey/blob/c76ef8fb953e2831a17a59dddb1d7a07b5ea6ae5/coal-prompt-followup.md) and [priority and timing](https://github.com/answer112/coal-map-survey/blob/3a84651883ce6802d993e903bf6cda4f646df880/coal-barrier-audit.md) into one directory. Run from that directory using Python 3.10 or later with NumPy, SciPy and Rasterio. Leave assertions enabled. Keep numerical libraries single threaded when timing. The first command is the short check.

    python -B audit129.py
    python -B stats129.py
    python -B plain129.py
    python -B partial129.py .
    python -B support129.py
    python -B links129.py . links129.json
    python -B scale129.py .

The audit joins the three barrier and completion records to the existing pair decisions and rebuilds the assignment and amplitude summaries. To reconstruct the two-sided tests from scores run the next two commands. The first tests sparse interpolation and explicitly fills the unread grid in both directions. The second uses independent support masks and compares five choices of observed tokens. For a new timing measurement run the last command in a disposable copy, since it replaces plain129.json. It also recomputes every simple and optimized barrier and checks the direct search against the archived decisions.

    python -B partial129.py . verify
    python -B support129.py .
    python -B plain129.py .

## Records

* plain129.json stores batches by pool and tile. Each pair has two one-based IDs, an outcome string and three entries in order of plain mean boundary, optimized mean boundary, and Token max with a switch to Mean at zero margin. Each entry records pixels, distinct tokens excluding the terminal check, minimum entry cost in the mean field, and pass bits. Only count passes where both peaks are present. Timing vectors use the same order preceded by endpoint screening alone. Setup contains the shared rectangle and endpoint times then the three additional construction times. Each batch contains query times in seconds, counts of labeled rectangles and indicators summed over requests that a tile needed labeling. Timing is hardware dependent.
* partial129.json stores pool, tile, peak IDs, reference class, number of observed tokens including terminals, actual outcome, fast pass bit and partial information outcome over 24 additional descriptions. X indicates a missing terminal, S separation, M merger and ? both outcomes possible over real completions.
* support129.json stores pool, tile, peak IDs, class, truth and five pairs of size and status string. All sets include the terminal stencils. In order these add nothing, tokens nearest the segment to match the optimized mean budget, Visual, the plain boundary, or optimized Mean. For both this and the timing record the order is first twelve descriptions, forty development controls and second twelve descriptions. The summaries report the second twelve before controls. Sets are deduplicated within each peak pair only.
* See guide_links129.md for reference transitions and path fragility, guide_scale129.md for extra grids, cap changes and numerical checks, and guide_match129.md for whole-tile box matching. The independent check of assignments from geometry requires separately obtained CWDset labels. Recomputing confidence values also requires the full detector logits. The released compact logits are sufficient for connectivity.
