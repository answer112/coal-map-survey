# Updating detection lists at a fixed turnover limit

Use Python 3.11 or later, NumPy and pycocotools with assertions enabled. This check uses saved scores and runs on CPU. It has no network calls. Merge the ranked-updates folders from these four released ZIP files and this ZIP, then run the commands below from that merged directory.

- [ranked-updates.zip](https://github.com/answer112/coal-map-survey/raw/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) · SHA-256 aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec
- [review-yield.zip](https://github.com/answer112/coal-map-survey/raw/32037a56435d9974f609246280be623b92f13760/review-yield.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/32037a56435d9974f609246280be623b92f13760/review-yield.md) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
- [scoring-cost.zip](https://github.com/answer112/coal-map-survey/raw/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/b3e099a45ebd42b8d3cbe9b56c061492ce5aebc8/scoring-cost.md) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
- [map-checks.zip](https://github.com/answer112/coal-map-survey/raw/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.zip) · [guide](https://github.com/answer112/coal-map-survey/blob/43a7248be888e6782c2de1ff843082554fbb36be/map-checks.md) · SHA-256 af91808d8747263cabbaec0b528d6e4054a0e945e41c5d72f160781714ec8a07

Start with the small tests and the independent check of all 12 recorded passes.

    python -B plan/paired33/cap38.py
    python -B plan/paired33/trace38.py
    python -B plan/paired33/path38.py
    python -B plan/paired33/gain38.py
    python -B plan/paired33/alignment38.py
    python -B plan/paired33/common37.py

The scripts verify the optimal lists against independent full sorting under each cap, including the ranks and scores of each head. Files under cache/paired33/live38 contain visited logits in image query order, old list IDs, the six resulting lists per fit, and recorded seconds. Compare against live01/reference.npz and fresh36/scores.npz. For the second step use the cap-five result of the first step. Each step replaces only the third pair. The replay checks numerical outputs, not elapsed time. live38.py documents the actual GPU run. As with live.py it relies on local models, the original images and other workspace inputs. It is not required for the CPU checks.

### Reading the tables

- calls38.csv gives the number of distinct images required for the entire range of limits 0 to 5 (joint), individual limits, two alternative bounds on that same range (prior and total), and all limits 0 through B (path_all). All runs check that sharing over limits costs exactly the union of endpoint queries after deduplication.
- path38.csv compares the original list, raw model, visual prior, optimal capped update (best), and an alternative that selects the same entrants but retains a prefix in old order (prefix). Every selected list is scored under the revised logits. Regret is the sum of logits forgone relative to the unrestricted update. Shortfall is relative to the optimum with the same cap for best and prefix. net subtracts the revised logit sum of the old list. Each row is per fit, units are zero-based reference IDs, and missing and added are relative to that fit's old list. European units are local components and US units are occupied 640 m cells. The US data have no detection boxes as reference. sites38.csv partitions map comparisons by parent. The following codes identify inputs.
  - external is the six-suffix MRSD replay. The edit digits denote replaced pairs. OS, OU, SO, SU, UO, US and UU are other combinations of target and comparison for pair 3 in cross34.npz. Uppercase US is a phrase combination. Lowercase us is the US transfer sample.
  - two is the two-suffix coal edit. fresh uses the other new wording from the original list. next uses the same wording after the first update with a cap of five.
  - cug, hlj, gscm, eu and us denote Hubei, Heilongjiang, GSCM, Europe and the United States.
- gain38.csv changes the magnitude of all residuals in both old and revised scores without retraining. AP is an average. Counts of references, boxes, map support and changes are sums over three fits. Visits are shared.
- quality38.csv records the summed localization targets and distinct matches at each of ten overlap thresholds. difference38.csv gives the means and contrasts with four controls. Only unrestricted rankings are bootstrapped. Draws share image or site multiplicities across scoring rules. Intervals apply to the mean of the three fixed fits and describe resampling of units already present in the archive.
- common37.csv and leave37.csv compare initially shared references and omit one transfer site at a time.

European component boxes and center flags were derived from Yu et al., [EuroMineNet 2024 test scenes](https://doi.org/10.14278/rodare.4656), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Complete 160-pixel tiles only. US map indicators derive from Christian Thomas, SkyTruth, 2019 annual mining extent, [updated series](https://skytruth.org/mining/data), under the accompanying Apache 2.0 terms. We transformed and combined polygons and computed chip occupancy, center intersection, cell ID and one-pixel buffer tests. Source locations use public MSHA operator production and mines data. Contains modified Copernicus Sentinel data (2019, 2024). See the base archive for MRSD and GSCM credits. This release does not distribute imagery, raw polygons, checkpoints or manuscript documents.

[Download numerical checks](turnover.zip) · SHA-256 c424504b43e29b6edfbb5464d816c387ae1145c1af7592eee4c4c9b8bd22f5a5
