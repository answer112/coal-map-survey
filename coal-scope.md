# Coal waste records | Which pixels and which records change

This archive adds three visual score scales, counts for the common vocabulary and comparisons to switching a whole region. It also contains a spatial breakdown of displayed changes relative to the original inventory. The same development images are used throughout.

## Inputs

Use NumPy and SciPy. Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Extract [known pairs](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) into PAIRS. Extract [record comparisons](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md) into AUDIT. Extract [mask and vocabulary results](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md) into TRACE. BAND refers to rescale_band.npz from the [visual scale package](https://github.com/answer112/coal-map-survey/blob/74a0966afef6fd7f11662b80dc86959e3d6a6018/coal-updates.md). LABELS refers to the original labels/val directory from CWDset. The commands below use Python 3.13 and keep assertions enabled. Replace directory names with paths. Run commands from the directory containing these scripts. Use new paths for results.

## Short replay without original imagery or model weights

The following step needs only DATA, this archive and NumPy. Make a fresh work directory WORK and copy two files from the archive to WORK for each tag. For base, copy base67.json and patch67_base.npz. For half and double copy the analogous files. Then run

    python -B patch67.py score DATA WORK base
    python -B patch67.py score DATA WORK half
    python -B patch67.py score DATA WORK double

Compare the decoded patch67_TAG.json files with those supplied here. The NPZs hold derived area counts, threshold indicators and dependency indices. No original annotation rasters are included. The arrays called boxes and masks in these NPZs are Boolean overlap tests of shape (2742, 2, 14).

## Recreate the decisions

The rest of the numerical replay uses NumPy and SciPy, with Pillow for reading labels. Begin with an empty OUT. To skip recomputing windows and candidate sets, copy half67.npz and double67.npz into OUT instead of running scale67.py. The scale factors are applied to visual logits only. Use the original gates at scale 1.

    python -B scale67.py DATA BAND LIST/masks63.npz OUT --jobs 8
    python -B choices67.py DATA LIST PAIRS/closure64.json OUT/base67.json --scale 1 --jobs 4
    python -B choices67.py DATA LIST PAIRS/closure64.json OUT/half67.json --scale 0.5 --extended BAND --packed OUT/half67.npz --jobs 4
    python -B choices67.py DATA LIST PAIRS/closure64.json OUT/double67.json --scale 2 --extended BAND --packed OUT/double67.npz --jobs 4

Panel and region in the choice files hold a common selection across the fourteen descriptions. Pairs and regions are per-pair solutions. A high bit selects the overlay. The order is C, D and then the additional twelve English strings in the LIST archive. All 91 unordered pairs follow increasing first index, then increasing second index.

## Optional verification against the original labels

    python -B patch67.py build DATA LIST LABELS BAND OUT base --jobs 3
    python -B patch67.py score DATA OUT base
    python -B locations67.py DATA LIST PAIRS TRACE OUT/base67.json LABELS OUT/locations67.json --jobs 3
    python -B site67.py DATA LIST PAIRS TRACE OUT/base67.json LABELS OUT/site67.json --jobs 3

Repeat the build and score commands with half and double in place of base for the two other scales. Check decoded JSON and data arrays rather than compression timestamps. A stricter reference check requires the peak in its original reference, original mask IoU at least 0.5, both updated mask IoUs and both box IoUs at least 0.5. Original box assignments never change during this evaluation.

Locations counts a difference once per record, pixel and unordered pair. Site instead counts each tile coordinate once over the selected requests. Its comparison to low absolute visual logits uses equal pixel counts within each tile, with a stable raster tie break. These are retrospective comparisons to the existing binary inventory. No choice uses reference labels, and the counts do not measure reader performance.

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modifications include numerical model outputs, candidate eligibility sets and overlap statistics. No satellite image, reference raster or model checkpoint is included.


[Download coal-scope.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-scope.zip) (5,846,702 bytes)

SHA-256 of ZIP

    f5bad7e939e9ef4f38fdac7e9b8c8dc00bf787468bc26e138f8fc8853f8e0f40

Extract locally. The archive includes SHA256SUMS.txt.
