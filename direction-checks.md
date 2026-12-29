# Directional loss of local correspondence and crossed descriptions

Download [direction-checks.zip](direction-checks.zip). Its SHA-256 digest is

    bf94bc354fedc1378a066939a59a26eb98f87a19aae63195f5434d711b567305

Extract this archive and releases 1 through 6, 8, 9 and 10. Run from their common parent directory with Python 3 and NumPy, keeping assertions enabled.

    python -B direction-checks/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks filter-checks survey-pairs inspection-budgets

The offline CPU replay regenerates 13 CSV files in a temporary directory and checks the headers, rows and values against the included tables. Counts are exact. Floating-point comparisons use relative tolerance 1e-9 and absolute tolerance 1e-10.

- **reuse** checks record decisions and complete images that can be returned without recomputation.
- **direction** separates a 2019 hit followed by a 2024 miss from the reverse transition and two misses at 17 [EuroMineNet](https://doi.org/10.14278/rodare.4656) sites. It includes the site counts for Figure 5.
- **phase** compares window placements, including a common geographic extent at 16 sites.
- **cross** evaluates nine target and comparison description combinations on 229 screened images.

The archive contains numerical outputs and derived local reference boxes. It includes no source imagery or model weights. The optional reconstruction of common-area boxes from the original masks requires Rasterio and SciPy, as described in phase/README.md.
