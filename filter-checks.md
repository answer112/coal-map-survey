# Score filters and alternative witnesses

Download [filter-checks.zip](filter-checks.zip) and check its SHA-256.

    154c2d68232bb6bacc498694a6964658f7da9a703ab070e0693ad65a451976cc

This independent check uses the first six numerical releases. The separate term order archive is optional here.

    python -B filter-checks/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks

The package verifies score filtering, crossed geometry and score updates, alternative witnesses under suppression and a frozen detector check of phrase permutations. The screened test split derives from [Mine Remote-Sensing Datasets](https://doi.org/10.5281/zenodo.8287181). It contains no source images or trained weights.
