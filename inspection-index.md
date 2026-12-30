# Verification index for satellite mine inspection lists

The linked records use fixed commits. The older area survey is a separate analysis. Start with the smallest check appropriate for the question.

| Purpose | What to use | Access |
| --- | --- | --- |
| Read the 324 recorded comparisons and their summaries | [Two CSV files and one script](inspection-index.zip) | Public, no other download needed to inspect the CSV files |
| Verify Chilean margins or the main numerical results | [Seven-table and 31-table checks](https://github.com/answer112/coal-map-survey/blob/f5a99a3df453ed2682c8f619d9097137a2c9897a/inspection-replay.md) | Public. Requires Python and NumPy, plus pycocotools for the full check |
| Verify image-query minima and sector tests | [Additional verification](https://github.com/answer112/coal-map-survey/blob/f6a15bb3656962d53fcd820692015208965a1f9f/inspection-evidence.md) | Public. For original polygons follow the pinned LAMES link in the guide |
| Verify the two overlap thresholds | [List summary](https://github.com/answer112/coal-map-survey/blob/6cf62fb2b3e91ebaa692d0e09c0b81395352b025/list-tabulation.md) | Public. Use verify_lists53.py, which checks all eligible boxes |
| Compare changed, entered and removed images and European matches | [Image and reference counts](https://github.com/answer112/coal-map-survey/blob/3d737da16c3217096893e23495653bd335804fab/coverage-counts.md) | Public. Uses stored lists, boxes and scores |
| Check sectors and language responses | [Sector data](https://github.com/answer112/coal-map-survey/blob/7c745a7a4c8130e004243d5dd7177048dcda7560/sector-evidence.md) and [proposals](https://github.com/answer112/coal-map-survey/blob/280a8132969f0fc8160345403a057a700bf6eb30/proposal-audit.md) | Public derived records. Retrieve imagery separately from the listed sources |
| Run language and ranking queries on archived proposals | [Fitted heads](https://github.com/answer112/coal-map-survey/blob/8685691f8563d574d10ae57919fea9f3e1e74c53/original-heads.md) and [RGB instructions](https://github.com/answer112/coal-map-survey/blob/a8657c69d81ac6a6f06f936422865679d6a6875a/input-check.md) | Three original fitted heads are public. Supply source RGB and the designated Qwen checkpoint |
| Regenerate detector proposals from imagery | [Detector implementation](https://github.com/answer112/coal-map-survey/blob/189474573154078028c5ac94262f6f0293e2bb11/mine-detection-v1.md) | Code is public. The trained detector is separate because it contains pretrained layers. Request verification through the corresponding author as described in the article |
| Check earlier moving-box runs | [Earlier records](https://github.com/answer112/coal-map-survey/blob/a51f55d4c806931d623f63e222812e51025163a1/verification-kit.md) | Joint v1 parameters are separate from the fixed-box analysis and available for private verification |

## Reading the two CSV files

The ZIP includes ranked-updates/cache/paired33/per_list54.csv and strata54.csv. Image turnover compares the images selected by the revised-score policy with the original selection at a cap of five substitutions among 100 boxes. Each entry is a task outcome, not a new mine. Source attribution and data terms follow the linked releases.

- The per-list file has 324 rows. Each has an archive, side, edit role, edit family, archived key, fit, actual number of substitutions, equal-match-count flag at IoU 0.50, entering and leaving images, and lost and gained reference IDs as counts. Keys with numeric suffixes start at zero. In the text the corresponding numbering starts at one.
- The summaries have 217 nonempty groups. An all entry pools that field. The ties field is all for unrestricted match counts and 1 for equal-count lists. The changed field counts lists with any difference in selected image membership. Histogram entries from left to right give numbers of lists with zero, one, two and so on, using at least six bins. The summaries overlap. Never add their rows as independent observations.
- The actual number of substitutions is itself an outcome. Conditioning on five substitutions is a descriptive check. Likewise equal counts do not imply equal locations. On all updates the median number of entering images is three for both the 36 content changes and 288 controls.

## Regenerating the files

Follow the [merge instructions](https://github.com/answer112/coal-map-survey/blob/f6a15bb3656962d53fcd820692015208965a1f9f/inspection-evidence.md) through the archive preparation step. Extract only the plan folder from inside this ZIP's ranked-updates folder into merged/ranked-updates. Keep the two reference CSVs separate. Run from merged/ranked-updates using Python 3.11 or later and NumPy, with assertions enabled.

    python -B plan/paired33/strata54.py

The script opens new CSV files exclusively. If the destination already contains either file, use a fresh working copy. It reads only recorded decisions and image offsets. No original imagery, detector, external service or GPU is used. The source data are credited in the linked releases.

SHA-256 of inspection-index.zip is 72f24975bc332072ee3c38c458637abeb4c3771ab5511dc4f3e64b2e36ad7363.
