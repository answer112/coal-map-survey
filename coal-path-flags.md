# Which detections recover a path to the original peak?

Download [coal-path-flags.zip](./coal-path-flags.zip). SHA-256 12b5132340323d1c184c65d8dbec961db0b4ffbda07f3c1e37b43c0a1da1873b. Paired comparisons on the same eight predictions, with exact integer counts. The release contains scripts and derived measurements without images, coordinate rasters, personal information, weights, review files or manuscripts.

## Check the comparisons

Extract the zip into an empty directory. Run there with Python 3.10 or later. No additional packages are needed for this check.

    python -I -B summary94.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results94.json')"
    python -I -B verify94.py

The last command enumerates the 6,561 ternary words of length eight. A binary difference pattern can encode all supported comparisons on 765 words. For the other 5,796 words it cannot encode even a nonempty subset without also marking some excluded pair.

In the support files each record row gives supported pixel-pair counts, then four reasons for lack of support (no original peak, more than one, a different peak, the intended peak without a path in the intersection). Next are the indicators for visible and supported area reaching 64 on at least one pair, the supported count lost at mixed locations if a binary subtraction must have no unsupported comparison, and initial mask contact (0 none, 1 only assigned references, 2 at least one unassigned, 3 initially matched). Mixed gives counts of varying positions with both supported and unsupported foreground and with only unsupported foreground, respectively. Bytes gives the number of varying locations, number of active bits, packed bytes, zlib bytes and the eight TIFF file bytes. Flags are in raster order at varying positions, and in prompt order within each position, foreground layers only. Bits use little endian, zero padded at the end of each tile. Each tile is a separate zlib stream at compression level 9. Byte counts can vary with compression software.

In results94.json common requires all 36 links with correct peak membership under Full. Extra means all remaining records, recovered by protected export. Raw counts supported Full differences on any eligible pair even on these extra records. Joint and support give all visible and path-supported differences in Joint. FV and JU count the Full and Joint records with a supported change of 64 or more. JV is the unfiltered Joint count. FP and JP count detections passing under Full and Joint. FS and JS count detections stable against the assigned annotation. Pair compares supported counts for Joint against Full as higher, lower, equal and median signed change. Directpair uses the Joint visible count instead. IoU averages the initial, Full and Joint masks on initial matches. Single counts original differences in Independent, iloss counts those lost under Joint, artificial counts extra differences in Independent. Zones give each of the original spatial groups, delete omits each in turn. Pooled sums across refits and development tiles are descriptive only.

## Rebuild the inputs

The [partner archive](https://github.com/answer112/coal-map-survey/blob/de1db6561e33b1232076b0d429b80481b13c9312/coal-prompt-links.md) supplies the eight-layer record files, spatial groups and partner assignments. The [binary alarm archive](https://github.com/answer112/coal-map-survey/blob/bef714f6a25e6966b6344bdbb6114adc62681b60/coal-alarms.md) supplies the screen files and the conflict comparisons. The copies here let the summary run by itself. To regenerate support-main.json and support-held.json, keep summary94.py and the other records from this zip, use the following reconstruction and copy verified-main.json and verified-held.json over the two corresponding support files in a working copy. Supply the original CWDset label TIFFs in VAL and TRAIN.

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Use a fresh DEST. Supply the original CWDset label directories. The trace argument is retained for compatibility. These two runs use the same recorded prediction scores and detector geometry.

    python -B protected94.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode eight --gates CACHE/external.npz --jobs 6

The support files contain counts only. Each TIFF and support stream is encoded and decoded in memory, then discarded. No model is refitted by this script. The encoding of support flags transmits the producer's assessment. It cannot independently verify the raw input.
