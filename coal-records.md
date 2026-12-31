# Coal waste detection | Data, fitted responses and training source

Two routes are available. For exact endpoint checks and bounding box regeneration from the active logits, use the companion [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md). This archive supplies numerical analysis, per-image validation records, an implementation for new fits, fitted scoring heads and the independently initialized decoder layers. No imagery, binary reference rasters, complete visual checkpoints or language model parameters are included.

## Numerical checks on a CPU

Install NumPy and SciPy in a Python 3.11 or later environment. Keep assertions enabled. Run from the extracted folder. Each per-image JSON line has an original tile identifier. Coordinates are pixel edges with exclusive upper limits. The first four commands report primary and comparison results.

    python overview.py
    python identity.py
    python references.py
    python tabulate.py
    python spatial.py
    python chile/estimates.py scores-held

- The main cases.jsonl.gz is identical to the one in the geometry archive. Predictions and one-to-one match arrays are ordered by connected component, with reference index -1 for unmatched detections. AP uses the original mean component scores and a fixed mask threshold. See cwd_eval.py. The five subfolders contain paired control fits on the same 911 tiles.
- The primary update is canonical. Zone, globalcap, full and equal represent regional limits, the uniform limit, full amplitude and energy matching. Failure counts can overlap. A lost peak has a zero box for overlap calculations. Use identity.py for separate loss and movement counts. Its step variable is the largest absolute coordinate shift in pixels, with -1 for a lost peak.
- diagnostics911 covers altered references at inference, occupancy contrasts, pixel shifts, four-neighbor extraction, thresholds, assignment and quadrants. Empty is the number of empty-label quadrants containing a prediction in the status section and the total number of empty-label quadrants at top level. Reference-specific refits are in reference.jsonl.gz. guards911 contains the strict, finite and reversion comparisons. Timings there were collected under concurrent workloads.
- The validation footprint groups use 0, 1000, 10000 and 50000 metres. Cross-split comparisons in raw_matches.json are numerical records from the supplied georeferencing. They do not identify acquisition dates.
- chile has paired sector scores, solver diagnostics, assignment and optimization code, and proposal retrieval overlaps. The development file scores2-dev uses corrected first-phrase features. Use scores-held for the independent-site comparison. This is a numerical audit of selected sectors. It does not regenerate satellite crops or the original mine candidates.

## Refit from local images

See training/README.md for inputs and commands. An exact hardware-independent reproduction of fitted weights is not expected. Only the scoring heads and new decoder layers are distributed. The separate geometry replay does not depend on retraining.

## Data sources

- Dou et al., [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived content includes connected-component geometry, performance summaries, tile identifiers, split membership, footprint overlaps and fitted numerical predictions.
- Kahl et al., [LAMES](https://arxiv.org/abs/2605.07740), Chilean mining sectors. Diagnostic scores use processed Copernicus Sentinel-2 data. No original polygons or imagery are redistributed.
- Qwen3-VL-4B-Instruct and Torchvision initializers must be obtained separately subject to their respective terms.

[Download coal-records.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-records.zip) (32,893,126 bytes)

SHA-256 of ZIP

    54eeec9a7be9e398f01cbae5788cc4b5a745175fb8b19bd87c453cef836f0143

Extract locally. The archive includes SHA256SUMS.txt.
