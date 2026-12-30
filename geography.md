# Phrase changes and geographic coverage of ranked detections

Use a fresh directory. Download this ZIP at the end of the page and the eight linked ZIPs. Merge their ranked-updates folders. This numerical release requires Python 3.11 or later, NumPy and pycocotools with assertions enabled. The software, source credits, licensing and model details of the earlier archives also apply. The sequence below operates offline on fixed detector outputs.

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/32037a56435d9974f609246280be623b92f13760/review-yield.md) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.md) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07
- [turnover.zip](https://github.com/answer112/coal-map-survey/raw/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.md) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5
- [cutoff.zip](https://github.com/answer112/coal-map-survey/raw/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.md) · SHA-256 527db477156648f5a5821b4f8b4556dec6ccc8e3801a20e4a8787e24c4f7bfd2
- [phrase-checks.zip](https://github.com/answer112/coal-map-survey/raw/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/4960ff351adacefa5fb9f44283143f3dd9d5d28a/phrase-checks.md) · SHA-256 02a167ede73d8b111c4cc67427741b16f7dc8d9e83f74fe970d34360c83579b9
- [repeatability.zip](https://github.com/answer112/coal-map-survey/raw/5691ef4437d2cad0d25974271e40376c67f912a6/repeatability.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/5691ef4437d2cad0d25974271e40376c67f912a6/repeatability.md) · SHA-256 e03415064e48ab0dfb5f3072e9b99443ac3564ac3976aff83fa9794813aba40f

## Numerical replay

From the merged ranked-updates folder run the following commands in order.

    python -B plan/paired33/thresholds44.py
    python -B plan/paired33/desk44.py
    python -B plan/paired33/side45.py
    python -B plan/paired33/local45.py
    python -B plan/paired33/regions45.py
    python -B plan/paired33/sweep45.py

These six commands write 20 CSV files under cache/paired33. A compact additional check of the first two analyses is available in plan/paired33/verify44.py. Neither step measures GPU time.

- thresholds44 and desk44 repeat reference matching and inspection comparisons at ten IoU thresholds. Losses are conditional on an initial match. The random comparison averages all subsets.
- side45 examines perturbation sizes and overlap between affected IDs under feature substitutions or alternative fitted heads. The new normalization includes each one-sided feature revision.
- local45 compares three scoring states, inspection policies and the number of images required for the lists of 100 and 105.
- regions45 contrasts individual and rescaled changes within each archive. Interventions were fixed before carrying the MRSD comparison to the other three archives. The analyses use previously studied archives. The reference identifiers count annotations, not necessarily independent sites.

- sweep45 varies the list length and the set used to determine perturbation magnitude. This sensitivity analysis was added after inspecting results at 100. Each side and archive has one content edit compared with four near rewrites. The four reuse the same edit, boxes and annotations. The last three columns count individual comparisons and the above and below columns indicate strict comparisons against all four. The near scale omits unrelated and order alternatives. The pairwise scale uses the smaller of the two changes on the first 200.

The array geo45.npz stores float32 third-pair contributions on each of three geographic archives. For each domain and edit, rows correspond to fitted heads 11, 29, 47, columns to the original boxes. The original two other contributions and prior are in the first numerical release. Numeric edit suffixes in the file start at zero. Adding one gives the phrase number shown in the text. OO, SO, OS and SS indicate the original, replacement of the target, replacement of the comparison and joint replacement, respectively. The two additional evaluation batches each contain 18 suffixes. See geo45.md and geo45.py. The 18 evaluation fragments used in the earlier RGB batch checks are included at plan/new_fragments.txt. The original display geometry and Python source modules used for the raw-image steps are described in the [earlier detector release](https://github.com/answer112/coal-map-survey/blob/189474573154078028c5ac94262f6f0293e2bb11/mine-detection-v1.md). Rebuilding the arrays from RGB requires the original image inputs, previous cache directories, model weights and GPU environment. It is separate from CPU replay.

The release contains derived numbers and analysis code only. No source imagery, fitted networks or saved image representations are included. The calculations use MRSD, CUG, HLJ, GSCM, EuroMineNet, MSHA records and SkyTruth geographic data as detailed in the linked guides. Contains modified Copernicus Sentinel data. See the credit folders for the relevant source notices.

[Download numerical checks](geography.zip) · SHA-256 b49764f73571e2cf86f4b8cf8d23131ac4c2606a69bc4d7690c9a5fcb9d88f13
