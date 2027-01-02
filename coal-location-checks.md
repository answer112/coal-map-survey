# Where additional supported changes occur

[Derived counts and scripts](./coal-location-checks.zip), 491,821 bytes, SHA-256 b6a2272900b109c94e7697d02ec75e6fcd11afb4dcddc215abe0cf3b33bcae2f. Based on predictions for [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No imagery, annotation rasters or fitted weights are included.

### Recompute from derived counts

Download and extract [inspection records](https://github.com/answer112/coal-map-survey/blob/be5419bd6bb2ab0e0a749d47e35a1ea6b3f1ea42/coal-chip-audit.md) to CHIP, [delivered queries](https://github.com/answer112/coal-map-survey/blob/ae0a818b0d196a0f76ada7cf47dd26b0d6701127/coal-clip-reader.md) to READER, [component and split events](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md) to COMPONENTS and the [initial readback records](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md) to QUERY. From the extracted directory here, use Python 3.10 or later and absolute paths for the four inputs.

    python -I -B results114.py . CHIP READER COMPONENTS QUERY new.json
    python -I -B -c "import json,pathlib as p; f=lambda name: json.loads(p.Path(name).read_text()); assert f('audit114.json')==f('new.json')"

Select main, held or both in audit114.json. The fields 1 and 2 identify the original and doubled visual scores with identical initial foreground. J denotes joint cleanup, X whole components with that fallback, and W clipped components with the same fallback. In all, matched, small and large, the first two counts are records and original opportunities of at least 64 cells. The next three entries give original sites retained, original sites kept intact and direct selections in J, X and W order. The four field gives the four within-row counts on the original maps, their union and the two delivered unions (X and W). The pairs count includes all peak co-memberships. At the pool level, pairs, groups and delete use only events with two peaks. Their entries are distinct pairs, events, strict match counts, signs and mean difference from single components and signs and mean difference from repeated initial masks. All pairs get equal weight in those means.

At scale 1 the winners rows are pool, tile, detection (one-based), box assignment or zero, prompt pair (zero-based lexicographic order), original area, X and W connected remainder areas, then statistics for newly supported pixels on that same pair within the original patch. Each pixel summary gives total cells, intersections with any annotation and with an unassigned annotation, initial error count, minimum distance to the tile edge, intersection with the assigned annotation and false positives. Empty sets have distance -1. In sites and intact use the first vector for pixel totals (ignore the sum of distances), the second for record counts with positive values and the last for edge contact. The two sets overlap.

Direct selection is a different query. In direct, a key starts with 1 for a passing record on that pair or 0 otherwise, followed by the degree of intersection with the assigned annotation. Values are records, records with initial errors, cells and error cells. The switch sequences J1 to W2 classify changes in merger partners with one or two merging sides. The per-tile stable flag also requires an eligible initial detection. The detail files supply the eight-layer agreement test alone for every possible exception. The aggregated J, X and W fields use this latter definition for Stable.

### Rebuild from the archived predictions

Use the directories and packages in the [component guide](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md) plus Rasterio. Supply original CWDset VAL and TRAIN annotation directories. Use one new output directory DEST for all three runs. Compare the six JSON outputs to their namesakes here as parsed objects. Timing logs are machine-specific. The small two-request test exercises the solver directly and only needs PAIRS, NumPy and SciPy.

    python -B locations114.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --gates CACHE/external.npz --scale 1 --jobs 6
    python -B locations114.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --gates CACHE/external.npz --scale 2 --jobs 6
    python -B detail114.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --gates CACHE/external.npz --scale 1 --added CHIP --jobs 6
    python -I -B propagate114.py PAIRS
