# Replaying inspection changes in satellite mine detection

Use [the two verification scripts](inspection-replay.zip) to check the released numerical evidence without retraining or downloading model weights. Extract the ZIP in an empty folder and run the commands there. Python 3.11 or higher and NumPy are required. The full check also uses pycocotools. The reference checks ran on Python 3.13.12 and NumPy 2.5.5. Keep Python assertions enabled.

## Quick check for Chile

    python -B check_inspections.py --fetch

This downloads two archives (about 1.5 MB), checks their SHA-256 values, extracts the scripts and saved inputs into a temporary folder and runs the numerical analysis there. It regenerates seven CSV tables after removing their archived copies from the temporary folder. It compares their contents with the original tables after normalizing line endings.

The detector covered both sectors in 19 of 42 site pairs at an intersection over union of at least 0.50. In 10 of the 19, the mean score gap moved toward the pit after changing the target description. The separate two-option test favored pits on 4113 boxes and dumps on 73, with 14 ties. These are responses across 4200 proposals, including background. They do not measure pit classification accuracy.

## Full check across archives

    python -B check_inspections.py --fetch --full

This checks 14 archived downloads in total (about 79 MB). It reruns the [earlier verification kit](https://github.com/answer112/coal-map-survey/blob/8cb08319aaca1f43d94ff9514aa22da109a9b200/inspection-update.md) for 16 tables, builds a separate merged directory and checks 15 additional tables, including the seven above. It replays recorded scores and traces. Wall time on a new device and model inference are separate tests.

| Result to examine | Files under ranked-updates/cache | Interpretation |
| --- | --- | --- |
| Responses on labeled rectangles | chile50/paired50.csv, summary50.csv in the same folder | All 42 pairs, including two stockyards |
| Responses on actual proposals | chile50/proposals51.csv, conditional51.csv | Select the confidence rule and threshold 0.50. Restrict to usable pairs before checking score gaps |
| Sector recovery | chile50/list_summary51.csv, list_hits51.csv | Count sites at a fixed inspection depth for each fit |
| Changed references | paired33/units51lists.csv | 100 of 324 comparisons have net equal to zero. Of these, 89 have same_ids equal to zero |
| Locations | paired33/units51sites.csv | The European components and US grid cells have different units |
| Ordered exchanges | paired33/dynamic51.csv | 432 tasks, 5987 exchanges. The two-endpoint search used 35083 image visits and the old-first search used 35050 |

Downloads are retained in inputs. Supply --archives PATH to change this location. Omit --fetch for offline checks from a complete directory. An existing file with a wrong digest fails the check. All analysis runs in a temporary folder. For editable outputs instead, follow [the proposal guide](https://github.com/answer112/coal-map-survey/blob/280a8132969f0fc8160345403a057a700bf6eb30/proposal-audit.md). Its --prepare merged step requires a new path. It only prepares inputs. Extract the [sectors](https://github.com/answer112/coal-map-survey/blob/7c745a7a4c8130e004243d5dd7177048dcda7560/sector-evidence.md) and proposals ZIPs into merged after that step and keep the ranked-updates directory structure. Run the policies50.py command from the sector guide before units51.py. Use a working copy as the manual scripts overwrite the corresponding CSVs.

## Rechecking source imagery

Follow the sector guide for Chilean pixels. Include tifffile alongside rasterio, Shapely, pyproj, requests and NumPy for independent TIFF validation. Compare the rebuilt model inputs with the original, pinned ledger in the downloaded archive. For example, from the script folder run

    python -B check_inputs.py inputs/sector-evidence.zip merged/ranked-updates/cache/chile50/input50.npz

This reads the 42 RGB hashes and the coordinates of all 84 rectangles from the original archive and compares them with the new pixels, rectangle arrays and image indices. It never trusts a newly written ledger as its reference.

For optional inference, extract [original-heads.zip](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md) into the same merged directory. Keep score-heads.zip compressed. Use the Qwen snapshot and dependencies specified in the original head guide. From merged/ranked-updates use the sector and proposal commands with new output filenames. For the published fixed-candidate analysis use detect51.npz unchanged. Only generating a new set of proposals requires the original detector.

When testing newly generated outputs, work in another copy. Replace cache/chile50/scores50.npz with new-scores.npz, pred51.npz with new-predictions.npz and directed51.npz with new-responses.npz in that folder. If regenerating the detector output as well, pass the *same* new proposal file to both scoring commands and use that file as detect51.npz in the copy. Check ordering and matching box hashes. Run the manual sector and proposal commands there. The automated numerical checks always start from the archived scores.

## Sources and scope

The verification scripts contain no image files, weights or manuscripts. The linked guides document the input data, versions and prior checks. Chilean sector data are derived from [Kahl et al., LAMES](https://huggingface.co/datasets/maduschek/LAMES) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) by projection, bounding and pairing. The analysis uses modified Copernicus Sentinel data (2018–2021). The two-option answers come from Qwen/Qwen3-VL-4B-Instruct. The checks establish numerical reproducibility on stored inputs. They do not establish a gain in detection accuracy or independent validation of the language response.

SHA-256 of inspection-replay.zip is 47d7652e251687de42bbcc0280648b43b5fd3541d9253a6fdcc26ba67ae4a0ca.
