# Score records for checking changes in predicted connectivity

[Download the checks](./coal-score-records.zip) (309,903 bytes). SHA-256 1f2f169f36154a16d1757cd89a1383b76bca8852bda626854c2fd9c5ef93a51a.

This archive contains derived numerical records and verification code for GaoFen-2 coal waste detections. The [six earlier archives and setup instructions](https://github.com/answer112/coal-map-survey/blob/28a28b5e15f4b62ae9982844d6277258cb17f435/coal-paired-witnesses.md) provide inputs for the analyses below. The data are derived from [CWDset by Dou et al.](https://doi.org/10.5281/zenodo.22950251), CC BY 4.0. We processed visual maps, evaluated model predictions and derived decision, access and assignment records. No original imagery, label rasters, detector weights or language model weights are included.

## Quick checks with this archive alone

Extract it into an empty directory, keep assertions on and run the following command with Python 3.10 or newer.

    python -B audit132.py

Each line reports the number of eligible destinations, the direct decisions with both Mean witnesses, readings for both sets, readings after inspecting the crossing, number of decisions determined by the endpoint stencils, readings using adaptive probes, minimum readings after seeing the full prediction, and count attaining the minimum. The counts charge separate pairs separately. The state lines include sources and edits with a missing source, provided that the destination is present. The edit lines require two present peaks at both ends. The source is known separately.

## Check destination states without loading their full grids

Use packets132.py, the three .bin files and only geometry56.npz and geo69.npz from the [original sparse archive](https://github.com/answer112/coal-map-survey/blob/84c4f077da7d3b983e1450eb3df57942f679a967/coal-prompt-barriers.md). If those two geometry files are in GEOMETRY, run

    python -B packets132.py GEOMETRY

Each file contains 218 destination records. Each starts with little-endian <BHHHBBH (pool 0 Main or 1 Held, tile, two one-based peak IDs, zero-based request index among 24, prediction 1 joined or 0 separate, number of scores). Each observed value takes <Bd (one-byte token ID in row-major order, binary64 value). The verifier sums the four interpolation contributions, checks both endpoints and tests the extreme adverse to the supplied outcome. It needs neither the readout nor another destination score. Only the decision is tested. The script does not authenticate the record or establish the original outcome before the edit. The selected examples were identified from complete maps.

## Rebuild after extracting all seven archives together

Use the same environment as guide131.md, one thread per numerical library. These commands check the aggregate tables and regenerate the numerical comparisons. Run from the extracted directory.

    python -B audit131.py
    python -B strata132.py .
    python -B objects132.py .
    python -B sequential132.py .
    python -B minimum132.py .
    python -B adaptive132.py .
    python -B wide132.py . 1
    python -B encode132.py .
    python -B packets132.py .
    python -B audit132.py

The last argument of wide132.py is the process count. Use 4 to reproduce parallel processing of disjoint cases. The wide comparison verifies 18,461 target outcomes and reverses the terminals as an additional minimum-cost check on the 218 changes. For the optional timings run python -B times132.py . on an otherwise idle machine. These measurements use a separate individual query for each edit and already constructed rectangles. The published four rows are one warm-up and three passes. The columns are direct labeling, adaptive Mean probes, verification using the optimal set, verification using both stored sets, and full labeling plus exact minimum extraction. Verification uses up to two extremal maps and does not include file I/O. The costs depend on hardware and software.

For the original history and object analyses see guide_strata132.md and guide_objects132.md. The earlier script duo131.py produces the comparison by field and check type. Indices 0 through 5 denote one and both for Visual, Mean and Token max in succession. For the original candidates see compare127.py and support129.py. The two planning and controlled response protocols are documented separately. The sequential reading, exact size calculation, adaptive probe and retrospective strata were developed after inspecting those predictions.

## Columns and reproducibility

actions132.csv gives every pair, request, history, source-to-destination code, actual state, selected side, direct decision, outcome of two extremal searches on that side and outcome after any top-up. A dash denotes a source description within a controlled triplet. The last six columns are numbers of unique observations at the endpoints, for the sign-selected set, for both, following a crossing, after topping up only when the extremes still disagree, and after topping up on any direct deferral. The accompanying JSON includes tile unions accounting for missing endpoints. wide132.json columns are pool, tile, peak IDs, request, edit, state, endpoint count, adaptive count, minimum count, and number of rounds including the first endpoint test. Requests 0–11 are round two and 12–23 the controlled triplets. minimum132.json gives the exact minimum ID sets, adaptive132.json the matched comparisons on 218 edits. All minima assume that every endpoint interpolation neighbor must be retained and unread scores can be arbitrary real values.
