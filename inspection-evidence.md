# Checking sector centers, inspection changes and minimum image counts

[Download inspection-evidence.zip](inspection-evidence.zip). It contains five check scripts and one derived table. It adds to the [31-table verification](https://github.com/answer112/coal-map-survey/blob/f5a99a3df453ed2682c8f619d9097137a2c9897a/inspection-replay.md). It contains no original polygons, imagery or model weights.

## Inputs and setup

Use Python 3.11 or higher, NumPy and enabled assertions. The geographic check uses pyproj and Shapely 2.1 or higher. The extended checks also use the dependencies of the earlier numerical release. Work in a new directory.

1. Follow the [full replay instructions](https://github.com/answer112/coal-map-survey/blob/f5a99a3df453ed2682c8f619d9097137a2c9897a/inspection-replay.md) to populate inputs with 14 archives.
2. From this directory extract inputs/inspection-update.zip here and run the following command. The destination merged must not yet exist.

        python -B ranked-updates/plan/paired33/check_all.py --archives inputs --prepare merged

3. Extract inputs/sector-evidence.zip, inputs/proposal-audit.zip and inspection-evidence.zip into merged, retaining the ranked-updates folder and all prior files.
4. Change to merged/ranked-updates. For the polygon check only, save the [original Chilean sector source](https://raw.githubusercontent.com/maduschek/mine-sector-detection/e3cda707d7d6d100d60ba646e5637f884013a905/LSM_Chile_sectors_class.geojson) as cache/chile50/LSM_Chile_sectors_class.geojson. Keep the file unchanged. The geographic check verifies its SHA-256 before use and overwrites the working copy of cache/chile50/centers52.csv.

## Checks

    python -B plan/paired33/order51.py ../../inputs/proposal-audit.zip
    python -B plan/paired33/sitecheck52.py cache/chile50
    python -B plan/paired33/centers52.py cache/chile50
    python -B plan/paired33/image_ids52.py
    python -B plan/paired33/witness52.py

The first three checks also work by combining just the two Chilean ZIPs and the new scripts. Keep the path to proposal-audit.zip consistent in the first command. The last two need the merged numerical archives. No model inference is involved.

- The A and B logits favor the pit in both orders on 3728 out of 4200 candidate crops. The sign of the averaged, direction-corrected margin favors the pit on 4113. These are different summaries.
- Restricting a comparison to the same 19 sites leaves 11 original 50 km components. The given-rectangle comparison uses changes in the third term only. Full-score order reversals are available only on the detector proposals.
- The polygon check recovers the 10 m image origin from the paired projected envelopes, then tests both the floating-point box center and the center of the actual integer crop. The original polygon at zero-based index 925 self-intersects. The script checks agreement between make_valid and a zero buffer for assigned centers. Both centers fall in the assigned sectors at 17 sites. In these 17 pairs, 16 pits and 16 dumps favor the pit twice.
- Of 324 updates, 100 preserved the match count. In those 100, the set of images containing selected boxes changed 92 times. The matched reference IDs changed 89 times. Both sets changed 85 times.
- The last script checks an offline certificate under independent intervals. It verifies that observations on a shortest recorded path fix the ordered exchanges across all completions, explicitly checking remaining bounds. For 419 tasks this path uses only individually necessary images. In 10 more tasks, two unread endpoints can jointly force an additional exchange if all other images remain unread, so an extra visit is essential. In three tasks the necessary images alone suffice even though every recorded strategy reads more. Summed across 432 tasks the minimum is 35030. First attained the minimum on 389 tasks and incumbent priority on 412. This is a retrospective comparison with the realized scores. An arbitrary new phrase need not be able to produce independent box shifts.

## Credits

See [sector provenance](https://github.com/answer112/coal-map-survey/blob/7c745a7a4c8130e004243d5dd7177048dcda7560/sector-evidence.md) and [proposal provenance](https://github.com/answer112/coal-map-survey/blob/280a8132969f0fc8160345403a057a700bf6eb30/proposal-audit.md). The center table derives from [Kahl et al., LAMES](https://huggingface.co/datasets/maduschek/LAMES), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), through projection, point inclusion and distance calculations. The imagery used modified Copernicus Sentinel data (2018–2021). The language responses are numeric outputs of Qwen/Qwen3-VL-4B-Instruct.

SHA-256 of inspection-evidence.zip is a5e5b5c25fba43923404ba3fd8f2174f224f3b2f0d2e9c8b061604e97ef42381.
