# One-window checks on coal waste connections

[Download code, locations and derived outcomes](./coal-bridge-audit.zip) (1621431 bytes). SHA-256 34864b9a8abaa5f6bf4b37a15c8ece4010d0442df833f71e8fb180dc1ff2363c. Derived from [CWDset, Dou et al.](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No source images, annotation tiles or model parameters are included. Every label comparison refers to the supplied raster reference.

### Start here

Extract the zip and run the following command from the extracted directory using Python 3.10 or newer with assertions enabled. No additional files, downloads or GPU are required.

    python -B start123.py

The script constructs one123.json and vit123.json in memory from the individual disconnection records, compares them to the saved summaries and prints selected values. To inspect tile 578, find key 56 then 578 in depth-main.json and sliding-main.json. Select rows beginning [1,2,0] for the first pair and request 1L. Rows start with the two peak indices (one based) and the request index (zero based, L then R in each row). A square is identified by 512 times its top row plus its left column, both zero based. In the sliding file, field 4 (zero based), row 2, column 0 gives the minimum threshold choice. In the depth file, field 3, row 2, column 0 gives the depth choice. Look up the block in the last field of depthcheck-main.json. In slidingcheck-main.json field 4 contains the results for each placement family, beginning with the corresponding threshold rule's decision. The original aligned bridge files instead encode blocks by their index on the 64 by 64 grid. A value of -1 for a missing choice counts as failure.

The three placement families have strides 8, 4 and 1. In one123.json, n contains totals over queries. Pair and tile arrays use equal weights after averaging the queries of each pair or tile. For each family 22 successive entries give the following.

- 0 through 2 give the disconnection upper bounds at uncertainty radii 0, 1 and 2. Entry 3 is the expected number or rate for uniform choice from eligible windows.
- 4 through 6 give the minimum threshold results at each radius. Entries 7 through 12 give the single-radius results for reranking by corrected score, positive vote count, sign, shortest prefix, smallest foreground and largest negative count.
- 13 through 15 give Depth. Entries 16 through 18 break threshold ties by more visually negative pixels. Entries 19 through 21 maximize their count alone. Each triple uses the three radii.
- After these 66 entries, 66 to 68 compare centering on a widest path. The last two entries give the aligned block of that point and unrestricted visual uncertainty. Contrast arrays give changes for Depth minus the comparator in percentage points at equal pair and tile weights, numbers of positive and negative pairs, numbers of positive and negative queries, and where defined a range of pair means after geographic omissions. Sightings on successive layers are repeated observations.
- The prefixes vit- identify the additional transformer fit. The label 56 includes the original Main and the four Held runs. Fits 29, 47 and vit are on Main only. BG, Same and Diff refer to at least one peak on reference background, both peaks on one annotation component, or the peaks on two components. Transfer requires matching both initial components within a tile at mask IoU strictly above one half.

### Additional checks

The [fit guide](https://github.com/answer112/coal-map-survey/blob/52e31dd4dbdbc18a7e4a8c0f16923bde31cebb83/coal-path-baselines.md) defines DATA, GEO, SHAPE, LIST, [LOCAL](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) and [GRID](https://github.com/answer112/coal-map-survey/blob/5e40252d7425ab990ed9f1425e2bc6254411cb9d/coal-map-connections.md). Its own folder is FIT. Use the [assignment archive](https://github.com/answer112/coal-map-survey/blob/44f9527cce6915445e6c3e4d4752b4af07fddfa5/coal-replay-costs.md) as COST, [original window study](https://github.com/answer112/coal-map-survey/blob/aecdda2f6ccf505fd64a30567a73469ac0754aa5/coal-inspection-blocks.md) as ORIGINAL and [fixed choices](https://github.com/answer112/coal-map-survey/blob/8a0d5a95e5ab4c886823a2e1a46dc86a80fcf80e/coal-crossing-checks.md) as PICKS. Extract separately. LABELS contains the CWDset val and train directories of annotation files. The first command recomputes all summaries from per-query observations. The second uses the archived prediction arrays, NumPy, SciPy and Rasterio to rerun the selection and scoring steps and check the 20 outputs. Supply a fresh destination.

    python -B verify123.py FIT PICKS COST GRID LOCAL
    python -B rebuild123.py DATA GEO SHAPE LIST LOCAL GRID FIT ORIGINAL PICKS LABELS fresh --jobs 6

See phase-guide.md for the 64 grid offsets in the earlier comparison of minimum restorations. The reject files give the original query keys, minimum cost, number of blocks containing candidates, global checks and per-location counts. Each radius has costs after forbidding annotated background within candidate additions and over the whole block, followed by the candidate area and initial errors, and the disjoint remainder area and initial errors. Disconnection is -1. The bridge, scope, sliding, depth and evidence files concern one merged prediction at a time. In parts123.json the first six counts indicate disconnection after excluding inspected background among all, consensus, nonconsensus, visually negative and initially positive sites and guaranteed disconnection by counting exceptions. The next three give consensus alone, nonconsensus alone and neither subset sufficient individually. Here alone excludes cases in which either subset suffices. Remaining entries compare Depth with count, threshold, aligned threshold and centered path. The range field resamples the nine contributing spatial groups as intact clusters, 10000 times with replacement and fixed predictions, for the Depth rate and those four paired differences.

### Additional training run

Use the original [training archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) to construct the normalized all directory (ARRAYS) and folds.json (FOLDS). Supply a local [DINOv2 Base snapshot](https://huggingface.co/facebook/dinov2-base) as ENCODER. The script checks the weight digest and uses the last epoch. With PyTorch, transformers and a bfloat16-capable CUDA GPU run

    python -B transformer123.py ENCODER ARRAYS FOLDS fitted
    python -B rebuild123.py DATA GEO SHAPE LIST LOCAL GRID FIT ORIGINAL PICKS LABELS freshvit --vit fitted --jobs 6
    python -B same123.py links DATA freshvit/model

The final command emits the component correspondences for vit-links.json. The transformer inputs never replace the visual fields of the original three fits. Retraining can change scores through floating point differences. The stand-alone command at the top of this document checks the recorded run without fitting. The plans identify which checks followed earlier observations.
