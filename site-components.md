# Window queries, alert votes and connected site components

Download [site-components.zip](site-components.zip). Check its SHA-256 before extraction.

    89d3765b0b944388ef9494b0e9221b5586f18d5ef1b78499930fc4120f4d4df4

## Offline verification

Use Python 3 with NumPy and assertions enabled. Save the ZIP of the repository at the fixed revision specified in the paper as repo.zip. Leave it compressed. From the directory containing the extracted site-components folder and repo.zip, run

    python -B site-components/check_from_snapshot.py repo.zip

The command verifies the SHA-256 digests of seven parent archives in the local snapshot, extracts them to a temporary directory and checks the numerical tables. The default check requires no imagery, weights, network access or GPU.

If the seven releases are already extracted, run

    python -B site-components/replay.py detection-checks-v2 inspection-checks archive-checks survey-pairs direction-checks alert-queries record-audit

## Results

The analysis uses 589 local components across 412 windows at 17 [EuroMineNet](https://doi.org/10.14278/rodare.4656) sites. It checks local reference correspondence and detector outputs.

- **quality** reports historical coverage, reference losses and alert performance by query decision, component size and boundary contact. It identifies the records positive under both reference criteria.
- **votes** compares shared window requests when returning all three alert bits or a single vote outcome.
- **objects** links local fragments to connected components in the 2019 site label grid. The default replay uses the supplied mapping.csv and checks its 589 keys against release 14. To reconstruct that input independently from the original labels, follow objects/README.md. Only this optional step needs the label files, SciPy and rasterio.

The command rebuilds six result tables, checks the supplied mapping and compares all seven CSV files with exact header, row order, text and integer equality. It also checks shared counts between the three analyses. The README in each directory gives the denominators and interpretation.
