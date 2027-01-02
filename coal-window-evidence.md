# Evidence from a fixed inspection window

[Download code and derived observations](./coal-window-evidence.zip) (310919 bytes), SHA-256 08c5f5f70911f0fe449015d265f6fbc0a1032b485b9dafbae87570a37b3edd33. Derived from [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This package omits raw images, reference rasters and model parameters. Each check applies to one version of a prediction.

### Quick verification

Extract to a new directory and run there using Python 3.10 or newer with assertions enabled. No additional downloads are needed.

    python -B start124.py

This recomputes results124.json including the inspection orders' yield and fourstats124.json from query records. It does not rebuild model predictions or geographic groups. The three numbers in each bound or cut array give the number of occurrences, number of peak pairs with any success, and percentage giving each peak pair equal weight after averaging its layers. Positive counts cases with a certificate and depth at least two. Exceptions counts certificates with at least one negative pixel retained. Survive1 and survive2 require at least two and three observed background pixels, respectively, on every path. Tight counts positive lower bounds equal to the measured reversal cost. Each list runs from zero through two pixels of boundary exclusion. Depth bins are no window, zero, one and two or more. Margin bins are negative, zero, one and greater than one, excluding absent locations. Disagree lists the pair and number of occurrences followed by the certificate and actual disconnection counts in order Depth, Negative count, Centered.

In the cert files select fit, tile and row. Rows start with the one-based peak numbers and zero-based request index. The next fields give endpoint class, two background flags, window IDs in the order Depth, Negative count, Centered, Threshold, Corrected score, then results by window. IDs are 512 times the top row plus the left column (zero-based), or -1 for no selection. Each result has depth and negative count, then three triples giving exceptions, the cut indicator and background pixels removed at radii 0, 1 and 2. The last three numbers give the least number of background labels to change to admit a connection at these radii. For the worked examples find 56/578/[1,2,0] in cert-main.json and 56/1663/[1,2,2] in cert-held.json.

### Reconstructing the checks

Use [the preceding one-window guide](https://github.com/answer112/coal-map-survey/blob/81ead04e823c570c2779f9d335677805185cf139/coal-bridge-audit.md) for the original individual choices and dependencies. Call its extracted folder SOURCE. See its Additional checks section for DATA, GEO, SHAPE, LIST, LOCAL, GRID, FIT and LABELS. IMAGES is the CWDset imagery directory containing val and train. ALARMS is the extracted [Contact archive](https://github.com/answer112/coal-map-survey/blob/5980a61246d8b0d634c20935a62031f16d1fb439/coal-alarm-lists.md). With NumPy, SciPy and Rasterio installed run

    python -B queue124.py ALARMS SOURCE
    python -B space124.py SOURCE IMAGES
    python -B cert124.py DATA GEO SHAPE LIST LOCAL GRID FIT SOURCE LABELS fresh --jobs 5

Compare the first two commands' JSON outputs to order124.json and space124.json. Compare fresh/cert-main.json and fresh/cert-held.json with the corresponding files here. For DINOv2, use freshvit/model from the preceding guide as DATA and FIT. Copy bridge123.py and reject123.py from SOURCE into freshvit and use freshvit as the new SOURCE, with a separate empty output directory. Compare the files with the vit-prefixed ones here. The stratum fields in strata123.json are copied from the preceding guide's archive. For adjacency changes follow guide_four124.md inside this archive.

The queue file is independent of labels. Each row has the first incident Contact rank, numeric tile, both peak IDs, request index and three selected windows. Under a window cap, rank is the last processed trigger, which can include part of its queries. Total includes requests with no window. Unresolved counts all requests without a cut, including missing windows. Found counts distinct pairs on separate annotated components for which at least one request gives a cut. Background counts distinct background endpoints among triggered pairs. Records limits triggers to ranks 59 and 31, respectively, in the two pools. A second use of the identical tile and window is free within one rule. The same exposure rule applies across all layers. No interpretation times are inferred.
