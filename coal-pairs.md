# Coal waste detections | Selecting two compatible footprints per record

A fixed list supports a stream of later requests. If the two requests are already known, each record can use either the fixed-list pair or a locally admissible pair of overlay components. A directed edge means that taking one alternative also requires taking another. A maximum weight closure chooses among these proposals. The output is specific to a pair. It does not define a new segmentation for a single phrase used with arbitrary partners.

## Start here

Extract this archive and open **review-records.html** locally in a browser. It works offline. Switch between the two prompts for tiles 1741 and 2989. The first example shows a merger, the second an indirect change of five pixels. The controls recalculate the matched-record comparison for the first pair, six other pairs and their pooled results at thresholds 1, 16 and 64. The embedded arrays are derived predictions and counts. The viewer does not run a model.

For a check from the 19,194 individual record comparisons and selected alternatives, run this from inside the extracted directory with Python 3.13 and NumPy. Keep assertions enabled and use fresh output paths.

    python -B events64.py . checked-events.json

Compare the decoded output with events64.json. Records without a separate detection in both requests contribute no individual differences. The threshold counts require the original match twice and no indirect changes. They are distinct from new greedy assignments used to measure AP. The check uses the stored decisions. To recompute the decisions themselves, follow the next section.

## Reproduce the primary comparison from numerical model outputs

Use NumPy and SciPy. Extract [records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Add geometry56.npz and replay.py from [geometry](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) to DATA. Extract the [fixed list](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) to LIST. Use the scripts in this directory. Replace DATA and LIST with the respective paths. The directory OUT must be new. The two larger jobs can take several minutes.

    python -B records64.py DATA LIST OUT --jobs 3
    python -B closure64.py DATA LIST OUT/closure64.json --jobs 5
    python -B events64.py OUT OUT/events64.json
    python -B order64.py DATA LIST/new63.npz LIST/masks63.npz LIST/band59.npz LIST/control63.json OUT/order64.json --jobs 6

Compare JSON by value, allowing for the order of dictionary keys. Use the supplied masks or reproduce them with build63.py in the fixed-list instructions. To repeat the other three visual fits, also extract the [footprint](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) inputs to SHAPE and the [comparison](https://github.com/answer112/coal-map-survey/blob/7e5e96eef85707f287df4a65cd35a882bd53e421/coal-comparison.md) inputs to GATE. SHAPE should contain band59.npz, clear29.npz, clear47.npz and buffer56.npz. GATE should contain vision62.npz and run_*.json. This stage recomputes gates for both ordering methods. Lower the worker count on machines with less memory.

    python -B pairedfits64.py DATA SHAPE GATE OUT/pairedfits64.json --jobs 6

## File guide

- records64.jsonl.gz holds one row per record and pair. Peak numbers start at 1. Pair 0 is the earlier comparison C/D. Pairs 1 through 6 follow phrases63.json in LIST. The data include initial match status, reference edge contact for matches, and direct and indirect changes. The grouped summaries and reasons for raw failures are in records64.json.
- closure64.json contains counts by spatial group, scores and selection bits. Coal uses the text-ordered overlay and fixed list, vision uses the image order for both, raw uses window copies and the fixed list, direct uses window copies and the unchanged records, and start uses the text overlay and unchanged records. Alternatives come from full-tile labels. A record chooses the same source for both requests. Exhaustive checks refer to binary assignments on small graphs.
- events64.json combines the flags and record data to check the record-level counts. Only the original reference assignment is used. The entries in closure64.json under accuracy use rematched boxes and the original detection scores.
- order64.json compares orders at equal numbers of admitted pixels per region and without truncation. pairedfits64.json checks sensitivity to the visual model for C/D. All additional validation uses the same sites.
- Pair64.json and Member63.json are derived cell contours. Coordinates follow the original tiles, with half-open boxes and x before y. The source imagery and fitted encoders are absent.

CWDset is by Dou et al. ([Zenodo](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). These are derived numerical masks, comparisons and study code. See the linked records archive for original model inputs and data provenance.


[Download coal-pairs.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-pairs.zip) (647,614 bytes)

SHA-256 of ZIP

    0ffe47aef68566382bae0b3d110ed88123efb4593bb42b6950b606650632e8d0

Extract locally. The archive includes SHA256SUMS.txt.
