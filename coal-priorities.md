# Reproducing the eight-description comparison and all inspection budgets

Download [coal-priorities.zip](./coal-priorities.zip). SHA-256 d8736870d5ea59de7b0a710d995f65b44f8bad0367115272be52d0a29016d149. This archive contains the four per-tile measurement files needed to compare the four export rules, viewer veto and update on the original eight descriptions. It includes no source imagery, reference rasters or weights.

## One-directory numerical replay

Extract the file and run the following commands in the extracted folder with Python 3.10 or later and its standard library. Leave assertions on.

    python -I -B summary87.py . . check.json
    python -I -B -c "import json,pathlib as p; r=lambda x:json.loads(p.Path(x).read_text()); assert r('check.json')==r('results87.json')"

The first directory contains eight-main.json and eight-held.json, identical to those in the [queue study](https://github.com/answer112/coal-map-survey/blob/496327e5e058226b7d75578b09d8041cb0a0014b/coal-queues.md). The second contains primary-main.json and primary-held.json from the [extension study](https://github.com/answer112/coal-map-survey/blob/8dc9b26181ac4f64485491e39412ba51b4eaa0e8/coal-extension.md). These links also give the inputs and commands for the longer replay from score grids and CWDset labels. All four files are included for the short replay. The script checks that the Independent and Joint event data for the two sources agree before tabulation.

## How to read results87.json

Main and held each have thresholds of 64 and 16. Fixed is Fixed list. Single is Independent. Bank is Joint pruning. Panel uses a common choice of whole footprint per peak across eight descriptions. Veto masks conflicts in differences only. Expanded uses the original 28 comparisons after joint cleanup of fourteen descriptions.

- Visible includes artificial differences. Supported requires a sufficiently large connected patch of direct differences supported by an original path. Pixels counts all supported pixel comparisons. Net gives the signed error change against the repeated initial mask over all windows and then near matches. The veto does not alter the underlying maps.
- Eligible gives Pass, In, partial overlap, contact with another annotation only or in combination with background but without contact with the assigned one, and background alone. Hit equals In plus partial overlap. The largest qualifying patch represents a detection. Each vs_joint gives those five counts for method-only and Joint-only sets, followed by their common Pass count.
- Each comparison lists area and score order in turn. Vulnerable counts earlier candidates on tiles with introduced differences (repair) or with changed old detection masks (extension). The number of records with changed largest area is reported separately. For the selected budgets, moves tabulates signed rank shifts among shared entries. The one_step_same_area field counts shared entries moving up one place with no area change at the longer inspection budget.
- Values row K-1 gives the number of replacements, net change in Pass, net change in Hit and net change in In for a list of length K. Each corresponding range contains the minimum, maximum and number of nonzero results. Each budget from 1 to the shorter queue length is included. These nested lists are not independent samples.

The sums and examples are descriptive. They reuse predictions on the same images. No new images or manual inspection results enter these calculations.
