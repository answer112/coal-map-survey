# Sensitivity of changes of merger partners and complete export comparison

Download [coal-checks.zip](./coal-checks.zip). SHA-256 1364256307dce5a327a1b994cd4894eb2862b746fabdf756cc1df88f5c4b0c97. The compact package contains code and derived measurements only. It extends the [comparison of merger partners](https://github.com/answer112/coal-map-survey/blob/de1db6561e33b1232076b0d429b80481b13c9312/coal-prompt-links.md). No imagery, annotation rasters, model weights or manuscripts are included.

## Recalculation in Python 3.10 or later

Extract the zip and run inside the resulting folder. Keep assertions enabled.

    python -I -B study92.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('summary92.json')"

The first pass needs only the standard library. The group codes and results91 are the unaltered files from the preceding comparison. For each pool, default uses the original visual scale and counts all neighboring peaks. At64 and at256 change the minimum area of neighbors alone. Double changes only the visual logit scale in the unrestricted updates. Clear29 and clear47 use their own peak sets and assignments. Each array gives matches, tiles with matches, varying, varying with all links, persistent, varying within at least one listed pair, such records with all links, changed record-pair combinations across all pairs and across the four listed pairs respectively, and absent peaks on at least one prompt.

Cross arrays give record and tile counts in that order for all, complete links, missing links. Edge arrays use interior then boundary. Size arrays use small then large. Contact, tiles and affected_tiles use a positive gap, touching without overlap, and overlap. For a tile the highest applicable category is used. Methods arrays give matches, mean individual IoU, Stable, original differences retained and artificial differences. Readback of every protected record is checked by decoding each set of TIFFs in protected92.py. Each export is computed from the same stored predictions before labels enter measurement. The total counts include repeated pair comparisons.

## Regeneration

Extract [the previous release](https://github.com/answer112/coal-map-survey/blob/d2c67156dd61c0cd53d93c34d2580523a0db212a/coal-local.md) to LOCAL. The [three-map guide](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md) gives the directories DATA (records and geometry together), STABILITY, DIRECT, PAIRS and LIST. Also extract [TRIPLES](https://github.com/answer112/coal-map-survey/blob/72928829ed15ee7a8d1575f7267c35b2563c8016/coal-triples.md), [RECIPIENT](https://github.com/answer112/coal-map-survey/blob/f0607dea5340b6c6d2a9d223ba86b2582c39ab7f/coal-recipient.md), [RETENTION](https://github.com/answer112/coal-map-survey/blob/5fec8d95106a69de2dd51e443b372e7303dadea9/coal-retention.md), [TRACE](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md). Copy screen72.py from [the screening release](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) beside these new scripts. Use NumPy, SciPy and Pillow. VAL and TRAIN denote the original CWDset labels/val and labels/train folders. Use absolute paths and new output names. No training or RGB input is needed for these replays.

To check the held gates for the eight-neighbor analysis, create a new directory CACHE and run the external branch from [STABILITY](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md). Use a fresh output file. Run inside the STABILITY directory, with the indicated paths set to their absolute locations.

    python -B fits69.py DATA PAIRS TRAIN new_held.json --geometry geo69.npz --cases cases69.jsonl.gz --blocks groups69.json --cache CACHE --jobs 3




Extract [SHAPE](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) for the alternative visual fits. Copy the supplied groups81.json and results91.json to a fresh folder DEST. Use the original CWDset images parent directory IMAGES containing train and val folders. The footprint check requires Rasterio and reads only metadata. The first command uses the stored geometry and score grids, the second uses only tile metadata, and the third also needs the original CWDset label rasters.

    python -B changes92.py DATA TRIPLES LIST LOCAL STABILITY SHAPE DEST --jobs 6
    python -B footprints92.py IMAGES groups81.json DEST/contact92.json
    python -B protected92.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN DEST --mode eight --gates CACHE/external.npz --jobs 6
    python -I -B study92.py DEST check2.json

Check the resulting numerical JSON against summary92.json. The third command keeps the older TRACE argument for compatibility. Timing outputs are unused. All sensitivity results are retrospective. No component has been deleted from the raw files by the area sensitivity check.
