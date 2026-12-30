# Updating ranked detections after a change in text

[Download the numerical replay and implementation](ranked-updates.zip) and check the SHA-256 digest.

    aed9415ec3e9b7efd305e5b2fddb707f2140638060862d62ff8663955e4317ec

Extract into a fresh directory, open the ranked-updates folder and follow README.md. The scripts below require Python 3.11 or later and NumPy. Leave assertions enabled.

    python -B plan/paired33/lists.py
    python -B plan/paired33/cheap.py
    python -B plan/paired33/stopping.py
    python -B plan/paired33/extra.py
    python -B plan/paired33/verify_times.py

The first three commands check ranked lists, approximate baselines and stopping policies. The fourth checks score reuse across archives and compares two schedules. The last verifies all recorded queries, IDs and logits from twelve timed passes. Replaying these files does not remeasure detector latency. For AP, influence and fixed-recall counts install pycocotools and run the following commands.

    python -B plan/paired33/eval_ap.py --jobs 1
    python -B plan/paired33/diagnostic.py

The package includes the detector adapter, calibration, separable score head, search, decoder measurement code and exact text bank. The implementation files for training and inference require additional research inputs described in README.md. For the underlying detector and feature extraction see [the earlier source release](mine-detection-v1.md). The new study is a follow-up to the frozen-box control in that release. No fitted parameters, images or image prefixes are distributed.

The reference arrays use [CUG](https://doi.org/10.5281/zenodo.8281354), [HLJ](https://doi.org/10.5281/zenodo.18654378), [MRSD](https://doi.org/10.5281/zenodo.8287181) and [GSCM](https://doi.org/10.5281/zenodo.20759680). The archive README describes attribution, geometry conversion and screening. Scores for GSCM use modified Copernicus Sentinel data.
