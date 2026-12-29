# Inspection and response checks

Use this [ZIP file](inspection-checks.zip) with the unchanged [v1 archive](mine-detection-v1.md) and [v2 supplement](detection-checks-v2.md). Verify its SHA-256 before extracting.

    863d3091e346448e4b4ada4c2c9a639a429ba99bcb523dc31fc5498f6a211fa8

Extract all three archives in the same directory. Follow the v1 numerical prerequisites. From the parent directory run

    python -B inspection-checks/replay.py mine-detection-v1 detection-checks-v2

To check just one part, add geometry, ranking or projection to that command. The README inside the archive describes the numerical inputs, recomputations and optional model workflow. The package covers two-box interval comparisons, constrained and constant-strength selection, two prompts about excavation, local versus pooled ordering, fixed inspection budgets, and refitting with separate queries or fixed projections of image keys. It contains no source images or model weights.
