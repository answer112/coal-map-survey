# Single-phrase controls and changes in box-level review assignments

Use a fresh directory. Extract this package and the previous six ZIPs into the same location, merging their ranked-updates folders. Python 3.11+, NumPy and pycocotools are sufficient for CPU replay with assertions enabled. Preserve the ZIPs for comparisons. The linked guides credit the source datasets and give the corresponding model and software versions.

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/32037a56435d9974f609246280be623b92f13760/review-yield.md) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.md) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07
- [turnover.zip](https://github.com/answer112/coal-map-survey/raw/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/44c1c50eb7e63aa7743bec8dc3a7842678578351/turnover.md) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5
- [cutoff.zip](https://github.com/answer112/coal-map-survey/raw/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.md) · SHA-256 527db477156648f5a5821b4f8b4556dec6ccc8e3801a20e4a8787e24c4f7bfd2

Run from the merged ranked-updates directory.

    python -B plan/paired33/controls42.py
    python -B plan/paired33/units42.py
    python -B plan/paired33/desk42.py
    python -B plan/paired33/short42.py
    python -B plan/paired33/recall42.py

These commands reproduce eight CSVs under cache/paired33. No internet connection, source images or fitted weights are required for these numerical checks.

- controls42 and banks42 compare the effect of changing one phrase with the same model. The experiment specification and all text fragments are in word42.md and bank42.json. The twoBanks condition in the score replay uses only near and unrelated phrases. Rescaled rows describe a diagnostic using the saved scores. They are not new decoder executions. 
- units42, units42union and units42opps distinguish detections, source images, sites, match events and distinct references.
- desk42 contrasts four choices for five extra inspections on MRSD. Additional matches include recovered references.
- short42 tests ranges that omit zero. It checks the image query sets and the output of each search against full sorting.
- recall42 reports paired image resampling intervals for a fixed recall target on MRSD.

### Optional source-image execution

Use the same local resources and two-suffix verification environment described in the [cutoff guide](https://github.com/answer112/coal-map-survey/blob/a6e31ef43f73b9568fdd5efc34bff461add67398/cutoff.md). After verifying the archived old terms with cross41.py, the command below reconstructs the third original pair as an equality check and evaluates the 24 alternatives while preserving the first two archived terms. Supply local paths and a new output file. A different numerical environment may fail this equality check. Do not mix banks across devices.

    python -B plan/paired33/word42.py --params ranked-parameters.zip --images mine_object_detection.zip --model Qwen3-VL-4B-Instruct --save new-words.npz

The score archive contains numerical derivatives. The public files do not include weights or imagery. The matched units in Europe and the United States use the same EuroMineNet and SkyTruth sources and transformations as in the [geographical checks](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md). Contains modified Copernicus Sentinel data (2019, 2024). Data from Yu et al., EuroMineNet (CC BY 4.0), were converted into tile-local component boxes. Annual mining polygons from SkyTruth were converted to box-center and cell indicators. The earlier numerical archives include attribution and licenses.

[Download numerical checks](phrase-checks.zip) · SHA-256 02a167ede73d8b111c4cc67427741b16f7dc8d9e83f74fe970d34360c83579b9
