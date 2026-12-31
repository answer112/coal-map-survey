# Coal waste records | Selection rules and geographic refits

This archive examines how the choice between candidate masks changes the edits and their errors. The comparisons in plan69.md use 911 previously inspected development tiles. The four refits in spatial-plan69.md use 435 different tiles from the original training pool. Both analyses use the same source dataset.

## Numerical replay

Use Python with assertions enabled, NumPy, SciPy, Pillow and rasterio. Work in the directory containing this README. Replace uppercase path names with local paths. Give each command a fresh output file or directory. Compare the resulting arrays and JSON values with the supplied files, allowing for floating-point roundoff.

Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Extract [known pairs](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) into PAIRS. Extract [record comparisons](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md) into AUDIT. Extract [mask and vocabulary results](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md) into TRACE. Extract [scales and locations](https://github.com/answer112/coal-map-survey/blob/428dd060f2d68990820a6f7f5e8b81d25595c955/coal-scope.md) into SCOPE. Extract [shared edits](https://github.com/answer112/coal-map-survey/blob/da6395d270259ef76270998d0468b665d872a6bc/coal-edits.md) into EDITS and [earlier refits](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) into SHAPE. Use the ZIP hashes in those descriptions to check the inputs.

The first command uses DATA, SCOPE and EDITS with the supplied per-candidate counts. It needs no original rasters.

    python -B tie69.py DATA SCOPE EDITS changes69.npz new_tie.json

D counts differences between requests. E counts changes from the original mask separately for each request. DE and DmE maximize and minimize E, respectively, among D maximizers. ED maximizes E first and breaks ties by D. Reference masks score the changes after selection. The counts in tie69.json are per assignment. verify69.json checks the results on reconstructed masks, including windows that overlap. See the two plans for the comparisons and their scope.

## Recompute from local CWDset files

Use the original TIFF directories labels/val, images/val and labels/train as VAL_LABELS, VAL_IMAGES and TRAIN_LABELS, respectively. Run the following commands from this archive. After rebuilding the counts, substitute new_changes.npz in the numerical replay above. The verification command below uses the archived decisions. Use new_tie.json in its last positional argument to check a fresh replay.

    python -B changes69.py DATA LIST SCOPE VAL_LABELS new_changes.npz --jobs 3
    python -B verify69.py DATA LIST PAIRS SCOPE/base67.json VAL_LABELS new_verify.json tie69.json --jobs 3
    python -B partners69.py DATA LIST AUDIT TRACE VAL_LABELS new_partners.json
    python -B spacing69.py TRACE EDITS/patchlocation68.json VAL_IMAGES new_spacing.json
    python -B fits69.py DATA PAIRS VAL_LABELS new_fits.json --shape SHAPE --edits EDITS --jobs 3
    python -B fits69.py DATA PAIRS TRAIN_LABELS new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --jobs 3

The first fits69.py command checks the four earlier fits in fits69.json. The second scores the held predictions in held69.json. Both use partnercheck69.py for joint changes. The key "external" in held69.json means that the files were supplied through arguments. It names a within-dataset check. Both keys in groups69.json refer to the same four test folds. The "10000" key preserves the earlier parser interface.

## Refit the four geographic folds and export predictions

The spatial graph joins projected tile rectangles separated by at most 50 km. Of 542 training tiles clear of the validation footprints, the 107 pilot tiles were removed after the graph was built. The remaining components hold 77, 100, 158 and 100 tiles. Each fit uses the other three components. The 911 original validation tiles enter neither fitting nor evaluation in this step.

Use a fresh copy of the records training kit and follow its training/README.md for packages, GPU requirements and input checks. Set CWDSET_ROOT to the full CWDset directory and COAL_QWEN to the [Qwen3-VL-4B-Instruct snapshot](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17). Obtain the official Torchvision Faster R-CNN ResNet-50 FPN V2 COCO initialization separately under its terms. PRETRAINED denotes the file fasterrcnn_resnet50_fpn_v2_coco-dd69338a.pth. The kit and repeat69.py check its SHA-256. From the training directory prepare the local cache and frozen features.

    python -B plan/anchor56/settings.py
    python -B plan/anchor56/footprints.py
    python -B plan/anchor56/language.py --split train

Return to this archive. ANCHOR is the absolute path of the kit's training/plan/anchor56 directory. Create an empty WORK directory. Copy folds.json from this archive and expected-inputs.json from training/cache/anchor56 into WORK. Use an unused path FRESH. Keep the same environment variables.

    python -B repeat69.py ANCHOR WORK PRETRAINED
    python -B export69.py ANCHOR WORK FRESH
    python -B fits69.py DATA PAIRS TRAIN_LABELS fresh_scores.json --geometry FRESH/geo69.npz --cases FRESH/cases69.jsonl.gz --blocks FRESH/groups69.json --jobs 3

Each fold starts at seed 56 and trains for 15 epochs with batch size 6. Numerical differences across GPU runs can affect near-threshold decisions. Use the supplied arrays to audit the reported run. The four decoder69_i.npz files contain only the fitted decoder and prediction layers for fold i. The head69_i.npz files hold the corresponding fitted scoring coefficients. Full model states stay local. The export writes packed prediction bands, peaks and token scores in geo69.npz, derived component records in cases69.jsonl.gz, fold membership in groups69.json and baseline metrics in baseline69.json.

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modifications include derived component records, tile groups, model predictions and overlap statistics. Source images, reference rasters, pretrained weights and encoders are excluded.

[Download coal-stability.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-stability.zip) (20,890,337 bytes)

SHA-256 of ZIP

    8174e3bbc438ad86064c61d1a6ba1f187262a0ebe3d3ac1e33a4925a8b790396

Extract locally. The archive includes SHA256SUMS.txt.
