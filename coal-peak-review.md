# Merger retrieval and ceilings for unedited components

[Counts and source](./coal-peak-review.zip), SHA-256 c12f273f3d2d1abe1e65eacaf3757312916ee60df7f518df192979f057e87acc.

Unpack [links](https://github.com/answer112/coal-map-survey/blob/0520fe176580191c9dd26dc47684adc2881059fd/coal-link-breaks.md), [choices](https://github.com/answer112/coal-map-survey/blob/4784724604f2533fc45da2cd7f0b618b854ba885/coal-stack-choice.md), [geometry checks](https://github.com/answer112/coal-map-survey/blob/25dd90859ae14bffd8303560b490b1cec05749ce/coal-bounds.md) and [initial queries](https://github.com/answer112/coal-map-survey/blob/5de4a70dc7a4a4cdfff737a168a5e92d973d38fd/coal-inventory-cost.md) into four directories. Run with standard Python from this extracted archive, replacing the directory arguments with their absolute paths.

    python -I -B summary110.py LINKS CHOICES GEOMETRY QUERIES check.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert f('check.json')==f('results110.json')"

The four inputs supply the earlier record tables only. Orders put indicated flags first with decreasing initial score and ascending tile and component as tie breakers. The pair counts refer to distinct pairs exposed by either endpoint. The three cost limits are the record count, distinct contact count, and total pair occurrences of the original Contact prefix.

Each order row lists the number of records, contacts, occurrences, mergers with both boxes assigned, mergers with different positive labels at the two peaks, identical positive labels, at least one background peak, contacts never merging, tiles with different positive labels reached, different positive pairs merging under every request, and different positive pairs with both boxes assigned.

Each bounds row lists number of records and number passing mask links with peak ownership, box links and exact containment. Triples give the supported total, sites and intact sites in this order for Full, upper bound with static fallback, upper bound with Joint fallback, actual Joint, Whole and Fusion. A site must meet the threshold in the largest original patch on the original pair. Thresholds of 16 and 64 use the same underlying records. The ceilings ignore local label constraints and interrecord conflicts. They are upper bounds on all feasible choices from those inputs, not measured runs of an algorithm. No image, weight or reference masks are required.

