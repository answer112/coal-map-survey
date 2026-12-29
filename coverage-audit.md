# Candidate coverage and historical reference checks

Download [coverage-audit.zip](coverage-audit.zip) and verify its SHA-256 before extraction.

    2500b009768af027b618a286f5dfe4cf63aecdba4cf7764ebab4e20363a29175

## Offline verification

Use Python 3 and NumPy with assertions enabled. Save the ZIP of the repository at the fixed revision cited in the paper as repo.zip. Keep it compressed. In the directory containing the extracted coverage-audit folder and repo.zip, run

    python -B coverage-audit/check_from_snapshot.py repo.zip

The command verifies the SHA-256 digests of eleven parent archives, including both multipart releases, before extracting each archive into temporary storage. It runs the two checks sequentially with numerical libraries limited to one thread. It requires no network, source imagery, trained weights or GPU.

If the parent archives are already extracted, run

    python -B coverage-audit/replay.py detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks filter-checks survey-pairs direction-checks alert-queries record-audit site-components

## Results

- **coverage** groups 405 provincial images and a separate set of 229 screened images by the coverage of original candidates before suppression. It reports reuse with all survivors and at a 0.05 score floor. A batch comparison checks archived decisions against separate saved outputs on the screened images.
- **annual** examines the 589 historical records on the original [EuroMineNet](https://doi.org/10.14278/rodare.4656) grid. It reports historical requests, candidate coverage, reference correspondence, retained pixels and changes in alerts. It includes alternative pixel lookups and image quality exclusions.

Candidate coverage is descriptive. The certificate uses the archived bounds, and the annual request set also uses the current detections. The two coverage.csv files have different populations and denominators. See each directory's README for the definitions.

The replay rebuilds five CSV tables and checks their headers, row order and fields exactly. It also checks totals shared by tables within each analysis.
