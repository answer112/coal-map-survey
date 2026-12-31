# Coal waste records | Shared edits, reference footprints and contacts

This archive tests how many original detections remain distinct, which edits are suppressed and where large changes occur. C and D come from different descriptions of coal waste. They may differ in scope. All checks reuse the same development imagery.

## Quick check with Python 3.10 or newer

Extract this archive only. No model, imagery or external Python package is needed for the following command. Run it with assertions enabled.

    python -B balance68.py

The script checks the transitions, recounts qualifying records and their largest patches from the record rows and compares sums over seven groups with the archived totals. The two final columns use the union of windows over initial matches, then over all detections. A positive balance means fewer binary errors over both predictions relative to two copies of the visual map. Initial matches are known only during evaluation. This arithmetic check uses stored measurements. The steps below reconstruct those measurements.

## Recompute the measurements

Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Extract [known pairs](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) into PAIRS. Extract [record comparisons](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md) into AUDIT. Extract [mask and vocabulary results](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md) into TRACE. Extract [scales and locations](https://github.com/answer112/coal-map-survey/blob/428dd060f2d68990820a6f7f5e8b81d25595c955/coal-scope.md) into SCOPE. LABELS is the original CWDset labels/val directory with one binary TIFF per tile. Put the directory names in the commands below. Use NumPy, SciPy and Pillow, and new output paths.

    python -B common68.py DATA LIST PAIRS SCOPE/base67.json LABELS new_common.json --jobs 3
    python -B patchlocation68.py DATA LIST AUDIT TRACE LABELS new_location.json
    python -B contact68.py DATA SCOPE new_contact.json

Compare the parsed JSON files with common68.json, patchlocation68.json and contact68.json. The third check needs just geometry56.npz in DATA, plus SCOPE, and does not read the original labels. To recompute inputs such as the proposed sources and the overlap tests, see the linked archives. The earlier detections, masks and source selections are held fixed.

The event log omits records that stay separate under both requests. Each window union counts a given image pixel once per pair. Individual record comparisons use the original assignments. These quantities can differ in overlapping windows. The contact analysis checks both the original pair and one fixed source per peak across the 14 descriptions. See the notes inside each JSON file for exact scopes and conventions.

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modifications include model-derived statistics, record identifiers and reference overlap counts. No source images, reference rasters or model checkpoints are included.


[Download coal-edits.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-edits.zip) (75,479 bytes)

SHA-256 of ZIP

    f1dbd194c9c6167bdaf82f03e0a85d865a6b8ff267ec6e176c77385edbafdb25

Extract locally. The archive includes SHA256SUMS.txt.
