# Tracing coal waste detections | Reference masks and repeated comparisons

The two compact per-record tables in this archive are enough to check how many original review windows contain a contiguous difference and how many detections retain one. The first seven pairs also include counts of intersection and union with the originally assigned reference component. The original image and label rasters are not included.

## Start with the numerical tables

Extract locally and run from that directory with Python 3.13. The first check uses only the standard library.

    python -B cross66.py . checked.json

Compare the parsed output to cross66.json. The analysis of 50 C/D windows with a difference component of at least 64 cells also lists the seven that do not pass under per-pair selection. A window may contain unrelated changes and may overlap a second window. It gives a ceiling for a record contained within it, not a count of annotated objects.

## Rerun from archived scores

Use NumPy and SciPy. Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Extract [known pairs](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) into PAIRS. Extract [record comparisons](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md) into AUDIT. Substitute the actual paths for capitalized names. Use fresh locations for results. Keep assertions enabled. Do not run the commands in the same directory as previously generated results.

    python -B utility66.py DATA LIST PAIRS AUDIT OUT --jobs 5
    python -B partners66.py DATA LIST PAIRS/closure64.json OUT/partners66.json --jobs 3
    python -B panel66.py DATA LIST PAIRS/closure64.json OUT/panel66.json --jobs 4

The following optional step requires Pillow and the original validation labels from CWDset, stored in LABELS as one .tif per image stem (labels/val). It reads the complete annotation and checks the areas and boxes of the reference components before evaluating overlaps. No raw RGB or model weights are required. All other measurements can be checked without the original labels.

    python -B reference66.py DATA LIST AUDIT LABELS OUT --jobs 3
    python -B cross66.py OUT OUT/cross66.json

Compare the decoded JSON and decompressed JSON lines. There are 35,646 peak-pair observations for utility and 8,456 initially matched peak-pair observations for the reference audit. Fields, denominators, coding and checks are specified in the notes of the output JSON files.

* utility66 records the largest patches, their directions, window ceilings, and maximum-count objectives with and without a pixel tie break. The first seven pairs are C/D followed by the six English pairs. The six bilingual pairs are indexed 7 through 12. The switch variables are computed without annotations.
* reference66 records intersection and union counts with the same assigned annotation, missing detections, original peak location, and the geometry of every merger among the first seven comparisons. No interpretation of unassigned records as ground truth is implied.
* partners66 compares C with each of twelve alternative English partners against the C/D result. Direct AP integration is computed with the same ranking and reference assignments for detection scoring as the original 101-point estimate. The reference assignments for individual record checks stay fixed.
* panel66 enumerates all 91 unordered pairs of the 14 English requests and calculates one common set of switches, one per detection. It checks the chosen components by relabeling each assembled prediction and comparing the summed pixel count with the product of foreground and background frequencies. The ordering is C, D, then the two columns of the six English pairs in row order. The stable region control switches an entire region at once under the same joint feasibility tests and objective. Independent pair optimization provides an upper bound within the same two candidates per record. The results are conditional on this vocabulary. The same tiles were used during rule development.

The experimental measurements derive from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes consist of fitted predictions, derived components and summary measurements. No pretrained weights, original images or label rasters are distributed here. See the records archive for the data and model provenance.


[Download coal-trace.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-trace.zip) (1,692,897 bytes)

SHA-256 of ZIP

    a59f98442396b0978ca6e5168217e5646c884c24ae665fe1364f14e8a1e36fae

Extract locally. The archive includes SHA256SUMS.txt.
