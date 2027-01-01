# How often do prompts change which detections merge?

Download [coal-prompt-links.zip](./coal-prompt-links.zip). SHA-256 87c32fdf757ee855eea970d1d4f082f84e51a5eaa0e8c84eaf0cc0f010d36421. The files contain code, study design and derived numerical records only. This retrospective comparison uses the eight-neighbor results of the [adjacency archive](https://github.com/answer112/coal-map-survey/blob/24ccaaf9778dddf9ff8fa7e7f7d05c1a10d045d2/coal-adjacency.md). There are no satellite images, training weights or annotation rasters.

## Record and group measurements

Extract the zip and run the following inside that folder with Python 3.10 or later. This calculation needs only the standard library.

    python -I -B partners91.py . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results91.json')"

The eight, mergers and groups81 inputs come unchanged from the adjacency archive. The zero-gap grouping in blocks.json comes from [the original records](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md). Singleton groups give 243 development tiles separated from the other development footprints.

Full and Window index the classification of mergers. For an initially matched peak, the neighbors on a prompt are all other initial peaks sharing its component on that prompt. No matched peak was absent here. Hist counts records by number of nonempty sets from zero through eight. Vary8 and same8 split the last column by whether the partners ever differ across the eight layers. Dynamic counts records with any change of partners. Hidden requires all links and a failed peak check. By_pair lists the counts in lexicographic order on the 28 unordered prompt pairs. By_record gives tile, component ID in the initial binary map, partner category, number of prompts with a merger, number of pairs with changed partners, and hidden status. Exceptions lists tile, initial ID and number of incorrect peak memberships in cases with no merger.

For both classifications the compared IoU values follow the same outputs. Average and Stable use P, Full, Independent and Joint in that order. Passing omits P. Modified gives Joint minus P, Joint minus Full and Joint minus Independent. Each entry reports the paired mean difference, improved count, worsened count and ties. Record averages use all eight layers and their assigned reference from the initial map.

## Two examples

Case1039 and case2971 give peak memberships and all 36 intersection and union counts for a specific record under Full and Joint. Index 0 denotes the initial map. The remaining eight entries follow the prompts in row order. The arrays record only derived measurements. To reconstruct these from the earlier grids, place records88.py from [the identity archive](https://github.com/answer112/coal-map-survey/blob/8fbfd225f3bf3cb5efb85fa324f707f618bd86fd/coal-identity.md) and screen72.py beside case91.py. Follow the [directory setup](https://github.com/answer112/coal-map-survey/blob/24ccaaf9778dddf9ff8fa7e7f7d05c1a10d045d2/coal-adjacency.md) through the eight-prompt inputs. Code for the two examples uses NumPy, SciPy and Pillow. Rasterio is optional and needed only for locally generating polygon coordinates.

    python -B case91.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN check1039.json --stem 1039
    python -B case91.py DATA STABILITY DIRECT TRIPLES RECIPIENT RETENTION PAIRS LIST LOCAL TRACE/panel66.json VAL TRAIN check2971.json --stem 2971

Compare the JSON content with the corresponding case files. The optional --geometry switch accepts a local JSON destination for plotting the fourth prompt. Coordinates are in original tile pixels.
