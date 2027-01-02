# Reading a clipped footprint from categorical maps

[Download the checks, code and derived records](./coal-clip-reader.zip) (178,631 bytes, SHA-256 e6926f6429609d38e7382f6c8922292fb3b6f0bcf09af0132d4ff7e83ef28c25). Based on [CWDset](https://doi.org/10.5281/zenodo.22950251), Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We used the labels to calculate overlaps and changed the request vocabulary in two controls. The archive contains no imagery, reference masks or pretrained weights.

### Query the files

Extract the [prediction package](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md) as MAPS and the [component package](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md) as COMPONENTS. Use absolute paths and a fresh OUT. With NumPy, SciPy and Rasterio run the following in this archive. Keep Python assertions enabled.

    python -B COMPONENTS/rebuild111.py MAPS --out OUT --jobs 4
    python -B query112.py OUT --tile held/1650
    python -B query112.py OUT --jobs 4 --check .

The first command builds the Clip files. The second reads only the eight GeoTIFFs of one tile. For each record it prints the largest visible area and pair index, the supported area on that first patch, the independently selected supported pair index and area, and the first pixel of each of the two supported pieces (zero-based row and column). Pair indices follow ascending combinations starting at zero. A missing pair is -1. The last command compares selections with the records only after every tile has been processed. Expect 10,768 rasters, 4,086 records and counts 604, 505 and 528.

### Recompute the summaries

For the first command use the extracted [fixed-pair archive](https://github.com/answer112/coal-map-survey/blob/cc6450dc96035b81bf909568e46316d444968bd4/coal-reader-tests.md) as TESTS. For the second use the extracted [first-query archive](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md) as ORIGINAL. No images or external libraries are needed here.

    python -I -B audit112.py COMPONENTS TESTS one.json
    python -I -B summary112.py . COMPONENTS ORIGINAL two.json
    python -I -B -c "import json,pathlib as p; f=lambda x:json.loads(p.Path(x).read_text()); assert f('one.json')==f('audit112.json'); assert f('two.json')==f('results112.json')"

In audit112 the four words rows give record count, raw area screen, path area screen, positive overlap, half IoU, half IoU with 64 cells and empty patches. The event deltas give gains, ties, losses, net matches and net unmatched predictions. Deletion keys identify the spatial group omitted in the indicated cohort only. Choices refer to whole stacks. A selected stack can still have the same match state as its fallback.

In results112 each counts row starts with records, chosen stacks, supported pixel-pair count and visible sites. Two seven-field blocks follow for the supported part of that first visible choice and for independent selection by support. Each gives sites, sites touching the assigned label, sites inside, reference passes, sites with an initial error, area and initially erroneous cells. The fixed row gives coal choices, empty substitutions, area screen, overlap, half IoU and half IoU with area screen. The overlap row gives starting sites, surviving sites, direct selections, additional detections, same pair as the starting site, fixed passes, direct passes, common passes, changed pair among retained sites and changed area among retained sites. For the mask totals, compare each request with one copy of the initial masks.

### Rebuild scores

Use the same inputs as the bottom section of the component package. WORDS is the [matched token package](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md) with main97.npz and held97.npz. Use the original labels for evaluation. The three vocabularies reuse the same visual and planning parameters. The strict mask scores allow rematching in each layer.

    python -B reader112.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --gates CACHE/external.npz --jobs 6 --controls WORDS

Compare reader-main.json and reader-held.json with the downloads. Each row gives initial assigned component number, its area and edge flag, then coal, roads and books results. Each contains the source bit, supported total, visible area and pair, outcome on that patch, direct pair and outcome, area and intersection on the fixed coal pair. Outcomes list supported area, overlap with the assigned component, reference eligibility and initial errors. The archived detections are provisional. Different wording can change a patch without improving its accuracy.
