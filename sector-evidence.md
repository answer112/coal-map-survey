# Checking changes in inspection lists and the responses of labeled mine sectors

[Download sector-evidence.zip](sector-evidence.zip). The package contains scripts, selected scene identifiers, derived rectangles, fitted model outputs, numerical tables and provenance. No pixels, polygons, trained model files or original detector weights are included. Use Python 3.11 with NumPy, keeping assertions enabled.

## Chilean sector check alone

Extract the ZIP to a new folder, enter ranked-updates and run

    python -B plan/paired33/sector_changes50.py cache/chile50

This regenerates summary50.csv and paired50.csv from scores50.npz and the selection ledger. The two rectangles are supplied at probability 0.5 to isolate changes in pair 3. The class names are independent of this model. They do not indicate coal. OO is the original contrast between the two boxes. Other single quantities are changes relative to OO. U1 and T1 refer to the first control in each family (stored as U0 and T0 in the prior archive). The local analysis plan predates scoring of these Chilean inputs but followed other analyses. It is not a public preregistration.

Credit: M. Kahl, Z. Chen, S. Saha, M. Kochupillai, L. Kondmann and X. X. Zhu, [LAMES](https://arxiv.org/abs/2605.07740), [dataset card](https://huggingface.co/datasets/maduschek/LAMES), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The reference data were converted to pairs of bounding rectangles, with one pair per eligible name prefix. Use the [exact source file](https://raw.githubusercontent.com/maduschek/mine-sector-detection/e3cda707d7d6d100d60ba646e5637f884013a905/LSM_Chile_sectors_class.geojson), saved unchanged as cache/chile50/LSM_Chile_sectors_class.geojson. Its SHA-256 is ee317e7e56a8fbf68588f656d0e6179ac67a75fbe57421e56120cf688156800c. The raw GitHub file has 1,204 entries. Use the file counts and tags, which differ slightly from the dataset card. Coordinates are derived from Copernicus Sentinel-2 L2A and LAMES. This work uses modified Copernicus Sentinel data (2018–2021). Scene dates, candidate catalogs, sources and SHA-256 for each selected 512 by 512 RGB crop are in cache/chile50. The 42 crops use 29 scenes, with seven overlapping pairs.

To retrieve pixels from source, work in a separate copy. Install Shapely, pyproj, requests and rasterio in addition to NumPy. Keep the archived catalog folder to replay original choices and keep a copy of ledger50.json for hash comparison.

    python -B plan/paired33/sector_pairs50.py cache/chile50/LSM_Chile_sectors_class.geojson cache/chile50/pairs50.json
    python -B plan/paired33/sector_frames50.py cache/chile50
    python -B plan/paired33/validate_sectors50.py cache/chile50

Check all 42 RGB hashes against the original ledger. A connection failure may change a selection. To repeat the public catalog search separately, call sector_catalog50.py with cache/chile50/pairs50.json and a new output directory. The catalog may subsequently change.

## Cross-archive policies and European site counts

Download the [fixed-candidate verification kit](https://github.com/answer112/coal-map-survey/blob/8cb08319aaca1f43d94ff9514aa22da109a9b200/inspection-update.md). From its extraction folder run

    python -B ranked-updates/plan/paired33/check_all.py --fetch --archives inputs --prepare merged

Extract sector-evidence.zip into merged, keeping both sets of files. Enter merged/ranked-updates. The commands below regenerate two additional tables from the prior public score archives.

    python -B plan/paired33/policies50.py
    python -B plan/paired33/eurosize50.py

The former produces 972 rows for 324 fixed lists under three rules. Repeated edits carry repeated reference IDs. The latter assigns matches across the European archive before summarizing the results by site and size. The source credits in the numerical archives apply also to the derived tables.

## Optional image rerun

Use the environment specified in the [original head guide](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md). In addition to the merged files, extract original-heads.zip under merged and restore cache/chile50/input50.npz using the instructions above. Keep the saved score-heads.zip compressed. In merged/ranked-updates run the following with the path to the specified local Qwen3-VL-4B-Instruct snapshot.

    python -B plan/paired33/sector_score50.py --input cache/chile50/input50.npz --model Qwen3-VL-4B-Instruct --params score-heads.zip --save new-scores.npz

Compare the six output arrays OO, SO, OS, SS, U1 and T1 to the archived arrays. Metadata and runtime environment can vary. For the optional timing runs use the commands in the verification kit. The original GPU entry points avoid 01:00 to 10:50 local time. To specify your own quiet interval on your workstation, replace the script name, for example plan/paired33/live49.py, by plan/paired33/time_window50.py live49 --start 23:00 --end 08:00 and keep the remaining arguments. The wrapper accepts live48, live49 or sector_score50.

SHA-256 of sector-evidence.zip: f649645098b1279176410f919a156530c310af1a171c6ee6443827c5c67d3f07
