# Coal waste detections | Limits on the number of records with traceable changes

These scripts separate the influence of planning order, conflict resolution, image score scale and the two available mask sources. The bounds are retrospective diagnostics. Neither the planning order nor the source selection uses validation annotations.

[Download coal-limits.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-limits.zip) (138,914 bytes)

SHA-256 of ZIP

    df43ea5e19b5052611b7be856ff2dff43495fa78abe646bee055a1c5aa4bc34c

## Files and inputs

Use the [screening guide](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) and the extraction guides linked there to obtain DATA (merged records and geometry), LIST, PAIRS, SCOPE, AUDIT, STABILITY and UPDATES. SCREEN is the extracted screening archive itself. BAND refers to the file rescale_band.npz in UPDATES. VAL_LABELS refers to CWDset labels/val, the validation TIFF directory. The other inputs are included as numerical files or linked in those guides. Commands below use uppercase variables for the absolute paths. Each guide gives the corresponding ZIP hash.

Use Python with assertions enabled, NumPy, SciPy and Pillow. In the extracted folder copy fits69.py and tie69.py from STABILITY and screen72.py from SCREEN next to plan73.py. No RGB inputs, model downloads or retraining are needed. Use fresh output names.

    python -B plan73.py DATA LIST PAIRS VAL_LABELS SCREEN/screen_main.json new_plan.json --jobs 4
    python -B strata73.py DATA LIST SCOPE SCREEN VAL_LABELS new_strata.json
    python -B reach73.py DATA LIST SCOPE BAND AUDIT SCREEN new_plan.json VAL_LABELS new_reach.json

Compare the parsed JSON against plan73.json, strata73.json and reach73.json. The last command can also use the supplied plan73.json. It checks the planning runs against the window bound. Candidate-specific bounds refer to the original planning order at full length.

## Reading the results

- The planning run fixes C/D and the visual detections. Its equal regime fixes the number of responsive pixels by region and source. The shortest inspection queue after filtering for paths has 44 entries across the 16 combinations. Score ties use numeric tile and peak order.
- The contact split uses failed implications on locally preferred positive switches. In the scale comparisons a peak key includes the tile ID. The first 13 always refer to a queue after path filtering and before looking at references.
- The reachability calculation is per record. One connected disagreement patch of at least 64 cells is required. A peak is unique only if the full original component contains no competing peak. Common paths for a candidate cannot leave its window. Checking the two candidate pairs separately, ignoring inter-record conflicts, yields a necessary condition for a successful comparison. In reach73.json the missed lists subtract each method's passes from the reachable window set. The missing_local and missing_checks lists subtract Pair's passes from the respective candidate bounds. The code verifies all observed passes from Region and Pair are contained in this set. Equality establishes tightness for that dataset, prediction, pair and candidate set only.

Derived from [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes comprise per-peak classifications, agreement counts and summaries. No source scenes, label rasters or weights are included.

## SHA-256 of the six extracted files

    4363281491bc650579592bd18a0c914531d689916d81a6cfcb29e3ca08eafb1f  plan73.json
    afdf43fae2146178c101158c3f9bdc4d52d16fd3fa963620ad57a40b8a773608  plan73.py
    0b5d21a18d978080c5b4ee0277d6293754961d9835fc57b98d87763baa77ef2f  reach73.json
    05e144f6a419c9b26291b7de1fc0967229afbddb3b4b07b58e40fd0ceceba099  reach73.py
    9973749fa8b5fbd77832cde79ea0bc73701118577663abe4668d311bc5290efb  strata73.json
    8ef046c8005b7068c68403157d290f86fcec75d17ac6ad4610389d8e4b93fb80  strata73.py
