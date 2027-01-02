# Sparse separation tests for coal waste detections

[Download the complete numerical replay](./coal-prompt-barriers.zip) (25,688,360 bytes). SHA-256 `39907d2bda5e0bb1f3aaa4436f05f59af9350dc40b5d042acb70fd2ba559cbe4`. Data derived from [CWDset by Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This folder contains scores, software and derived results. No raw imagery, annotation rasters or model weights are included.

## Two checks in one folder

Extract the zip and run these commands inside the extracted folder with Python 3.10 or later.

    python -B audit127.py
    python -B replay127.py

The first command uses the standard library to check summaries against decision logs. The second uses NumPy, SciPy and Rasterio to rebuild the 7,442 within-tile pairs, the visual bound, the 508 candidates never joined under eight previous descriptions, and their decisions under twelve further descriptions. It recomputes the separators and also verifies the results using a separate interpolation implementation. It needs no GPU, source imagery, labels, or other archive.

The input consists of an already fitted detector's score fields, peak coordinates and image-conditioned token grids. **guide127.md** gives the field index, earlier archives and optional instructions to rerun the model and the local observation study. See **plan127.md** for the order of analyses and the full test phrases. This is a retrospective study. The new descriptions change the requests on the same images.

## Check individual decisions

For Held tile 1815, read `pre127.json` under held then 1815. The barrier for peaks 1 and 2 is in the last field under margin. Its 21 pixels use four interpolated-grid source tokens. Use the corresponding record in `pred127.json` for the twelve new descriptions. The first two are separated (S) and joined (M). In this file an X means a missing peak. The final margin string flags a sufficient condition for separation. Zero requires a full check.

Across all 508 candidates and twelve further requests, 848 cases have a missing peak. The 5,248 cases with both endpoints present include 60 mergers. The margin test certifies 4,895 separations. The other 353 cases include all 60 mergers. The image-only comparison certifies 4,701 separations. Both cases and rates refer to this specific detector and grid. Neither the score test nor a local observation constitutes independent interpretation of the physical deposits.
