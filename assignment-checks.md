# Updating mine assignments after a text revision

The two outputs serve different purposes. A scored ranking includes every retained detection in revised order with its score. An exchange record identifies each departing and incoming detection and gives the revised scores of both. Applying its pairs to the old assignments recovers the selected set at every permitted number of substitutions. It does not give the revised order of unchanged assignments.

## Recheck stored scores and timings on the CPU

Get the ten numerical archives listed in the [input and ranking index](https://github.com/answer112/coal-map-survey/blob/a8657c69d81ac6a6f06f936422865679d6a6875a/input-check.md) and [assignment-checks.zip](assignment-checks.zip). Check their digests and merge the ranked-updates directories into one empty folder. No trained weights, imagery or GPU are needed for these commands. Keep assertions on. Use Python 3.11 or later, NumPy and pycocotools. From ranked-updates run:

    python -B plan/paired33/scope48.py
    python -B plan/paired33/ring48.py
    python -B plan/paired33/tiny48.py
    python -B plan/paired33/swap48.py
    python -B plan/paired33/verify48.py

The output is eleven CSV files under cache/paired33. Compare with the archived files. The first two commands check advance membership by editable pair and the support of European context rings. The third enumerates the small exchange instances, exact answers and minimum certificates. The fourth replays all 432 joint searches and 12 single fits, including the control that drops old boxes in original order. The last command independently checks the nine timed traces against saved full scores. Each recorded digest covers the visited image IDs and complete logit blocks in order. This CPU procedure checks the recorded results without remeasuring latency.

## Recheck from the image archive

[Get the three original score heads and full instructions](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md). Extract original-heads.zip into the same folder. Leave score-heads.zip compressed. Use the same MRSD test archive and Qwen snapshot as in that guide. With the specified runtime and GPU, from ranked-updates run the command on one line with local paths. Use a fresh output file. As configured the timing script pauses work by exiting from 01:00 through 10:49 local time.

    python -B plan/paired33/live48.py --images mine_object_detection.zip --model Qwen3-VL-4B-Instruct --params score-heads.zip --save timed.json

This script reproduces the timed joint edit of pair 3, from the saved old terms and fixed proposals. Paths named path, both and first denote the full scored lists, independent lazy retrieval of both groups and the first unresolved exchange. Each run rebuilds the visual prefix once per visited image and decodes two suffixes. Every visited score must equal the saved reference. A different device or software stack may fail this check. Timings are device-specific. To try other phrases from RGB, use original48.py as described in the fitted-head guide.

The inputs are credited in the linked archives. The European analysis uses EuroMineNet. Contains modified Copernicus Sentinel data. No images, personal information or model weights are included here.

[Download numerical checks](assignment-checks.zip) · SHA-256 e2f015f8ecd3d425225fb2a49dd4394cffb9a362e5217730f2f52e491f30503e
