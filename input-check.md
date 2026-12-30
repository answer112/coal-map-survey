# Testing a new phrase and checking retained mine detections

The two workflows below answer different questions. The first uses a fresh fit and public image inputs. It requires no fitted files from the authors. The second uses only score arrays and does not rerun the language model.

## 1. An independent, image-based test with your own text

Extract [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip), [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) and [input-check.zip](input-check.zip) into the same empty folder. Merge the ranked-updates directories. Start in ranked-updates. The test uses input47.py, query36.py, toplist.py and external.npz. Obtain the [MRSD image archive](https://zenodo.org/records/8287181/files/mine_object_detection.zip?download=1) (MD5 7bb0bd14f5d97bd0a0b952c0b20ee211) from the source and a local [Qwen3-VL-4B-Instruct snapshot](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17). See the map-checks instructions for software and model versions. Use a CUDA device supporting bfloat16. Leave assertions enabled. Replace paths as needed.

    python -B plan/paired33/input47.py --images mine_object_detection.zip --model Qwen3-VL-4B-Instruct --save independent.npz

Add the following optional arguments on the same line, replacing both fragments with your own. The code supplies a leading line break, "Locate ", the fragment and ". Mark the regions." Each complete suffix must tokenize to exactly 22 tokens with the specified tokenizer. Incompatible lengths stop before model loading.

    --pair "stepped coal pits with loading ramps and narrow dirt tracks between dark spoil heaps" "terraced fields, exposed stream beds and dark piles near large freight yards"

The default program takes every fifth image starting at zero from the 229 screened MRSD records. The resulting 46 calibration images and 183 search images are disjoint. It fits three small score networks on the CPU, using alternating image folds for cross-fitting the prior. It rebuilds all original terms from RGB on the search images. The selective search runs before an independent evaluation of the updated pair on every image. The program checks exact IDs, order, scores and all visited logits. It writes only numerical results to a new file if --save is supplied. It does not save the fitted networks.

In the auxiliary result, seen indexes the 183 search images and ids indexes 18,138 boxes, both from zero. To translate to original MRSD indices, use the code below with NumPy as np and the auxiliary NPZ file as z. The original model path retains the 229-image ordering and all 22,730 box IDs.

    counts = np.load("cache/paired33/external.npz")["counts"]
    keep = np.arange(len(counts)) % 5 != 0
    images = np.flatnonzero(keep)[z["seen"]]
    boxes = np.flatnonzero(np.repeat(keep, counts))[z["ids"]]

This software check reuses public detector candidates. It does not retrain the detector, use the main paper's calibration set or reproduce the original fitted heads. A fresh fit or another runtime may produce different ranks. The relevant comparison is exact equality of the two paths in one run. Do not use this auxiliary split as a new detection benchmark.

With authorized access to the original four-file archive, append --params ranked-parameters.zip to bypass the auxiliary fit and use all 229 images with the original heads. Only the three score files are loaded. This path checks equality with the original archived terms before processing the new phrase, so a change of device or arithmetic may fail the initial check. The earlier map-checks instructions give a within-device comparison if that happens. The CPU and GPU tests use one list of 100 per fitted head without a turnover limit for the newly supplied phrase. No source imagery, model weights, learned coefficient files or visual prefixes are distributed.

## 2. Numerical checks with saved results

Merge the contents of all ten downloads into an empty folder. Python 3.11 or later, NumPy and pycocotools suffice. Keep assertions enabled. These are the first nine downloads.

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/32037a56435d9974f609246280be623b92f13760/review-yield.md) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.md) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07
- [turnover.zip](https://github.com/answer112/coal-map-survey/raw/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.md) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5
- [cutoff.zip](https://github.com/answer112/coal-map-survey/raw/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.md) · SHA-256 527db477156648f5a5821b4f8b4556dec6ccc8e3801a20e4a8787e24c4f7bfd2
- [phrase-checks.zip](https://github.com/answer112/coal-map-survey/raw/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.md) · SHA-256 02a167ede73d8b111c4cc67427741b16f7dc8d9e83f74fe970d34360c83579b9
- [repeatability.zip](https://github.com/answer112/coal-map-survey/raw/5691ef4437d2cad0d25974271e40376c67f912a6/repeatability.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/5691ef4437d2cad0d25974271e40376c67f912a6/repeatability.md) · SHA-256 e03415064e48ab0dfb5f3072e9b99443ac3564ac3976aff83fa9794813aba40f
- [geography.zip](https://github.com/answer112/coal-map-survey/raw/1ec6b1115bb2f9de96e1536d104011fcdc56a218/geography.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/1ec6b1115bb2f9de96e1536d104011fcdc56a218/geography.md) · SHA-256 b49764f73571e2cf86f4b8cf8d23131ac4c2606a69bc4d7690c9a5fcb9d88f13

Run from the merged ranked-updates folder.

    python -B plan/paired33/retention46.py
    python -B plan/paired33/consensus46.py
    python -B plan/paired33/desk46.py
    python -B plan/paired33/named47.py
    python -B plan/paired33/phases47.py
    python -B plan/paired33/verified47.py

These six commands regenerate 17 CSV files under cache/paired33. They check advance membership, agreement across fits and original ranks, five additional checks, equal-size original prefixes, sequential changes in coverage, and the lists from the two RGB checks. Archived main47.npz and refit47.npz contain only numerical scores and indices. They allow independent ranking checks for the example above. The first workflow is needed to evaluate other phrases.

The archives use MRSD, CUG, HLJ, GSCM, EuroMineNet, MSHA and SkyTruth as detailed in the earlier guides. Contains modified Copernicus Sentinel data. See the guides and accompanying notices for source credits and license terms.

[Download numerical checks](input-check.zip) · SHA-256 dae235a5169575f1274354d2fb85d40ef93a372c46480d0ebe4eb49c1b65158c
