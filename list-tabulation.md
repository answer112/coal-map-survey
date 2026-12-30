# Reading the inspection lists by edit type

[Download list-tabulation.zip](list-tabulation.zip) for a table of changes in satellite image membership. It contains one Python script. All inputs were released previously.

Follow the [inspection evidence instructions](https://github.com/answer112/coal-map-survey/blob/f6a15bb3656962d53fcd820692015208965a1f9f/inspection-evidence.md) through the merge step. Extract list-tabulation.zip into the same merged directory, keeping its ranked-updates folder. Run this from merged/ranked-updates with Python 3.11 or later, NumPy and assertions enabled.

    python -B plan/paired33/tabulate53.py

The script reads archived lists, reference assignments, bounding coordinates and query counts. No model, source imagery, original polygons or network access is needed after preparing the inputs.

Compare the revised-score exit policy to keeping the original roster. Ties are comparisons with equal match counts. For each tie compare the set of image IDs with at least one selected box before and after revision. Jaccard similarity is intersection size divided by union size. Count references and image IDs separately. The summary gives totals and per-list medians, without deduplicating repeated fits or edits across lists. Replacing a box in one image need not change the selected images.

At overlap 0.50 all nine ties among the 36 content revisions changed both the image set and the matched annotations. The tie medians were four entering and four leaving images. Among 288 controls there were 91 ties, with medians of two and two. With the stricter overlap 0.75, determine the ties again. There are 98 overall. These need not be the same lists. For each selected roster the script checks that no candidate eligible for multiple references at 0.50 shares any of them with another selected candidate. With this property, deleting recorded matches below 0.75 gives the same coverage set as reapplying the score-ordered matching at the stricter threshold.

## Phrase IDs

T, C and V labels in the text count from one. Public array keys count from zero. The MRSD T2 key in the minimum-visit log is the third target rewrite (T3 in the text). C1 in the archive is C2 in the text, and T1, T3 and V1 in the archive are T2, T4 and V2 in the text. SS is unchanged.

## Other checks

The [31-table replay](https://github.com/answer112/coal-map-survey/blob/f5a99a3df453ed2682c8f619d9097137a2c9897a/inspection-replay.md) checks pinned inputs. The [additional scripts](https://github.com/answer112/coal-map-survey/blob/f6a15bb3656962d53fcd820692015208965a1f9f/inspection-evidence.md) verify the sector centers and the offline image minima. Source attribution follows the original archives.

SHA-256 of list-tabulation.zip is b73129a1615b18347dcc12516ac9ecd67d547bd4a497aa5f7a2b19c7c7d5585e.
