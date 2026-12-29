# Changes of wording and inspection budgets

Download [inspection-budgets.zip](inspection-budgets.zip) and verify its SHA-256.

    1276d490c2cb3ce106e2f3266e4be2896f187004c3c7c933154d13cd22de65b3

Extract the first six numerical archives and the ninth (survey-pairs). Use Python with NumPy and assertions enabled.

    python -B inspection-budgets/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks survey-pairs

The package gives six matched text conditions for 229 screened images, budgets with the number of detections held fixed, verification for per-image budgets and annual confusion matrices for 17 EuroMineNet sites. Computation starts with saved predictions. No source imagery or model weights are included.
