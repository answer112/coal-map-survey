# Coal waste detections | Record geometry, spatial checks and additional descriptions

Start with **compare-regions.html** in an extracted local folder. It works offline. Choose C/D, pooled comparisons or an individual pair. Compare the seven policies including Raw / list and Region. Inspect a single record or restrict the count to nonisolated pixels or to the largest eight-connected patch. Merged or missing peaks contribute no record-specific differences. Rows labeled "Known pair" optimize the pixel total among two candidates, with no access to reference assignments. They need not optimize a threshold count. The viewer uses derived numerical results for the first seven pairs only.

For a byte check of the viewer with Node.js installed, run this in the extracted directory.

    node makeviewer65.js . compare-regions.html pairs63.json --check

## Recreate the tables

Use NumPy and SciPy. Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Extract [known pairs](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) into PAIRS. Use this directory for scripts. Use Python 3.13 with assertions on. Replace the capitalized names with paths. Choose a fresh path for OUTPUT. All commands below use public numerical products. No original imagery or neural inference is needed.

    python -B check65.py shape65.jsonl.gz DATA/blocks.json checked.json
    python -B shape65.py DATA LIST PAIRS OUTPUT --jobs 4
    python -B check65.py OUTPUT/shape65.jsonl.gz DATA/blocks.json OUTPUT/check65.json
    python -B merge65.py DATA LIST OUTPUT/merge65.json --jobs 4 --closure PAIRS/closure64.json --records PAIRS/records64.jsonl.gz
    python -B frozen65.py DATA LIST new65.npz OUTPUT/frozen65.json --jobs 4
    python -B timing65.py DATA LIST PAIRS/closure64.json OUTPUT/timing65.json

Compare decoded JSON and decompressed records. Timings will vary. Original durations in nanoseconds, preparation details, the fixed warmup and evaluation order are supplied in timing65.json. The independently switchable pixels and the rule for a known pair are those of the linked archives. The same assignment at the original 0.5 box IoU threshold is used for both requests. Rematching is a separate analysis.

* **check65.json** groups individual comparisons. For each threshold the triplet gives the comparator count, known-pair-only count and comparator-only count. Omission ranges are in percentage points across seven leave-one-group-out calculations. The group labels are stored integer IDs. Small and large use the original area of the assigned reference patch with a 15,625 pixel cutoff. The isolated subset has 243 validation tiles at positive distance from every other validation tile. It is a sensitivity analysis.
* **merge65.json** distinguishes occurrences and distinct peak sets in one component, within a tile. A repeated set does not create a new event. Zero, one and multiple count initially matched peaks in that set. The reference values are never inputs to the selection.
* **shape65.jsonl.gz** contains 19,194 peak and pair comparisons. The keys raw, direct, priority, strict, rawstrict, region and coal correspond to Window copy, Fallback, Overlay, Fixed list, Raw / list, Region and Known pair. Direct within each object counts the actual visible differences. See shape65.json for definitions.
* **frozen65.json** covers a replay of C/D and six new English and Chinese pairs. The indices 1 to 6 in this file refer only to phrases65.json, distinct from the indices in shape65.jsonl.gz. A change of language and tokenizer length can affect the output. The paired phrases are not independently validated translations. The same images have been used during development. No result estimates performance on new terrain.

## Optional encoding

For an optional rerun, follow the instructions for the training source kit ROOT in the records archive. Supply the original validation images and Qwen3-VL-4B-Instruct revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`, including CWDSET_ROOT and COAL_QWEN. Use the packaged fitted residual head. Do not refit any model.

    python -B encode65.py ROOT phrases65.json DATA --lock 086e343cad4c4277dd461b0a0e8820f73e848fbdb51479a35c8ad0a385f4d912

The file of phrases was fixed locally before the new encoding, after public release of the paired algorithm. This was not a prospective geographic validation. The supplied new65.npz contains only numerical residual grids and image identifiers. The input records and derived products are based on [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include model predictions, extracted components and aggregate comparisons. No original images, reference rasters, pretrained weights or full encoder checkpoints are included. See the records and geometry archives for provenance.


[Download coal-audit.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-audit.zip) (22,679,533 bytes)

SHA-256 of ZIP

    d4fac01865cd2853f77eea174347cc9d37de986dbb7bb532fa183c08192be662

Extract locally. The archive includes SHA256SUMS.txt.
