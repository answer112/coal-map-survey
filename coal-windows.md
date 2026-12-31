# Coal waste detection | Protection lists and projections

This package reproduces further analyses of the same 911 validation tiles. They follow the primary results. No new fitting was used. The study distinguishes changes to a fixed record, overlap with a reference patch and the preservation of unconstrained mask edits. All update fields start from the original detector scores.

## Files and verification

Extract the [records archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Copy geometry56.npz and replay.py from the [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) there. Extract this package separately. From its own directory run the commands below, replacing DATA with the combined input path. Keep assertions enabled. Use Python 3.11 or later with NumPy and SciPy. Supply new output filenames.

    python checked59.py DATA --contacts checked59.json --out check-core.json
    python observed.py DATA --output check-windows.json
    python prescreen.py DATA check-screen.json --jobs 2
    python envelope59.py DATA check-envelope.json --jobs 3

The first program recomputes the 101-level and all-step precisions, group results and contact summary from the stored pair list. To recalculate the list from the public CWDset file headers, install rasterio and use --images PATH_TO_CWDSET/images/val instead of --contacts checked59.json. The built-in contact list has tile numbers and relative measurements, without absolute coordinates.

The second command reconstructs the display extent needed for three specific queries (the primary mean and the two unused wordings) in that order. A record is a retained original peak, not a physical site. It also checks the effect of simple padding policies under a total pixel budget. The simulation with retries charges the full rectangular hull after a previously transferred crop misses the box, retaining that larger rectangle for the next update. It measures cells, not network speeds. costs_id.json was previously supplied with the [calculation files](https://github.com/answer112/coal-map-survey/blob/94a6ce8db9e5a5b6dc21e73efa74edab44f516b6/coal-calculations.md).

The third program changes the list of protected peaks before computing the interval limits. Other components remain in the score map. The last rule uses reference matches as a diagnostic and cannot be implemented without labels. At each threshold the two methods must protect the same set. Screening can reduce the cost of the uniform limit.

The last command reproduces the directional interval and projection experiments. band59.npz supplies only the annotation status of pixels in the active band, packed in geometry order, and the projected grid of the second unrelated control phrase. No source images are included. The field held combines coalC and coalD as separate requests. Each observation is a pixel and request or a peak and request. The geometry field counts each original peak once. The regular multiplier is regional. The symmetric alternative clips directly to the allowed range. The three two-phrase extension banks enlarge either endpoint without reducing the symmetric interval or enlarging any guaranteed display window. The positive and negative alternatives each permit extension on just one side. coal, pit and code replace the starting interval by the envelope of two phrase responses and zero. coal_free removes the constraint to the original window. blend widens the envelope halfway to the symmetric unit interval. restricted_scale clips to the initial coal envelope and then multiplies the result by the allowed amplitude. The output reports newly retained edits and lost edits separately. Same counts initial matches still above or at the overlap threshold before any reassignment.

## Optional source verification

For band59.py and latency59.py use the training source tree in the records archive as SOURCE. Set up the local CWDset, the visual input cache and the frozen model and run the original validation response extraction as described there. Set COAL_QWEN for the timing run. The scripts do not download any materials.

    python band59.py SOURCE DATA fresh-band.npz
    python latency59.py SOURCE fresh-latency.json --check

The timing script synchronizes an in-memory prefix pass and the first batch of eight suffixes. It excludes loading the network and reading the image. The optional response equality check can be omitted on a different GPU or software installation. Numbers will vary by machine. Columns in latency59.json are the validation position, prefix time, suffix time and total time in milliseconds. The last three enter the reported percentiles.

Inputs and adapted measurements derive from [Dou et al., CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numerical summaries, the restricted band labels and model output grids are supplied for verification. No original imagery, external model weights or manuscript files are included.

[Download coal-windows.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-windows.zip) (2,008,212 bytes)

SHA-256 of ZIP

    da56f9a8025b58ba646cf8ac6a38ab556d8e56211c7a0ce118e3993d895563d6

Extract locally. The archive includes SHA256SUMS.txt.
