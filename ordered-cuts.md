# Coordinate bounds, historical query stages and reference checks

Download [ordered-cuts.zip](ordered-cuts.zip) and verify its SHA-256 before extraction.

    edc9e2ed115970cba6237568f22948df23ceb9b4367bf921289be29a52ee6c27

## Offline verification

Use Python 3 and NumPy with assertions enabled. Save the ZIP of the repository at the fixed revision cited in the paper as repo.zip. Keep it compressed. In the directory containing the extracted ordered-cuts folder and repo.zip, run

    python -B ordered-cuts/check_from_snapshot.py repo.zip

This command checks the SHA-256 digest of each of the eleven required parent archives before extracting it into temporary storage. The two numerical checks run sequentially with one thread. They require no network, source imagery, model inference, training, weights, GPU or new timing measurements.

If the parent archives are already extracted, run

    python -B ordered-cuts/replay.py detection-checks-v2 inspection-checks revision-checks archive-checks coverage-checks survey-pairs direction-checks alert-queries historical-passes record-audit coverage-audit

## Results

- **china** compares physical support, a global limit on the range of relative log probabilities and adjacent increment bounds. It holds the score range and reference requests fixed, then counts known answers and shared calls after each suppression or overlap test. A separate table checks a local sufficient condition for positive answers.
- **europe** reconstructs stages of historical querying on the original [EuroMineNet](https://doi.org/10.14278/rodare.4656) grid. Its additional tables compare the archived alert outputs with local reference labels across spatial and image quality subsets.

The command rebuilds five CSV tables, checks headers, row order and values exactly, and cross-checks common counts. The two stages.csv files have different request populations. Each directory has a README with definitions and denominators. All comparisons use stored numerical outputs and reference data. Changes in the number of calls do not measure elapsed time.
