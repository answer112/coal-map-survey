# Comparing prompt-conditioned maps of coal waste

[Download the GeoTIFFs, original model predictions and offline reader](./coal-map-readback.zip). SHA-256 6c4e6addcf247daac127bd153361db9f43211e75cebe65cec1ad15fc0d530a29. The archive contains 1,346 per-tile packs. Identical Joint and Whole stacks share a single set of GeoTIFFs when Whole selects Joint.

These are research predictions on the CWDset grid. Each detection is a provisional identifier, not a verified deposit. Do not use the outputs for an inventory of active mining, enforcement or area estimation.

Dou Z, Zhao Y, Ren H, Zhang L, Zhang X, Sun Y. [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We used the grid, tile identifiers and imagery to produce new model predictions. The source data authors do not endorse the predictions. This archive contains only derived masks, georeferencing, peak indices and code. Original image bands, reference rasters and model weights are not included.

## Inspect a detection offline

Extract the outer archive. Keep the per-tile ZIP files as they are. Use Python with NumPy, SciPy and Rasterio installed. Run from the extraction directory.

    python -B read_maps.py . --tile held/1650 --record 3
    python -B read_maps.py . --tile main/1039 --record 2
    python -B read_maps.py . --jobs 4

The first command identifies 5 as a merger partner on 2L and no partner on 4R. The largest original supported patch is 105 cells on that pair. Its largest connected remainder has 72 cells under either output. A null partner entry means the original peak was missing. An empty list means the original component held one peak.

The last command checks the whole archive. The columns give tiles, detections, merged pairs, original sites of at least 64 connected cells, then supported pixel-pair count, sites retaining at least 64 cells and intact sites for Joint and Whole. These are separate pools on overlapping imagery. Do not infer independent regional accuracy or a count of distinct physical deposits.

    main   911   2742   222   406   2622230   290   34   2740574   337   223
    held   435   1344   119   233   1418023   148   17   1482365   179   107

The reader uses no detector, annotation or original source code. Each query takes the largest original connected component supported by one peak on one prompt pair. Ties use increasing pair order and then raster order. Count the largest connected piece still supported on those same cells for that pair. Eight-neighbor connectivity is used throughout.

## Inspect in a GIS

For display extract one inner ZIP. Keep the native grid, original codes and nearest-neighbor resampling. There are eight single-band unsigned byte GeoTIFFs for Joint. If the tile-level choice uses Joint, the same files serve as Whole. Otherwise there are eight further layers. The index file identifies the choice. Use [the decoding guide](https://github.com/answer112/coal-map-survey/blob/0e104e0718716ecddf72f13ba5008e19a04f5b0d/coal-raster-ids.md) to interpret the codes. At pixels in a delivered footprint the remainder after division by 20 gives the detection identifier. Equal quotients of at least three identify a merger within one layer. For detection i, a supported difference between two layers has code i in one and zero in the other. Layer zero values are background. This test alone cannot confirm whether the peak lies on a genuine deposit.

- 1L coal mine waste heaps
- 1R piles of coal extraction waste
- 2L a spoil tip at a coal mine
- 2R a heap of spoil from coal mining
- 3L waste dumps left by coal mining
- 3R deposits of waste from coal mines
- 4L the coal mine refuse pile
- 4R a mound of colliery waste

The predictions.bin file contains nine 512 by 512 one-bit planes, packed most significant bit first in row-major order. Plane zero is the visual detector. The other eight are unrestricted prompt predictions in the order above. Peak coordinates in index.json are zero-based row, column. These fields allow recomputing the single-peak condition and the path in the intersection of the original and delivered foreground. They are unnecessary for reading the codes. SHA256SUMS lists the file digests.

## Generating from the saved model outputs

Follow the directory setup in the [original patch instructions](https://github.com/answer112/coal-map-survey/blob/c6ac7d5775d0a7db8525c610c70b96b77189df6e/coal-patch-retention.md) through creation of CACHE. Also unpack [CHOICES](https://github.com/answer112/coal-map-survey/blob/4784724604f2533fc45da2cd7f0b618b854ba885/coal-stack-choice.md) and [QUERY](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md). Use a new DEST and absolute paths.

    python -B export_maps.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN CHOICES QUERY DEST --gates CACHE/external.npz --jobs 4
    python -B read_maps.py DEST --jobs 4

The exporter reproduces the archived choices and encodes the original merger groups and paths. It checks the stored support totals and partner lists. To regenerate choices themselves see CHOICES. Compare the decoded arrays and summary counts. Container timestamps and compression may differ.

