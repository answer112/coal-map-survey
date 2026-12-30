# Repeatability of reviewed locations and equal-output timings

Use a fresh directory. Extract this package and the previous seven ZIPs into the same location, merging their ranked-updates folders. Python 3.11+, NumPy and pycocotools are sufficient for CPU replay with assertions enabled. Preserve the ZIPs for comparisons. The linked guides credit the source datasets and give the corresponding model and software versions.

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/32037a56435d9974f609246280be623b92f13760/review-yield.md) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.md) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07
- [turnover.zip](https://github.com/answer112/coal-map-survey/raw/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.md) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5
- [cutoff.zip](https://github.com/answer112/coal-map-survey/raw/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.md) · SHA-256 527db477156648f5a5821b4f8b4556dec6ccc8e3801a20e4a8787e24c4f7bfd2
- [phrase-checks.zip](https://github.com/answer112/coal-map-survey/raw/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.md) · SHA-256 02a167ede73d8b111c4cc67427741b16f7dc8d9e83f74fe970d34360c83579b9

Run these CPU checks from the merged ranked-updates directory with assertions enabled.

    python -B plan/paired33/stability43.py
    python -B plan/paired33/overlap43.py
    python -B plan/paired33/batch43check.py
    python -B plan/paired33/trace43.py

The first three commands rebuild twelve CSV files under cache/paired33. The last checks twelve timing records and their lists against full reference scores. Timings themselves require the experimental hardware and image-level runs. The four short experiment descriptions under plan/paired33 specify comparisons fixed before the additional runs. These analyses follow consideration of earlier results on the same archives.

- stability43 compares changes in fit, wording and execution. It counts both directions of a fit change when starting at each original match. The symmetric difference counts each pair once. The reference IDs identify dataset annotations, which need not be separate physical mines.
- overlap43 examines the sets of lost references, the overlap within and across sets of edits, and omissions of single phrases. Rescaled scores are retrospective diagnostics.
- batch43check evaluates unchanged wording in a different batch before comparing the same batch with edited wording. batch43.npz contains only recomputed residuals on the original evaluation boxes.
- trace43 verifies the output IDs and scores, queried images and step-to-step transfer in the paired comparison of direct search and ordinary outsider retrieval.

The GPU source files live43.py and batch43.py document the original runs. They require the original environment, preprocessing caches, model files and images. They are not part of the portable CPU replay. No images or fitted models are included here. Numerical derivatives use MRSD, CUG, HLJ and GSCM as detailed in the original ranked-updates release. Contains modified Copernicus Sentinel data. Use the corresponding source citations and license terms in the archive guides.

[Download numerical checks](repeatability.zip) · SHA-256 e03415064e48ab0dfb5f3072e9b99443ac3564ac3976aff83fa9794813aba40f
