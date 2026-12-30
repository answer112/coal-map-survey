# Image turnover and the balance of lost and added matches

[Download coverage-counts.zip](coverage-counts.zip). Use the inputs in [list tabulation](https://github.com/answer112/coal-map-survey/blob/6cf62fb2b3e91ebaa692d0e09c0b81395352b025/list-tabulation.md) and the [merge instructions](https://github.com/answer112/coal-map-survey/blob/f6a15bb3656962d53fcd820692015208965a1f9f/inspection-evidence.md). Extract coverage-counts.zip into merged and enter merged/ranked-updates. With Python 3.11 or later, NumPy and pycocotools installed, run

    python -B plan/paired33/turnover54.py

The script reads the existing top-100 inspection lists and candidate scores. It uses no new model calls, timing or sampling. It compares each revised-score exit policy with the original list. A new image is one absent from the original selection. An image can leave without any new image entering.

The first seven lines identify controls where the image set changed without any change in matched reference IDs. All are in GSCM. Four introduced image 21 and three only removed images. The printed edit keys and image indices are zero-based.

The main output gives separate binary flags for content revisions (1) versus controls (0), restriction to five actual substitutions, and restriction to equal numbers of matches. Without either restriction, the median number of new images is three for both content revisions and controls. Comparisons within only equal-count lists are conditional summaries. Neither the number of selected images nor the number of boxes is a count of independent mines.

The European check reuses the archived top-100 definition and component matching of eurosize50.py. A matched unit is a fit and a tile-local reference ID. The four lines compare successive stages and the endpoints directly. The last five numbers are the old and new counts, losses, additions and net change. Losses may reverse across stages. Directly comparing raw detections with unrestricted SS yields 48 losses, 20 additions and a net decrease of 28.

[Earlier table checks](https://github.com/answer112/coal-map-survey/blob/f5a99a3df453ed2682c8f619d9097137a2c9897a/inspection-replay.md) and [Chile and search checks](https://github.com/answer112/coal-map-survey/blob/f6a15bb3656962d53fcd820692015208965a1f9f/inspection-evidence.md) use the same underlying numerical archives. The original data attribution and conditions apply.

SHA-256 of coverage-counts.zip is 88fedd03be846b1e07acbe830bc726d0f72840521dd85ccb0889421f141e5c4b.
