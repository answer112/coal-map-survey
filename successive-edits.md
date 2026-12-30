# Replaying successive edits and fixed-order comparisons

Download [successive-edits.zip](successive-edits.zip). Its SHA-256 digest is

    45c4084cb9825213a732291ab3cabece4cb834b027f3b87fadfad0732def3798

Extract V29. Use Python 3.11 or later and NumPy, assertions enabled. Work in a fresh directory. No earlier download, imagery or model is needed for these checks.

    python -B V29/regtime28/check28.py
    python -B V29/priority29/check29.py
    python -B V29/chain29/sequence.py V29/inputs CHAIN

The first two commands check 18 recorded six-description passes. Each NPZ contains the zero-based window order, the returned alert indicators with unrequested entries set to -1, and all 73 final decisions. The scripts reconstruct the actual query sequence from the saved numerical results and check every selected vote and regional answer. The two elapsed.csv files record separate timing experiments. The first varies the search policy with adjacent bounds. The second varies the historical bounds with a common priority policy. Each series uses three rotations. Stored durations can be summarized without repeating inference.

The third command recomputes the two successive edits at a 0.05 score floor from the twelve-description archive. It writes all candidate scores, selected windows, revealed answers and stopping reasons to CHAIN/decisions.json before comparison with complete regional lists. Compare the digest and summary in CHAIN with V29/chain29/out. Query counts are for the historical images. The initial historical archive and the corresponding current answers are available before each search. The results of earlier edits control ordering only.

For an optional CPU measurement of constructing bounds using visual priors already in memory, keep the [fixed numerical snapshot](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) compressed as repo.zip. Run

    python -B V29/priority29/buildtime.py repo.zip timings.csv

The CPU rerun produces new hardware-dependent times. The original four pairs are in V29/priority29/cpu.csv. The detector weights and source images are separate from this numerical replay.

The historical tables derive from [the regional archive](region-queries.md) and [the two edits](regional-edits.md). EuroMineNet labels and spatial records are from Yu and colleagues, [DOI 10.14278/rodare.4656](https://doi.org/10.14278/rodare.4656), CC BY 4.0. Contains derived results based on modified Copernicus Sentinel data for 2019 and 2024.
