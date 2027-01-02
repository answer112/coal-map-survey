# Inspections and threshold checks for coal waste predictions

[Derived observations and two scripts](./coal-chip-audit.zip), 154,912 bytes, SHA-256 b93a391955cab176495c2fcd17508c3d84f899908ae4c4ffa20e180eb21396d7. The source data are [CWDset](https://doi.org/10.5281/zenodo.22950251), Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The files contain choices, counts and pixel totals calculated on model predictions. The original bands, annotated rasters and weights are excluded.

### Read the archive

In audit113.json select main or held, then chips. X means Raw/J and W means Clip. V is visual uncertainty, R raw disagreement and J Joint. In each all, common or short row the entries are number of inspections, initial false-positive and false-negative pixels, and number of locations different from V on those same tiles. The previous field uses the earlier six-method intersection. The common set adds X and W. The short lists select eligible tiles independently by each method's score, descending, then numeric tile ID. All counts exclude an empty inspection. An abstention contributes zero inspected pixels. K is 59 for main and 31 for held. The field versus_whole compares the locations with the tile-level choice on common tiles only.

Under records, full, lower and delete give counts at 64 cells, at 16 cells and at 64 cells after dropping each group. Each vector contains the number of records and original sites, then four values per method in the order J, X, W. The four values give Site, Intact, Direct and total supported pixel-pair differences. The restricted groups keep the original high-scoring records (at least 0.90). Original uses the old processing, fixed rebuilds the maps and locks the old queries, reselect also chooses a new raw query. For the pooled results go directly to both.

In direct, swap and cross start with the number of assigned reader choices and the number with descriptions from different rows. Triplets for coal, road, book substitutions count area at least 64, IoU at least half and both. Cross excludes same-row pairs. The difficult examples give the tile group, tile, detection index, selected area, intersection with the assigned annotation, record check and initial errors. None of these measurements establishes what an interpreter would decide.

### Recompute

Extract [earlier inspections](https://github.com/answer112/coal-map-survey/blob/5de4a70dc7a4a4cdfff737a168a5e92d973d38fd/coal-inventory-cost.md) to COST, [original queries](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md) to QUERY, [component selections](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md) to COMPONENTS, [reader outputs](https://github.com/answer112/coal-map-survey/blob/ae0a818b0d196a0f76ada7cf47dd26b0d6701127/coal-clip-reader.md) to READER, [earlier chip scores](https://github.com/answer112/coal-map-survey/blob/944fd4c0787c5b8fdef36283b1f4de917f380118/coal-inspections.md) to OLDER and [word controls](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md) to WORDS. Run the following in this extracted folder with absolute paths and standard Python 3.10 or newer.

    python -I -B audit113.py . COST QUERY COMPONENTS READER OLDER WORDS again.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert f('again.json')==f('audit113.json')"

To reconstruct the per-tile inputs, use the software and folders in the [component guide](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md). Supply the original VAL and TRAIN label directories for evaluation and a new DEST. Compare check-main.json and check-held.json as parsed objects.

    python -B compare113.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --gates CACHE/external.npz --jobs 6

In each file chips lists the chip identifier in row-major order, maximum score and the two error counts. Ignore the coordinates and errors at a nonpositive maximum. Each detection row gives annotation ID, eligibility at 0.90, original pair, original area, patch edge distance and the J, X, W results. If retained, the next fields give the new raw pair and area, followed by the rebuilt results against original and new queries. Each method reports support, largest connected remainder, all remaining cells, direct area and pair, different-row indicator, alternate coal area and intersection.
