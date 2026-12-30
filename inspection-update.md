# Updating mine detection lists after text revisions

Use the [inspection update kit](inspection-update.zip). This is the starting point for the entire fixed-candidate verification. It contains no imagery or pretrained weights. Extract it into a new empty directory and keep its subfolders.

## Verify numerical results

From the extraction directory (one level above ranked-updates), with Python 3.11 or later, NumPy and pycocotools installed, run this command. Leave assertions enabled.

    python -B ranked-updates/plan/paired33/check_all.py --fetch --archives inputs

The optional --fetch flag downloads eleven pinned archives from this repository (about 75 MiB) and checks every SHA-256. To work offline instead, place the files listed below in one directory and supply --archives with that path and no --fetch. The check merges the releases in a temporary directory, replays nine scripts and compares 16 regenerated tables after normalizing newlines. It never runs GPU inference. The scripts check guaranteed membership, reference overlap, assignment changes, visit counts, small optimality instances, and the two sets of nine timed traces. They verify recorded scores and visits, not elapsed time on other systems.

Use --prepare merged with the same command to retain an independent copy in a new directory instead of checking tables. Continue in merged/ranked-updates. The earlier [numerical index](https://github.com/answer112/coal-map-survey/blob/a8657c69d81ac6a6f06f936422865679d6a6875a/input-check.md) and [exchange instructions](https://github.com/answer112/coal-map-survey/blob/c97d2b92eaa5ef8e49576c8357f30dea1eff16c0/assignment-checks.md) provide other replication procedures. Use roster49.py for the three equal-budget policies, support49.py for overlap thresholds, kinds49.py for edit types and the longest guaranteed prefix, and verify49.py for the nonbinding allowance.

## From satellite imagery

To try your own wording or rebuild the old score bank from images, obtain the [original three scoring heads](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md) and follow the instructions there. The image test also requires the source MRSD ZIP and the specified Qwen snapshot. For timing, extract original-heads.zip under merged, change to merged/ranked-updates and run the command below with local paths. Keep score-heads.zip compressed. Use a fresh output name. Substitute live48.py for live49.py to test a limit of five rather than twenty.

    python -B plan/paired33/live49.py --images mine_object_detection.zip --model Qwen3-VL-4B-Instruct --params score-heads.zip --save timed20.json

The timing scripts rebuild the visual prefix per visit and check every visited score against the original bank. They exit during 01:00–10:49 local time. The detector is required only to regenerate proposals. Its training code is included in the [detector release](https://github.com/answer112/coal-map-survey/blob/189474573154078028c5ac94262f6f0293e2bb11/mine-detection-v1.md). Fixed candidate arrays are included in the first numerical archive.

## Archive checksums

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07
- [turnover.zip](https://github.com/answer112/coal-map-survey/raw/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.zip) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5
- [cutoff.zip](https://github.com/answer112/coal-map-survey/raw/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.zip) · SHA-256 527db477156648f5a5821b4f8b4556dec6ccc8e3801a20e4a8787e24c4f7bfd2
- [phrase-checks.zip](https://github.com/answer112/coal-map-survey/raw/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.zip) · SHA-256 02a167ede73d8b111c4cc67427741b16f7dc8d9e83f74fe970d34360c83579b9
- [repeatability.zip](https://github.com/answer112/coal-map-survey/raw/5691ef4437d2cad0d25974271e40376c67f912a6/repeatability.zip) · SHA-256 e03415064e48ab0dfb5f3072e9b99443ac3564ac3976aff83fa9794813aba40f
- [geography.zip](https://github.com/answer112/coal-map-survey/raw/1ec6b1115bb2f9de96e1536d104011fcdc56a218/geography.zip) · SHA-256 b49764f73571e2cf86f4b8cf8d23131ac4c2606a69bc4d7690c9a5fcb9d88f13
- [input-check.zip](https://github.com/answer112/coal-map-survey/raw/a8657c69d81ac6a6f06f936422865679d6a6875a/input-check.zip) · SHA-256 dae235a5169575f1274354d2fb85d40ef93a372c46480d0ebe4eb49c1b65158c
- [assignment-checks.zip](https://github.com/answer112/coal-map-survey/raw/c97d2b92eaa5ef8e49576c8357f30dea1eff16c0/assignment-checks.zip) · SHA-256 e2f015f8ecd3d425225fb2a49dd4394cffb9a362e5217730f2f52e491f30503e

## Credits

The paired-score data stem from Zhu et al. (CUG), Chen and Zhang (HLJ), Chen et al. (MRSD) and Yadav (GSCM), as credited with DOI and transformation details in the [original scoring guide](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md). The European check uses EuroMineNet and the US comparisons use MSHA and SkyTruth data as documented in the map-checks release. Contains modified Copernicus Sentinel data. Original source licenses apply.

[Download numerical checks](inspection-update.zip) · SHA-256 e5115661cb929dbc6e9ebd822ffe5514dac2613bd6748b04d9ba4f115e693aff
