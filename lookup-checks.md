# Full revisions, term order, timing and matched movement

Download [lookup-checks.zip](lookup-checks.zip) and check its SHA-256.

    193b718a72a909072d93d3c916a7049ebc91cd6597d901a474984ffab63897b9

Extract each numbered release to the folder named in its own instructions. Use the original numerical dependencies. The seventh check reads the numerical files of all six earlier releases and does not need model weights.

    python -B lookup-checks/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks

The checks evaluate unrestricted revisions of mining footprint queries, the effects of reference density and position, measured outputs with and without screening, and comparisons at similar movement. The additional token orders and detector responses are for the screened test split of [Mine Remote-Sensing Datasets](https://doi.org/10.5281/zenodo.8287181). Details appear inside the package.
