# Coal waste detection | Paired requests, score units and review windows

Use the same CWDset validation predictions as [the geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) and [the records archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md). These are additional analyses conducted after the main evaluation. Access is not needed to the original images or external neural networks for the numerical checks.

## Run the CPU checks

Use Python 3.11 or later with NumPy and SciPy. Keep assertions enabled. Extract the records archive, then copy replay.py and geometry56.npz from the geometry archive into that directory. Call this directory DATA in the commands below. Unpack this archive separately. From that directory run

    python coverage.py DATA --output fresh-coverage.json
    python rescale.py --root DATA --orders rescale.json --band rescale_band.npz --output fresh-scale.json
    python roles58.py DATA . fresh-cases.json > fresh-roles.json
    python codes58.py > fresh-codes.json

Use unused output filenames. On Windows, UTF-8 output is preferable. Setting OPENBLAS_NUM_THREADS to 1 reproduces the original linear algebra setting. File digests refer to input bytes. Different formatting or software builds can change the last decimal places.

### Coverage

coverage.py checks 911 images, the two limiting masks for the uniform and regional policies, and the peak links under the primary request. costs_id.json is a copy of the peak index used in [the calculation archive](https://github.com/answer112/coal-map-survey/blob/94a6ce8db9e5a5b6dc21e73efa74edab44f516b6/coal-calculations.md). All areas are sums of rectangle areas counted separately per original record. The rollback entry window uses a necessary width and height restriction intersected with the possible component extent. The entry flood further restricts paths in the padded rectangle. Both are upper bounds. The four_direction_hull entry gives a lower bound verified by separate accepted fields for each side. These are interval witnesses, not requests emitted by the neural network.

### Score scale

The transformation multiplies the visual logits by 0.5, 1 or 2, leaving the original mask unchanged. The additional 65-level grid is evaluated at scale 1. The extra band supplies only the locations and values for 1 < abs(logit) <= 2, required at scale 0.5. rescale.json contains the observed per-component ranking orders needed to verify the greedy matches without storing saturated logits. The replay recovers the geometry at all scales and verifies the original results. This ranking record does not reconstruct the original confidences.

### Pairs of descriptions

design58.md describes the analysis plan. roles.json gives all slot strings and phrases.json the tokenizer record. For train58 the arrays have shape [8, components, 288]. The first four blocks use the first wording for horizontal location, vertical location, area and rendered brightness, in that order. The remaining four use the assigned codes. For val58 the first four use the first wording, the next four the alternative wording and the final four the codes. Each component vector is an area-weighted average of standardized per-head differences. The arrays use annotated training components and original visual validation components. In train58.json and val58.json, p gives a half-open range of component indices. The four property values are negative x center, negative y center, area and negative mean display intensity. Targets use only reference entries. The script checks all validation candidate IDs against the original detector. The means refer to the supplied display conversion, not calibrated surface reflectance.

The script refits ten vectors, verifies them against head58.npz and evaluates the scores and all direction controls. The additional box-update check uses the archived 16 by 16 projections field58.npz at the original validation indices idx, in the order of the alternative phrase pairs. It recomputes interpolation, clipping, component assignment and box overlap. cases58.json gives one entry per eligible image and attribute. Each array in roles58.json under values gives the four sums, the macro fraction and a group resampling interval for the difference from the alternative natural wording on original boxes. diff_leaveout instead directly compares the two held-out fits. The top_two scores average the two assignments. box_moves counts fail/fail, fail/pass, pass/fail and pass/pass with and without changing boxes at the same ranking. The wrong-attribute comparison is defined on the different subset only.

The post hoc codes58.py check refits all 24 orders and 16 orientations of the four unrelated word pairs. Entries within macro and counts refer to the full and leave-one-attribute-out fits in that order. The grid of alternatives is a sensitivity analysis. The 384 assignments reuse the same images and do not constitute independent trials.

### Optional regeneration of neural responses

Obtain the source tree from the records archive. Here SOURCE is the directory containing plan/anchor56, cache and parameters. Follow its instructions for CWDSET_ROOT, COAL_QWEN, dependencies and the visual model. After preparing the original split arrays and fitting the primary visual model, run

    python encode58.py SOURCE --split train
    python encode58.py SOURCE --split val
    python pool58.py SOURCE PATH_TO_LOGITS_NPY

The original run emitted a PyTorch timing logger warning at process exit because a local tabulation script shadows an optional table-formatting library. The archive's encoding script removes the temporary settings path after import to prevent this collision. The encoder file digest in phrases.json refers to the original run. The numerical routines and prompts are unchanged.

The last argument is the validation logit file of the primary visual fit in original tile order. The programs save outputs in SOURCE/cache/anchor56/roles58. Predictions from a new training run may differ, so the archived per-tile equality checks pertain to the archived fit only. The encoder ignores other training images. A single visual prefix is shared within each image. The training and validation feature folders contain local intermediate arrays and should not be added to this public archive.

Derived from [Dou et al., CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We calculated component statistics, pooled responses, score-band values, assignments and detection summaries. No original imagery, external model weights or manuscript files are included.

[Download coal-updates.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-updates.zip) (38,357,951 bytes)

SHA-256 of ZIP

    b5c4b009f783a91ba8e26d18098c6c6f7dc91d00122e50922c17b0d36fe6f2f2

Extract locally. The archive includes SHA256SUMS.txt.
