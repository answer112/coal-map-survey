# Coal waste mapping | Fixed records and new descriptions

A foreground overlay can preserve agreement while a pixel shared by two predictions disappears from a particular record. The fixed list adds tests for connectivity of each optional pixel and ownership of every lower component. We evaluate both displays on a development pair (index 0) and six further pairs on the same 911 images. Retained differences measure agreement with the original model comparison. They do not identify the more accurate description.

## Numerical replay

Extract the [records archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from the [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract this archive separately and run the following from the directory containing this README. Replace DATA with its path. Use Python 3.13 with NumPy and SciPy and leave assertions enabled. Choose unused output names.

    python -B pairs63.py DATA new63.npz masks63.npz fresh.json --jobs 4
    python -B details63.py DATA . masks63.npz fresh-details.json --check run_clear56.json --jobs 4
    python -B control63.py DATA new63.npz masks63.npz band59.npz fresh-control.json --jobs 6

Compare the decoded JSON values with pairs63.json, details63.json and control63.json. The first two checks reproduced the deposited output files byte for byte in the reference environment. The controls recompute spatial-group totals for the alternative orders. The random order uses a single fixed permutation per region. To rebuild the masks independently of the additional prompt scores, run

    python -B build63.py DATA rebuilt.npz --jobs 5

Compare the arrays inside rebuilt.npz and masks63.npz. Each row of the packed masks is in geometry archive order. Use numpy.unpackbits on one row and reshape to 512 by 512. W gives boxes in peak order with right and bottom edges excluded. The overlay with the initial symmetric projection uses priority and visual, while empty and emptyvis start with no responsive pixels. The fixed list uses strict and strictvis. For each pair, kept counts differences on the union of review windows. Labels remain unchanged outside. Window-specific counts can include repeated pixels. Membership changes are reported separately.

The primary scripts cross-check counts with the [preceding comparison](https://github.com/answer112/coal-map-survey/blob/7e5e96eef85707f287df4a65cd35a882bd53e421/coal-comparison.md). All released arrays here are numerical predictions, masks, coordinates, scores or derived reference values. No input imagery, pretrained model or full visual checkpoint is included. The validation data derive from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the records archive for the training source, fitted coefficients, initialization and data provenance. ROOT below is the extracted training kit described there.

## Encoding the twelve additional descriptions

The numerical replay uses the supplied **new63.npz**. Re-encoding is optional. It requires the public CWDset training source kit (ROOT), the public geometry archive (DATA), the original CWDset validation images, and the frozen Qwen3-VL-4B-Instruct snapshot at revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`. Follow the source kit's environment instructions, including CWDSET_ROOT, COAL_QWEN, Python 3.13, the recorded CUDA packages and a GPU supporting bfloat16. Keep assertions enabled. The code uses the supplied residual-clear.npz coefficients when a completed local primary fit is absent. No training is required.

Run from the folder containing encode63.py and phrases63.json. Replace ROOT and DATA with the two extracted directories. The lock is the SHA-256 of the unmodified phrase file. Append --check-only to inspect token lengths without loading the model.

    python -B encode63.py ROOT phrases63.json DATA --lock f37a4298a115fff2800f8650cdf729b1438e03c9560afcf0ea3ae0d4d1ca10b0

The result under ROOT/cache/anchor56/gate63 contains **stems** in geometry56.npz order and **scores** of shape (911, 12, 16, 16) in file order, before interpolation or clipping. The twelve descriptions occupied four to seven of the twelve token slots. Each tile used one image prefix and two batches of eight suffixes. Four positions held two copies of the empty reference and the two original coal descriptions. The workflow rounds head responses to float16, computes differences and spatial standardization in float32 and applies the stored float64 coefficients.

On the reference run, changing hidden padding values and permuting the first batch gave zero maximum difference. Both empty responses agreed on every tile. The empty and two original responses agreed with the cached arrays, and all 1,822 original score grids matched the public archive exactly. The script stops on a mismatch. Different numerical environments can affect exact equality.

The 911-tile loop took 288.04 seconds on one GeForce RTX 5060 Ti. It included input preparation from cached images, model execution, transfers, scoring, validation against prior arrays, and writing per-tile results. It excluded loading the model, building the image cache, and compressing the final archive. The SHA-256 of the distributed new63.npz is 4762a9775e3fc14c585e607002598ab0c0b795e77519bb6e5ece49c7b761cf07. Compare the arrays directly when repacking with a different compression library.

[Download coal-list.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-list.zip) (30,224,037 bytes)

SHA-256 of ZIP

    97570ba25e21cc6aa4b99de6fb8c6121e10516ac9f83b98e96e1694e9af3539f

Extract locally. The archive includes SHA256SUMS.txt.
