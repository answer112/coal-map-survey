# Replaying connections between provisional detections

[Scripts, derived results and compact index](./coal-connection-replay.zip), 131,384 bytes. SHA-256 bdb8641d4b2e214611e3a952bbe585989483ec59728134e95a470b8ca6969e59. Based on research predictions for [CWDset](https://doi.org/10.5281/zenodo.22950251) by Dou et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). These are calculations on provisional detections, not evidence for the actual number of deposits. The archive excludes imagery, annotation grids and trained weights.

## Inputs and entry points

Extract each item below into a separate directory. Keep the per-tile archives inside MAPS compressed.

|Directory|Link and use|
|---|---|
|MAPS|[Initial, raw and separated predictions](https://github.com/answer112/coal-map-survey/blob/87952331f7f15b084d4ecfe03b7cbae9b73001b8/coal-map-readback.md)|
|COMP|[Clipping decisions, footprints, events and map reconstruction](https://github.com/answer112/coal-map-survey/blob/a2c77428005fe93612b41431a4cfdc38d4e6d9a5/coal-components.md)|
|QUERY|[Initial detections and spatial contacts](https://github.com/answer112/coal-map-survey/blob/0c82111de4d21f4856dc63c6d6d8042856c03e52/coal-first-query.md)|
|READER|[Selections and group assignments](https://github.com/answer112/coal-map-survey/blob/ae0a818b0d196a0f76ada7cf47dd26b0d6701127/coal-clip-reader.md)|
|LOC|[Original sites and additional pixels](https://github.com/answer112/coal-map-survey/blob/5c25e2c4eaaca80317e292d3cd4686ee7eb1d914/coal-location-checks.md)|
|WORDS|[Alternative prompt responses](https://github.com/answer112/coal-map-survey/blob/0f9405d7da5493b8f518251f13dd8d2df4136200/coal-matched-words.md)|

From this release directory, substitute the absolute paths for these names. Python 3.10 or newer suffices to recompute the counts from files. Use the regular interpreter with assertions enabled.

    python -I -B summary115.py . COMP QUERY LOC READER again.json
    python -I -B -c "import json,pathlib as p; r=lambda name:json.loads(p.Path(name).read_text()); assert r('again.json')==r('results115.json')"

For the remaining commands use the environment in COMP with NumPy, SciPy, Rasterio and Pillow. Use a new folder CLIP. The map reader in package115.py needs only the packet and CLIP after writing the packet. The byte comparison verifies the supplied index.

    python -B COMP/rebuild111.py MAPS --out CLIP --jobs 6
    python -B package115.py . regenerated.bin CLIP
    python -I -B -c "from pathlib import Path; assert Path('regenerated.bin').read_bytes()==Path('connections.bin').read_bytes()"
    python -B example115.py MAPS CLIP .
    python -B enumerate115.py

For independent reconstruction supply the DATA and STABILITY directories from the component guide, and LABELS with val and train subfolders holding the original annotations. Use a new directory OUT. Compare the four per-pool JSON results as parsed objects. Predicted merger events and clipped decisions come from COMP. No annotation is used to choose a route.

    python -B restore115.py MAPS COMP DATA STABILITY LABELS OUT --jobs 6
    python -B diagnostics115.py MAPS COMP DATA STABILITY WORDS LABELS OUT --jobs 6
    python -I -B summary115.py OUT COMP QUERY LOC READER rebuilt.json

## Interpreting the results

In results115.json select both, main or held, then all, isolated or greedy. In replay, P, J and X use the initial detector, Joint and Clip. Cross uses another raw description that retains both peaks separately. For each array read the total, cumulative number reachable at 1, 4, 16, 64 cells, positive compulsory count, unique solution count, ties with the most favorable shortest spatial path, sum of costs, background cells in those sets, sum of union sizes, sum of compulsory sizes, compulsory background cells, spatial paths reaching 4, 16 and 64, visual ranking reaching 1, 4, 16, 64 and each case's own minimum, and largest required budget. The layer field counts peak labels at each endpoint. Background means either endpoint lies outside the reference annotation union. The word controls report number of original occurrences, road total, intersection with roads, book total, intersection with books and intersection of all three. Intersections require the same layer and pair on the same tile.

Groups and cross report record totals followed by original sites, Raw/J Site and Intact, Clip Site and Intact, fixed-pair reference check, changed partners, any merger, absent peak, initial score at least 0.90, direct selection and any passing pair. Cross keys combine initial match (1 or 0) and partner history (0 never, 1 fixed, 2 variable). Split reports two-peak events, distinct pairs, strict match differences from single components and repeated initial masks, then the mean change from initial masks with equal weight per pair.

The files links-main.json and links-held.json give each layer index (zero-based), ordered peak IDs (one-based), endpoint label class, interior flag, two-peak indicator, missing endpoints and the results by reference. An integer key identifies an alternative raw layer. Pixel indices are zero-based in row-major order on a 512 by 512 tile. The P, J, X and alternative cases all restrict the path to the connected raw component. A solution can visit additional peaks. The optional 47,906-byte connections.bin carries just one minimum solution for each Clip query, mandatory bits and union counts. It does not certify uniqueness without access to the source maps.

For initial errors in a restoration from P, selected pixels were initially background, so reference foreground indicates a missed pixel and there are no initial false positives among these additions. A restored connection can recover a wrong prediction. The path budget does not measure human effort.
