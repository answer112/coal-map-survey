# Coal waste detection | Shape and box overlap

Two checks distinguish overlap of the tight box at a peak from overlap of the patch that it contains. The endpoint test uses an independent interval for each pixel. The realized requests come from frozen image and text responses. These are additional analyses of the original study, developed after inspecting the primary box results.

## Inputs and commands

Extract the [records archive](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) into DATA. Put geometry56.npz and replay.py from the [geometry archive](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) in the same directory. Retain anchored.py, blocks.json, cases.jsonl.gz and the fit-specific folders. Extract this package into a separate directory and run the following commands there. Replace DATA with the combined path. Use Python 3.11 or later, NumPy and SciPy. Leave assertions enabled. The output names should be new.

    python detach61.py DATA check-detach.json --jobs 2
    python shape61.py DATA . clear56 check-clear56.json --jobs 4
    python shape61.py DATA . clear29 check-clear29.json --jobs 4
    python shape61.py DATA . clear47 check-clear47.json --jobs 4
    python shape61.py DATA . buffer56 check-buffer56.json --jobs 4

Compare the JSON objects with detach61.json and run_FIT.json, respectively. The inputs for the three additional fits contain the narrow logit band and reference bits, packed mask indicators, peak indices and row offsets. The two other seeds use exactly the same text responses as clear56. The buffer fit has its own responses. The optional export61.py records the conversion in the original training environment. Replay does not require this exporter, original imagery or model checkpoints.

## Reading the totals

The box and joint policies each use their own prepared windows. The pad comparison uses external two-pixel margins with the joint criterion. Comparisons between update rules are matched within each policy. The key cd pools two requests independently applied to the visual map. Edits are counted once inside the union of the windows for each image and each request. Kept counts edits across the whole tile. Extra counts whole-tile components without an original peak. Same counts preserved initial matches. The finite comparison optimizes the two multipliers within each region for the two known requests together. It does not constrain a future third request. Failure counts refer to unmodified full-amplitude proposals. Only records with an unambiguous peak enter the overlap and window failure counts, which may overlap. Use harm minus fix for the net increase in errors. The seven groups are spatial sensitivity checks and should not be interpreted as independent experiments.

Derived from Dou et al., [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Label masks were converted to band labels, connected components and reference boxes. No source imagery, coordinates of the sites, model weights or individual author records are included.


[Download coal-shape.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-shape.zip) (37,800,023 bytes)

SHA-256 of ZIP

    654bd0caf87cf72844fe650877aa5cd805391c46f07419cf382572da7ca41066

Extract locally. The archive includes SHA256SUMS.txt.
