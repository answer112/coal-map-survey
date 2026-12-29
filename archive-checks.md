# Out-of-sample images and fallback rules

Download [archive-checks.zip](archive-checks.zip) and check its SHA-256.

    66a759a32032409923738fc87284bd14632697041f830b550f3a8a97b4849e92

Use the numerical dependencies of the first release. Extract this package alongside [the original output tables](mine-detection-v1.md), [coverage data](detection-checks-v2.md), [inspection checks](inspection-checks.md) and [revision checks](revision-checks.md). From their common parent directory, run this command.

    python -B archive-checks/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks

The external comparison uses the screened official test split of the [Mine Remote-Sensing Datasets](https://doi.org/10.5281/zenodo.8287181). It recomputes bounds from original proposal coordinates and detector logits. The package also verifies the two post-revision fallback rules, image-level intervals, edge movement and constant-strength sensitivity on the original images. The archive contains code and derived numerical data only.
