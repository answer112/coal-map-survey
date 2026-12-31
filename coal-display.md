# Coal waste detection | Viewing changes at a fixed detection

Open **coal-windows.html** locally in a browser. This offline illustration shows three selected examples from CWDset. The viewer uses derived masks, peaks and relative boxes. It makes no network requests. Image 1229 illustrates an overlap close to the decision threshold. Examples illustrate the mechanism and do not estimate its frequency.

## Reproduction

Use Python 3.11 or later with NumPy and SciPy. Extract the [records archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Place replay.py and geometry56.npz from the [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) in DATA. Extract this package in a separate directory. Run the commands below from that directory, using the combined input path in place of DATA. Keep assertions enabled. Choose output names that do not yet exist.

    python refresh60.py DATA fresh-refresh.json --jobs 3
    python worklist60.py DATA fresh-worklist.json --band band59.npz --jobs 2
    python visible60.py DATA fresh-visible.json --band band59.npz --jobs 4
    python window_view60.py DATA fresh-viewer

Compare JSON objects with refresh60.json, worklist60.json and visible60.json, respectively. Compressed sizes can vary with the zlib version. Compare the resulting HTML with coal-windows.html. The optional local image feature of the viewer builder is unnecessary for this replay.

The first check reconstructs individual peak components from the two endpoint masks and compares bit streams. The second varies the minimum component area required to place a detection on the protected list. The third counts each proposed change once per tile and request inside or outside the union of planned windows. The four programs reuse previously calculated scores for the same 911 validation images. These analyses followed evaluation of the detector. The threshold band is the same as in the [interval analysis](https://github.com/answer112/coal-map-survey/blob/41d77a24af9c915b606e1104bc43383f9d002516/coal-windows.md). A stable record can lose overlap with its reference, and a retained edit can introduce an error.

Derived from Dou et al., [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data were converted into masks, boxes, score differences and aggregate counts. No source imagery or model weights are included.


[Download coal-display.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-display.zip) (2,364,541 bytes)

SHA-256 of ZIP

    1dd749947945f9b820e48d587b8eb72518e0ab34e62bdbf6e8802c3da72dacf6

Extract locally. The archive includes SHA256SUMS.txt.
