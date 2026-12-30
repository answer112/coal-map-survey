# Fixed-budget and stability checks for ranked mine detections

This numerical release extends [ranked-updates](https://github.com/answer112/coal-map-survey/blob/9737fddd9cb594b5653f10ae1877bd2175177f7f/ranked-updates.md). These are follow-up analyses. Use a fresh copy of that archive. Extract review-yield.zip beside ranked-updates.zip into the same parent folder, merging both ranked-updates directories. No original files need to be overwritten. In the merged ranked-updates folder use Python 3.11 or newer, NumPy and pycocotools. Leave assertions enabled. Keep the original ZIP for comparison.

    python -B plan/paired33/audit34.py
    python -B plan/paired33/stability34.py
    python -B plan/paired33/lowmem34.py
    python -B plan/paired33/yield_check.py

The scripts above rebuild the six CSV and JSON reports from the original archive and one additional array file. The nine arrays in cross34.npz contain bounded residuals in fit, candidate, pair order for the screened MRSD test images. In each two-letter key, the first symbol selects the target description and the second the comparison. O is the original bank, S the revised bank and U the unrelated bank. The order and text in the original banks.json apply. The coal-only calculation replaces only pair 3. The other calculation replaces all three. cross34.py documents how to extract these responses from the research environment. It requires fitted models and image features, and is not part of the numerical replay.

In stability34.json every box and reference ID starts at zero. List ranks start at one. lowmem34.csv compares three bounds on the same revised model. trial34.json records two successive edits with previously skipped contributions marked unknown. yield_check.csv contains group-resampled intervals for matched reference counts at fixed list lengths. Repeated images have separate copies of their annotations.

All original sources, attributions and data terms in ranked-updates continue to apply. MRSD is from Chen et al. (https://doi.org/10.5281/zenodo.8287181). No imagery or model parameters are distributed.

[Download follow-up files](review-yield.zip) · SHA-256 7cc64ff876180f4b19cddd3097bcda47609e0abd6027f3d77e878fc6a106cc39
