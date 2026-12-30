# Checking text revisions on real proposals and adaptive update controls

[Download proposal-audit.zip](proposal-audit.zip). The numerical release includes all 4,200 post-suppression proposals, the fixed score banks and two-option responses. It includes no RGB files, sector polygons, model weights, manuscript or author correspondence. These are retrospective diagnostics. Detection labels on the Chilean images are partial and cannot support full detection AP.

## From scores

1. Get the [sector-evidence archive](https://github.com/answer112/coal-map-survey/blob/7c745a7a4c8130e004243d5dd7177048dcda7560/sector-evidence.md) and [the verification kit](https://github.com/answer112/coal-map-survey/blob/8cb08319aaca1f43d94ff9514aa22da109a9b200/inspection-update.md). Use the kit's --prepare merged procedure for the 11 earlier archives. Extract sector-evidence.zip and proposal-audit.zip into merged. Keep all files.
2. In merged/ranked-updates use Python 3.11 or later with NumPy. Keep assertions enabled. The first two commands also work with just sector-evidence.zip and proposal-audit.zip.

    python -B plan/paired33/match51.py cache/chile50

    python -B plan/paired33/direction_audit51.py cache/chile50

    python -B plan/paired33/units51.py

    python -B plan/paired33/dynamic51.py

The first two use post-NMS proposals, stored logits, scores and the sector ledger. The first uses the original 42 rectangle pairs (including two stockyards) and records unusable pairs. The second separates stockyards and pits. Its within-pair order comparison excludes the stockyards. Its image lists use all boxes and all sites. The two directed rankings share a response and are not independent. The last two scripts reproduce location counts and single-image query costs on the earlier archives, with no GPU or internet access.

## From RGB

For this optional check restore cache/chile50/input50.npz according to the sector-evidence instructions. Verify pixel SHA-256 values before using the inputs. Obtain the public [score heads](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md) and the specified Qwen snapshot. Reuse the environment in that guide. Keep the archived score files in a separate copy for comparison. The following examples use new filenames. The Qwen argument is the local snapshot directory.

    python -B plan/paired33/proposal_scores51.py --input cache/chile50/input50.npz --model Qwen3-VL-4B-Instruct --params score-heads.zip --proposals cache/chile50/detect51.npz --save new-predictions.npz

    python -B plan/paired33/directed51.py --input cache/chile50/input50.npz --model Qwen3-VL-4B-Instruct --proposals cache/chile50/detect51.npz --save new-responses.npz

The cached prefix procedure accepts an optional diagnostic: run maskcheck51.py with the same --input, --model and --proposals arguments as above. The directed crop code explicitly supplies an all-ones attention mask. A first diagnostic run without either attention mask or caching returned identical logit pairs for all inputs and was excluded. This implementation's text model can infer separate packed sequences from jumps in multimodal position IDs in that configuration. The archived main scoring procedure uses a cache.

The two-option prompts and token sequences are also inside directed51.npz. Each batch holds 12 boxes, both option orders per box. The duration is implementation-specific. The first pass includes initialization of GPU kernels. The local reproduction scripts for model inference check a quiet interval of 01:00–10:50, and require a GPU supporting bfloat16.

Only regenerating the proposals requires a separate copy of the original detector; see the article's data availability statement. With the verification archive, run

    python -B plan/paired33/proposal51.py --input cache/chile50/input50.npz --params ranked-parameters.zip --save new-proposals.npz

## Sources

The earlier archives contain the source credits and provenance. Chilean sector rectangles derive from [Kahl et al., LAMES](https://arxiv.org/abs/2605.07740) ([dataset card](https://huggingface.co/datasets/maduschek/LAMES), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) by projection, bounding and pairing. The inputs used modified Copernicus Sentinel data (2018–2021). The stored answers are numeric outputs from Qwen/Qwen3-VL-4B-Instruct. No mineral, status or site identity was inferred from these responses.

SHA-256 of proposal-audit.zip: 872708c047bf7363653df150cd30fbc67149a145721b78033e5cb4aa8ff3c98b
