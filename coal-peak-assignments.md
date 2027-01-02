# Checking connections and matched deposits over all eligible peak pairs

[Download the checks](./coal-peak-assignments.zip) (274,854 bytes). SHA-256 3271d2a65ae0adc61e004399b4b0bedbde75094a1f14658771ae5867a281a6ac.

This independent extension uses derived outputs on [CWDset by Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It contains analysis code, summaries, derived grid indices and assignment results. There are no source images, reference rasters, weight vectors or fitted networks. These analyses were undertaken after evaluation of both rounds.

## Reproduce the analysis

Extract this and the four archives below together into an empty directory. Use Python 3.10 or later with NumPy, SciPy and Rasterio. Leave assertions enabled. To limit differences across machines use one numerical thread. Run all commands inside that directory.

1. [First grids and planning data](https://github.com/answer112/coal-map-survey/blob/84c4f077da7d3b983e1450eb3df57942f679a967/coal-prompt-barriers.md)
2. [Follow-up](https://github.com/answer112/coal-map-survey/blob/c76ef8fb953e2831a17a59dddb1d7a07b5ea6ae5/coal-prompt-followup.md)
3. [Priority and timing](https://github.com/answer112/coal-map-survey/blob/3a84651883ce6802d993e903bf6cda4f646df880/coal-barrier-audit.md)
4. [Partial grids and all tile responses](https://github.com/answer112/coal-map-survey/blob/f54b0fb2d078d08fa654db63e0961c254f0f5a18/coal-barrier-evidence.md)

The first command checks the numerical records including assignments, compares the two-sided observations in the 508 and 849 sets, and reconstructs the examples that restrict possible outputs by their moments. The next four commands display counts. The final three reconstruct records from the response grids.

    python -B audit130.py
    python -B signed130.py
    python -B atlas130.py
    python -B uses130.py
    python -B both130.py .
    python -B signed130.py .
    python -B atlas130.py verify
    python -B envelope130.py .

See guide_match130.md for scale comparisons and reconstruction of assignment records, and guide_norm130.md for head bounds and the construction of opposite outcomes. Rerunning the latter proof uses fitted intercepts and sums of absolute coefficients, without reading the fitted models.

## Output conventions

* signed130.json starts with pool, tile, peak IDs, annotation stratum, eight planning outcomes and twelve second-round outcomes. Each method then records direction, signed margin, number of pixels checked beyond the peaks, sorted zero-based token indices including the endpoint stencils and the decision string. The order is Visual, Single, Mean, Token max and Plain. A path is used when the field already joins the forced terminals. Plain uses a shortest path or the trimmed zero-increment boundary. The other methods use the largest bottleneck value before selecting a shortest path or a separating boundary. X denotes a missing peak, S separation, M merger and ? an unresolved case. All predictions are checked against independently computed labels and the archived outcome record.
* atlas130.json adds the token indices for the full changeable band in the relevant component, the endpoint indices, and the two-sided decisions in the same method order followed by Endpoints. The band includes pixels with visual logits in [-1,1) in the relevant connected component. Unrestricted real completions are allowed. Each search starts from the known endpoint and witness values. Confirmed cases from the fast stage can be retained by monotonicity.
* envelope130.json is restricted to the 508 candidates. It uses both sets of twelve requests. After the two peak IDs come method index, read count, truth, unrestricted completion result, a common radius bound, and the conditional projected bound. Here the method indices are Endpoints (0), Line (1), Visual (2), Plain (3), Mean (4), and the original one-sided Token max barrier (5). The total-sum tolerance is 1e-5. The signed extension of Token max replaces the empty set on already joined upper maps by a path. It therefore uses different token sets from index 5.
* uses130.json gives counts of confirmed pair mergers, affected maps, losses on these maps, losses at participating peaks, distinct lost labels at those peaks, distinct tiles with those losses, maps with an open case, maps still open without a confirmed merger and gains on the affected maps. Direct uses all full outcomes. Methods using only positive confirmations omit unresolved events until a full search. A loss at a peak means that its initially assigned reference disappears from the matching. It need not contain the peak.
* cross130.json stratifies distinct-deposit pairs by zero, one or two correct initial assignments under the peaks. The last array gives merged maps, merged tiles, initial peak matches on merged maps, losses among those, unique lost labels, tiles with such losses, maps with such losses, initial peak matches on separated maps and losses among the latter. References are distinct within a map. A map may contain more than one type of event. both130.json follows the same 24 pairs with two correct assignments at each scale, indexed by amplitude then pair. The last field gives each request's outcome and lost references. These groups use labels retrospectively.
