# Detecting missing partners, auditing mergers and replacing the planning phrases

Download [coal-mergers.zip](./coal-mergers.zip). SHA-256 bd18abd0141d8061d0c34e0fe8de7bf2dcff6dc09fcf02d9ddc79e794d28e37a. This comparison is retrospective. It reuses the [identity study](https://github.com/answer112/coal-map-survey/blob/8fbfd225f3bf3cb5efb85fa324f707f618bd86fd/coal-identity.md) and extends it with whole-tile coverage, assigned partner footprints, geographic groups and a planning control. There are no images, reference rasters, manuscripts or fitted weights in this archive.

## Recalculate the measurements

Extract the zip, change into its folder and use Python 3.10 or later with assertions enabled. Only the standard library is needed.

    python -I -B summary89.py . . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results89.json')"

The identity-eight files are the eight files of the identity study with a prefix to distinguish them from the merger measurements of this study. The two image files come from the same archive. Groups81 is the group key used for [the error comparison](https://github.com/answer112/coal-map-survey/blob/904f28f719abba34cd3fa7d318c245c7ce5dd331/coal-errors.md). The script checks every corresponding entry of the link and peak audit against the earlier measurements.

## Reconstruction using the previously released predictions

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the image ordering, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3


From the extracted directory use a new DEST. ID denotes the separate extracted identity archive. Copy groups81.json into DEST before running summary89.py. Use the LIST archive including band59.npz from [the fixed list comparison](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md). The trace argument is preserved for compatibility. The observer of links has no access to peaks, scores or annotations.

    python -B eight89.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode eight --gates CACHE/external.npz --jobs 6
    python -B unrelated89.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode unrelated --jobs 6
    python -I -B summary89.py DEST ID verify.json

Compare verify.json with results89.json. With distinct directories the script expects the original unprefixed eight files in ID. Timings are unused. Unrelated uses the two stored control response grids for priority only on Main. It also verifies that the windows stayed fixed.

## Reading results89.json

- Coverage counts accepted tiles, initial records on them, initially matched records, retained pairwise differences, incorrect readbacks, incorrect readbacks at matches, and failures of the complete per-record geometry including boxes and windows. All 36 pairs must have complete coverage of both layers for a tile to be accepted.
- Audit starts from initially matched detections that failed correct readback. Choose distinct if any partner has a second assignment. Otherwise compare the union of the original partners against the assigned annotation and all others. Same indicates contact with the assigned patch and no other annotation. Other, mixed and blank are pooled as other_any. Separate denotes failures without merger. Records are classified across the eight prompts, but merged components use membership on that prompt alone.
- The six entries of each statistics array are sample count, original mean IoU, mean after Joint, higher count, lower count and unchanged count. Each record averages IoUs over its affected merger prompts before comparison. Events count all these prompts separately. With no merger, compare all eight prompts at the actual peak. Groups count a component once per prompt and compare to the union of assignments present. Joint then uses the union of the separated components for all participating peaks. All_eight and failed_eight use every prompt, even if the record was unmerged there.
- Geo entries list tiles, initial matches, failed readbacks of Full and Window, raw opportunities at 64 pixels, initial eligibility, Joint Pass, Hit and In, pairwise differences before and after pruning (Window vs Joint), additional errors relative to the initial mask in all and matched windows, followed by the respective layer-pixel denominators. Each record appears once per pool. Held group identifiers 0 to 3 denote West, South, East and North.
- Order entries refer to original-scale Joint using the unchanged eight raw predictions. Eligible gives initial matches with an opportunity at 64 pixels. Switches counts the final gate, diff the displayed pairwise differences and path the supported subset. Inspection gives Pass, Hit and In. Shared gives common, text only and unrelated only passes.

