# What changes near the inspection cutoff?

This extension checks which reference footprints were present before a revision, which were subsequently lost under the same schedule, and how much processing is needed for identical constrained outputs. It adds the two-suffix MRSD scores for the crossed phrases, with a separate optional program to rebuild them from source RGB. It contains code and numerical derivatives only. No model weights or source images are provided here.

Merge the ranked-updates folders of these five archives with the ranked-updates folder in the new archive. Use Python 3.11+, NumPy and pycocotools, with assertions enabled.

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/32037a56435d9974f609246280be623b92f13760/review-yield.md) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.md) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07
- [turnover.zip](https://github.com/answer112/coal-map-survey/raw/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.md) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5

Run the following from the merged ranked-updates directory. All six commands use saved scores on CPU. Compare regenerated CSV files under cache/paired33 against the ZIP contents.

    python -B plan/paired33/wording40.py
    python -B plan/paired33/exit40.py
    python -B plan/paired33/euro40.py
    python -B plan/paired33/risk41.py
    python -B plan/paired33/increment41.py
    python -B plan/paired33/schedule41.py

- wording40 reconstructs the six-suffix logit margin over ineligible competitors.
- exit40 enumerates subsets of departures with the same entrants.
- euro40 reranks the European tiles with individual sites omitted.
- risk41 reports loss frequencies, denominators, original ranks and stratified checks. For the two-suffix path this script uses only the earlier SS scores.
- increment41 compares exact image sets needed for the same range of outputs. Its units are image queries, not seconds. The 36 tasks share data.
- schedule41 checks all eight alternative pairs on both schedules. It verifies the three recorded two-suffix image queries against score replay. The counts in schedule41.csv pair fitted heads and reference IDs. A cap of 100 denotes unrestricted updating. Full records for each initial match are in opportunities41.csv. Reference IDs and box IDs start at zero.

### Independent image check using the fitted model

This optional command needs an independently obtained copy of the fitted archive, the original MRSD ZIP and Qwen3-VL-4B-Instruct snapshot ebb281ec70b05090aa6165b016eac8ec08e71b17. Use PyTorch 2.9.1 with CUDA 12.8, Transformers 4.57.6, Accelerate, Tokenizers 0.22.2, Pillow 13.0.0 and NumPy 2.5.5. The reference GPU is an RTX 5060 Ti. Run on one line with a new output path. Paths are local.

    python -B plan/paired33/cross41.py --params ranked-parameters.zip --images mine_object_detection.zip --model Qwen3-VL-4B-Instruct --save fresh-check.npz

The program verifies the input archives, uses the fixed coordinates and raw probabilities, builds the prior and all three old terms from RGB, and reports equality to stored arrays. It uses only locally rebuilt terms for selective queries OS, SO and SS. A full independent pass computes every alternative. It checks the rank, ID, selected score and visited image logits for these three unrestricted queries. A different environment may give different logits. Use the rebuilt bank throughout and check equality on that device. The CPU release checks reproduce the archived execution only.

Data and model credits are included with the numerical releases. The protocol reuses earlier images, parameters and phrase pairs. Counts across fits or revisions do not represent independent mines.

[Download numerical checks](cutoff.zip) · SHA-256 527db477156648f5a5821b4f8b4556dec6ccc8e3801a20e4a8787e24c4f7bfd2
