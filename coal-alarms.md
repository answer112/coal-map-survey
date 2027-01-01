# Which detections can a reader use after screening a binary release?

Download [coal-alarms.zip](./coal-alarms.zip). SHA-256 a73b8c170b553460a3ac24676c06e05603f3e88cf725c9dc6c12f8db5556d297. Retrospective comparison using all eight descriptions. Files include numerical results and code, with no imagery, masks, manuscripts or model weights.

## Recalculate the screen and the fallback costs

Extract the zip and run in that directory with Python 3.10 or later. Only the standard library is required.

    python -I -B summary93.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results93.json')"

The audit files are indexed by tile. Full and window rows give the initial match indicator, intersection alarm, all 36 links, correct peak membership with all links, any merger, a change in the set of partners, and the number of original differences assigned to that record with all links. A difference is counted only at the foreground side of an actual disagreement. The screen is evaluated on the original files, before any removal. No pixels of excluded components are treated as background. On conflict tiles each cleanup row gives the number of original differences surviving independent cleanup, artificial differences, originals after applying the common display veto, originals after falling back to the fixed list at every affected record, and originals after joint pruning.

In results93.json the screen arrays list records, correct records, records with any merger, records with changing partners, original differences on linked records, and distinct tiles represented. The tile policy requires every component to have links to all layers. Local requires all 36 links on the focal record and no alarm on it. Peak requires correct ownership on all layers (producer information). Wrong identifies the remaining errors after the local screen. For cleanup, totals use the five columns of the audit files. Loss and affected use the three policies in the order veto, fallback, joint. Favored counts records retaining more original differences under joint pruning than under fallback.

## Recreate the two audit files

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3




Use a fresh DEST. The TRACE argument and label paths are retained for compatibility with earlier commands. The script uses stored initial assignments and needs no RGB or annotation rasters to generate the audits.

    python -B protected93.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode eight --gates CACHE/external.npz --jobs 6
    python -I -B summary93.py DEST check2.json

Compare check2.json against results93.json. Timing files are unused. See the [export checks](https://github.com/answer112/coal-map-survey/blob/1e877b1e53f386dae04f9c5bc0db483a7104eff4/coal-checks.md) and [merger groups](https://github.com/answer112/coal-map-survey/blob/de1db6561e33b1232076b0d429b80481b13c9312/coal-prompt-links.md) for the related measurements.
