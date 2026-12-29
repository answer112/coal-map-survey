# Historical queries across survey grids and execution schedules

Download [historical-passes.zip](historical-passes.zip). The SHA-256 digest is

    4e12546bfdc9bd9572fe2e05b23b8b1befa6dfc03fc87ecdb151ce8dadecb354

## Replay from a local repository snapshot

Extract historical-passes.zip and save the repository ZIP for the fixed revision cited in the paper as repo.zip. Keep repo.zip compressed. From the directory containing both the historical-passes folder and repo.zip, run the following command with Python 3, NumPy and assertions enabled.

    python -B historical-passes/check_from_snapshot.py repo.zip

The script reads the snapshot locally, verifies the required parent archives, extracts them into a temporary directory and runs the release 13 checks. It leaves the snapshot unchanged and makes no network requests.

To replay release 12 as well, install pycocotools in the same Python environment and use the optional geometry check.

    python -B historical-passes/check_from_snapshot.py repo.zip --geometry

## Replay from extracted archives

If releases 2, 3, 4, 5, 6, 9, 11 and 12 from the same fixed snapshot have already been extracted, run the release 13 checks directly from the common parent directory.

    python -B historical-passes/replay.py detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks survey-pairs direction-checks alert-queries

The offline CPU replay regenerates 13 tables in a temporary directory. It checks headers, row order and values against the archived results. Counts are exact. Floating-point comparisons use relative tolerance 1e-9 and absolute tolerance 1e-10.

- **grids** checks complete alert lists on [EuroMineNet](https://doi.org/10.14278/rodare.4656) survey grids, including a common geographic extent, distant sites, site omissions and aggregation across fits.
- **support** separates the reasons a match or miss can be certified. It reports which requested windows still require inference.
- **live** checks calls, recorded alerts, timing summaries and the sensitivity of the results to processing descriptions in one or two batches.

The two live checks use recorded detector outputs and timings. They do not repeat the original measurements. No network, source images, trained parameters or GPU are needed for this verification.

The separate single-image inference entry point is documented in live/DETECT.md. It is outside the numerical replay.
