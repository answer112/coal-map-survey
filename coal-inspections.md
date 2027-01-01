# Reproduction guide for comparing coal waste detections across eight maps

This guide connects the primary tables and figures to frozen numerical releases. All commands below refer to offline analyses. The versioned packages contain no paper, peer comments or author information. For the new measurements download [coal-inspections.zip](./coal-inspections.zip). SHA-256 cd78e3a66df28ac4e1e659dd305e03ca933fb998b4174404d53c67ba075a2527.

## Numerical replay

Each archive contains its own directions and links to inputs. Use a separate empty folder for each. The summaries work on stored numerical outputs. They do not retrain the models.

| Question | Archive | Program |
| --- | --- | --- |
| Table 1, matched overlaps and stability across protected outputs | [Alternate fits and contacts](https://github.com/answer112/coal-map-survey/blob/1e877b1e53f386dae04f9c5bc0db483a7104eff4/coal-checks.md) | study92.py |
| Table 1, record counts and ordering | [Priorities](https://github.com/answer112/coal-map-survey/blob/88b7a401c0bc3204cdc531e3ebb13a9528e24d17/coal-priorities.md) | summary87.py |
| Raw versus protected footprints and 4-connectivity | [Adjacency](https://github.com/answer112/coal-map-survey/blob/24ccaaf9778dddf9ff8fa7e7f7d05c1a10d045d2/coal-adjacency.md) | summary90.py |
| Fig. 8, prompt-dependent partners | [Partner changes](https://github.com/answer112/coal-map-survey/blob/de1db6561e33b1232076b0d429b80481b13c9312/coal-prompt-links.md) | partners91.py |
| Fig. 9, common and additional records, per-layer support | [Path flags](https://github.com/answer112/coal-map-survey/blob/1d6f7fe5b48619b30552c82099baaf5ce6bd1907/coal-path-flags.md) | summary94.py and verify94.py |
| Local screening and conflict recovery | [Alarms](https://github.com/answer112/coal-map-survey/blob/bef714f6a25e6966b6344bdbb6114adc62681b60/coal-alarms.md) | summary93.py |
| New inspection lists, chip errors and edge tests | [Inspection package](./coal-inspections.zip) | summary95.py |
| Fourteen descriptions and group summaries | [Finite vocabulary](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) | stats81.py |

For the inspection package extract the zip, switch to that directory, and run with the Python 3.10+ standard library.

    python -I -B summary95.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results95.json')"

The reviewable files contain a numerical row for each original record. Boundary gives initial area, tile-edge indicator, sum of ambiguity over the two-sided rim, rim length in cells, false positives, false negatives and assigned reference edge indicator (minus one when unmatched). Priority contains largest patches, including those for the veto and path screens. A priority below the underlying reporting threshold may be represented by zero. No selected prefix in the record tables requires a patch below 64. Score is the initial detection score. The chips entries give the winning score per tile followed by initial false positives and negatives over 64 cells and the total unrestricted pixel errors across eight layers. Only tiles with a positive maximum are eligible. Single, bank and veto denote Independent, Joint and the common viewer veto. The chip table calls the bank method joint. Path ranks supported differences in Joint.

In results95.json, records gives matches, distinct-match mergers, possible fragments of one reference, increases and decreases in mean individual overlap in Full relative to the initial mask, rim cell count, initial false positives and negatives, records with any such error, number replaced against Joint and distinct tiles. Chips gives count, initial false positives and negatives, total errors across eight predictions, tiles improving and worsening. Paired and group use tiles with positive scores under every rule. Columns give tile count, initial false positives and negatives, total errors across eight predictions and more, fewer or equal initial errors than ambiguity ranking. Strata gives distinct contributing tiles, records, extra records, initial matches among them, Full and Joint support on common records, Joint and Full support on extra records, and visible Joint differences on extra records. Adj 0, 1 and 2 identify gaps, touching tiles and overlaps, edge concerns initial components and ann concerns assigned references. Delete omits each spatial group.

## Rebuild from scores or from imagery

Start with the [fitting scripts and prompt responses](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) and the [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) for a refit or to work from predictions. Fitting from images requires the original CWDset labels and imagery and separately obtained pretrained initializations. Replaying cached scores for chip errors still requires the original annotation masks. Refitting need not be bit-identical. Program protected95.py uses the archived scores. No script here redistributes imagery or externally pretrained parameters.

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3

Follow the input guide above with a new destination DEST. Extract Path flags as FLAGS, Priorities as QUEUES and Alternate fits and contacts as CONTACT. Then run:

    python -B protected95.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode eight --gates CACHE/external.npz --jobs 6
    python -I -B join95.py FLAGS QUEUES CONTACT DEST DEST
    python -I -B summary95.py DEST check2.json

Compare the output to results95.json. The first script selects locations before the reference labels enter the evaluation. The same frozen record assignments are used for matched overlap comparisons. These measurements evaluate annotation disagreement, not human correction time.
