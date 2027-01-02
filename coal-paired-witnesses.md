# Reproduce the paired path and barrier experiments

[Download the checks](./coal-paired-witnesses.zip) (8,835,277 bytes). SHA-256 a50d93592a98ef89252861a91af68f21867448406c21cea1ad15625e54e94d3f.

This is the entry point for the six compatible archives. Derived scores, geometry and assignments are based on [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No original images, annotation rasters or weights are included here. The one-word experiment follows the [comparison plan](https://github.com/answer112/coal-map-survey/blob/e2bccb56e741f81418fe15a8a0644d51ab1d5e62/coal-paired-check-plan.md) recorded before response generation. The earlier second set of twelve was already available. The extra segment control, shared observations and timings of extremal searches are retrospective.

## Preparation

Download this archive and the five below. Extract the contents directly into a single folder and run all commands in that folder. No files need to be overwritten. The first five links are version pinned.

1. [coal-prompt-barriers.zip](https://github.com/answer112/coal-map-survey/blob/84c4f077da7d3b983e1450eb3df57942f679a967/coal-prompt-barriers.md)
2. [coal-prompt-followup.zip](https://github.com/answer112/coal-map-survey/blob/c76ef8fb953e2831a17a59dddb1d7a07b5ea6ae5/coal-prompt-followup.md)
3. [coal-barrier-audit.zip](https://github.com/answer112/coal-map-survey/blob/3a84651883ce6802d993e903bf6cda4f646df880/coal-barrier-audit.md)
4. [coal-barrier-evidence.zip](https://github.com/answer112/coal-map-survey/blob/f54b0fb2d078d08fa654db63e0961c254f0f5a18/coal-barrier-evidence.md)
5. [coal-peak-assignments.zip](https://github.com/answer112/coal-map-survey/blob/226662529f2f719ebb07cd3f7fcddb25c5f96107/coal-peak-assignments.md)
6. coal-paired-witnesses.zip, this package

Use Python 3.10 or later with NumPy, SciPy and Rasterio and leave assertions enabled. Use a single thread for numerical libraries. The first command is a quick offline check. The next commands reconstruct the signed thresholds, witnesses, full-map outcomes and partial-information results. None of these commands needs model execution. The analyses use the same two-dimensional arrays without access to private paths.

    python -B audit131.py
    python -B duo131.py .
    python -B control131.py .
    python -B shared131.py .
    python -B union131.py .
    python -B audit130.py
    python -B audit129.py
    python -B audit128.py
    python -B counts127.py .

For new timing runs, use a disposable extraction. Run python -B clocks131.py and python -B batch131.py to read the recorded timings. To time again, move the two timing JSON files out of the disposable directory and run each command with an extra dot as its last argument. Each program creates its output once. To reconstruct assignments and the readout constraints see guide_match131.md, guide_union131.md and guide_norm130.md. The reference records in the assignment archive are derived. Comparing the archived geometry to the original source requires separate access to CWDset.

## Reading the records

* duo131.json has pool, tile, peak IDs, annotation stratum, planning states, full outcomes, and six witness records. Six variants in order use Visual, Mean, and Token max, each first keeping just the sign-selected witness and then both. Each stores the signed bottleneck, number of cut pixels, number of tested path pixels, zero-based token indices including both endpoints, fast decisions, and decisions from arbitrary real completions. S indicates separation, M merger, X missing peak and ? unresolved. The first twelve entries refer to round two and the next twelve to the one-word experiment. The earlier Token max check had no witness for zero entry margin. The signed procedure uses a path in that case.
* switch131.json aggregates these decisions. Edge counts give cases, unique pairs, unique tiles, and numbers confirmed by each fast and extremal procedure at the destination prompt. The source state is measured on the full reference prediction. Counts under totals give summed token counts deduplicated per tile, number of tile requests with a fast deferral, fast statuses and extremal statuses. No annotation enters witness selection.
* control131.json reports a matched-budget alternative to the paired observation. It augments the sign-selected Mean indices with nearest token centers to the segment between peaks. Ties use raster order. It stores the new indices and the extremal decisions for the original observations, the augmented set, and both witnesses.
* shared131.json reuses the stencils of all endpoints in the specified panel plus the witnesses of pairs with both peaks present, within one tile and request. Method indices 0 through 5 use the order above. Batch 0 is round two and batch 1 is the one-word experiment. union131.py independently checks sharing for the single witnesses under several information sets.
* clocks131.json uses endpoints only, followed by the six variants in the order above on the one-word set. It includes common setup, endpoint setup, additional construction by method, seven timed passes after warm-up and the number of graph calls and affected maps. batch131.json separately compares endpoints, paired Mean and paired Mean with the two extremal masks before full fallback. Fields give pool, tile, offset 0 or 12, construction time, six passes after warm-up, and numbers of extremal pair checks and final rectangle labels. Setup is shared between the two workloads and included in each total. CPU seconds here concern computation after model execution.

## Earlier inference stages

Use the same source kit, heads, environment and directory conventions as in guide127.md and README-follow.md. Re-encoding requires the separately obtained original images, Qwen3-VL-4B-Instruct snapshot and the indicated dependencies. The script controlled131.py is byte identical to the version fixed in the plan. It asserts equality of two repeated planning grids on all tiles. RAW must be a fresh output directory. The aggregation command also works on existing archives and compares the stored scores.

    python -B controlled131.py SOURCEKIT . . GEO IMAGES . RAW
    python -B collect131.py . RAW

The new main-paired131.npz and held-paired131.npz contain tile IDs and twelve grids per tile in the order recorded in the comparison plan. The scripts do not fetch models or source data.
