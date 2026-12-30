# Cross-checking regional decisions after changing a detector description

[Download regional-edits.zip](regional-edits.zip). Its SHA-256 digest is

    84d6585afd24d4e18f67d393a4437e11f486cd82be0c087e1dbdcdc105972975

Use Python 3.11 with NumPy and assertions enabled. Keep the [input snapshot](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) compressed as repo.zip. Extract both [region-queries.zip](https://github.com/answer112/coal-map-survey/blob/89f4ee97f211f2aa38c711b701fac2421eebfe10/region-queries.md) and regional-edits.zip next to it. In a fresh directory run

    python -B V25/replay.py repo.zip OUT25
    python -B V26/replay.py repo.zip V25 OUT25 OUT26

If OUT25 already exists from the first command, start at the second line. A new OUT26 is required. The second line only uses numerical data and the previously released scripts. No GPU, remote service, satellite imagery or model weights are required. It does not repeat neural inference.

- edit compares the two prompt revisions under four output filters. In each case it fixes the current results within the comparison. summary.csv flags regions when a fragment has an alert. g_summary.csv requires a historical hit and no current match anywhere in that region for the same fit. The two rules request different answers. See the local README for all fields and call-order conventions.
- map counts false alerts by fragment multiplicity and region area, identifies historical misses, and checks the two regional rules for both execution schedules of the original scope change.
- geo counts retained pixels across five reference positions and nine thresholds. The cutoff column uses the strict condition that the fraction retained falls below this percentage. Coordinates outside the site count as zero. In coordinates.csv, the term fixed means that historical boxes are held fixed while the scores change.
- manifest.csv checks the regenerated tables, with line endings normalized to LF. reference contains selected counts for direct inspection. The two edit conditions revisit the same sites, models and map labels.

Regional inputs use [EuroMineNet](https://doi.org/10.14278/rodare.4656), Yu and colleagues (CC BY 4.0), with modified Copernicus Sentinel data from 2019 and 2024. A change in map correspondence does not establish a physical change in mine status.
