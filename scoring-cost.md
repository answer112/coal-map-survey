# Matched scoring costs and inventory coverage

Extract [ranked-updates.zip](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md) first. Merge the ranked-updates directory in this follow-up with the original one. Use Python 3.11 or later with NumPy and pycocotools. Run from the merged directory with assertions enabled.

    python -B plan/paired33/compare35.py
    python -B plan/paired33/scale35.py
    python -B plan/paired33/continuity34.py

The first command checks the complete order, returned scores and every scored candidate in nine recorded runs of the two-suffix decoder. It uses the separate-head scores released earlier and the pooled scores in this release. It rebuilds times35.csv and costAP35.csv. Replaying recorded observations does not measure speed. The second command reconstructs scale35.csv and density35.csv from the public box and reference arrays. The third command produces continuity34.csv for a check of five additional locations, using the old order of departures (flag), next revised ranks (next) and revised order of departures (rerank). All five CSVs are included for comparison. Inputs and results are under cache/paired33.

The local GPU measurement script pooled35.py and its plan are supplied for documentation. That script requires the research environment described in the earlier release, a fresh output directory, fitted models, imagery and local features. The two unchanged per-box descriptors in the timed pooled model are shared across all three fits. The separable implementation keeps two terms per fit. The comparison uses the same 229 screened MRSD images. No model parameters, raw imagery or image tokens are included. All sources, attributions and terms in ranked-updates continue to apply.

[Download follow-up files](scoring-cost.zip) · SHA-256 6e2a0238c0fa88c028144bf4a6b1233ac143572e626aecac8d61cf0df94bace6
