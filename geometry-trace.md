# Historical coordinate bounds and paired alert changes

Download [geometry-trace.zip](geometry-trace.zip) and verify its SHA-256 before extraction.

    7459d311a619be52d30b9f397cb1e75c46f08ed949a4f8d558419134e6a239a4

## Offline verification

Use Python 3 and NumPy with assertions enabled. Save the ZIP of the repository at the fixed revision cited in the paper as repo.zip. Keep it compressed. In the directory containing the extracted geometry-trace folder and repo.zip, run

    python -B geometry-trace/check_from_snapshot.py repo.zip

The command verifies each of six parent archives by SHA-256, extracts them into temporary storage and runs two numerical checks sequentially using one thread. No source imagery, network, model inference, training, GPU or timing study is required.

If the parent archives are already extracted, run

    python -B geometry-trace/replay.py detection-checks-v2 inspection-checks archive-checks survey-pairs record-audit ordered-cuts

## Results

The source is the original 17-site test grid of [EuroMineNet](https://doi.org/10.14278/rodare.4656) under CC BY 4.0. Contains modified Copernicus Sentinel data (2019 and 2024).

- **sides** checks the archived historical coordinate bounds, then compares three coordinate assumptions on the same requests. The two NPZ files contain only per-candidate visual proposal coordinates and prior logit values at the historical date. They are image-specific numerical outputs. No training parameters, identifiers or image pixels are stored in either array file.
- **trace** identifies changes in paired alert decisions when the same revised scores accompany fixed or revised coordinates. It traces overlaps and suppression outcomes and compares separate fit lists with three vote rules.

The command rebuilds four tables, checks each row and compares the paired differences with release 14. Headers, row order, text and counts are checked exactly. IoU and probability fields allow relative tolerance 1e-12 and absolute tolerance 1e-14 for floating-point differences. The README in each directory gives the units, ordering and denominators.
