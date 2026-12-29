# Mining footprint correspondence in repeat satellite surveys

Download [survey-pairs.zip](survey-pairs.zip) and check its SHA-256.

    317a74cfefabead881204b072dce9e1a9eacedd3edef6bd408870868becc81e1

Use the first eight numerical releases in the following order.

    python -B survey-pairs/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks lookup-checks filter-checks

The check compares two descriptions on 2019 and 2024 images at all 17 test sites in [EuroMineNet](https://doi.org/10.14278/rodare.4656). Additional checks trace changes across fits, scoring rules and geometric perturbations, the contribution of each verification step and identical results from cached image prefixes. No source imagery or network weights are included.
