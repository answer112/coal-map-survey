# Coal waste detection | Testing two text requests on a single image

The comparison distinguishes an original pixel disagreement that remains visible from a new disagreement created while protecting records. A fixed set of responsive pixels can discard differences but cannot create any. This claim applies to binary foreground labels before component filtering. The scripts separately check overlap, disconnected fragments, retained initial matches and new components without peaks. The experiments reuse previously evaluated data and are exploratory.

## Numerical reproduction

Use Python 3.11 or later with NumPy and SciPy. Extract the [records archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA, retaining all subdirectories. Add geometry56.npz and replay.py from the [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [footprint archive](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) separately into SHAPE. Extract the current ZIP in its own folder. Run the commands below from there, using actual paths instead of DATA and SHAPE and fresh filenames for all requested outputs.

    python gate62.py DATA SHAPE clear56 result56.json --jobs 4
    python gate62.py DATA SHAPE clear29 result29.json --jobs 4
    python gate62.py DATA SHAPE clear47 result47.json --jobs 4
    python gate62.py DATA SHAPE buffer56 resultbuffer.json --jobs 4
    python compare62.py DATA SHAPE compare-check.json --jobs 4
    python damage62.py DATA SHAPE damage-check.json --check SHAPE/run_clear56.json --jobs 2

Compare the first four JSON objects with run_FIT.json and the next two with compare62.json and damage62.json. Use normal Python assertions. For example, pass --limit 30 on the first command for a partial run before the full calculation. Use the complete set of 911 tiles for the tabulated results. The observed CPU time varies with hardware and problem size. Only the optional timing commands below are intended for cost measurements.

## Design

The two planning descriptions are A and B. The two descriptions compared are C and D. Each new request starts from the visual logits. The priority test keeps the initial symmetric projection and tries to admit further pixels in a fixed order, dividing inadmissible batches recursively. The joint windows remain fixed. Raw is the number of original differences within their union. Kept counts retained original differences, invented counts new differences, and edits counts visible foreground changes relative to the visual mask summed across the two requests. New differences and annotation errors are different quantities. A single difference is counted once in the union, but separately for each overlapping window in the matched and unmatched breakdowns. The extra counts in this analysis are computed with off-screen changes suppressed. All comparison rules use the same windows in each fit.

The image priority uses a fitted head on image features only. The clear fits share that response. For the 100 m buffer fit vision62.npz holds the additional fitted grid. The reference bits and visual logit bands come from the previous archives. The controls in compare62.py display the raw requests with zero off-screen change or use unrelated words for priority. The latter control was added after the main replay. The file damage62.py directly compares the box and joint requirements, using each method's own endpoint construction.

## Optional CPU timings

    python cost62.py DATA costs-check.json
    python -B -O clockgate62.py DATA run_clear56.json clock-check.json

Run the two programs separately with other CPU work idle. Only the last timing command disables Python assertions to avoid timing repeated test calls. It makes its own explicit checks against the reference counts. The clocks in the package report measurements, not predictions of elapsed time on other systems.

Derived from Dou et al., [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We converted label masks to reference components and compared score-derived updates. This package contains code and numerical derivatives only, without satellite imagery, model weights or geographic coordinates of the sites.


[Download coal-comparison.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-comparison.zip) (2,335,346 bytes)

SHA-256 of ZIP

    cf44a83c39a6fdff0f5e106c7669fd72f4836551512d415fbd2faeaf292b266c

Extract locally. The archive includes SHA256SUMS.txt.
