# Coal waste detection | Geometry replay

### Replay the geometric tests on a CPU

Place `replay.py`, `anchored.py`, `geometry56.npz` and `cases.jsonl.gz` together. The verification uses Python, NumPy and SciPy. The original run used Python 3.13.12, NumPy 2.5.5 and SciPy 1.18.1. It requires no imagery, model checkpoint, network access or GPU.

```sh
python replay.py --stem 102
python replay.py
python replay.py --thresholds --controls
```

The first command checks one illustration. The second checks all 911 validation tiles from the primary fit, including tiles without anchors. It reconstructs the visual boxes, verifies the regional maxima and both endpoint boxes at an IoU requirement of 0.5, and tests every constrained region at the next step. It also replays the primary request at full amplitude, at the regional and uniform limits, and with the matched-energy uniform update. It compares **all** component boxes in raster order with the per-image records, including components without an original peak. It checks missing peaks, mergers, low-overlap counts, changed coordinates, pixel additions and removals, and energy on the active band. The final command adds the endpoint and maximality checks at 0.75 and 1.00, all alternative requests and the stored between-request comparisons. Exact agreement is required for boxes, masks' change counts and discrete steps. Floating-point energies and sums of overlaps allow rounding tolerances. A disagreement terminates the run with a nonzero exit code. The `--archive` and `--cases` options accept alternative file locations.

The archive holds the original float32 logits in the closed band from −1 to 1, two packed bit maps for membership in the band and scores above 1, original peak coordinates in row-column order, and float64 token scores before interpolation. The two bit maps use NumPy's default big-bit-first order within each byte along image columns. Offsets delimit each tile's values in row-major order. The token arrays have one 16 × 16 grid per tile and request. The spatial reversal control is computed from the primary grid.

For any allowed update with magnitude at most 1, scores outside this band cannot cross zero. The verifier represents those scores by −2 and +2 and assigns +3 to the original peaks above 1. This retains every threshold comparison used for the certificate and the same peak in each original component. The replay starts at the detector scores and the learned token scores. It does not reproduce model fitting, confidence rankings or label accuracy. Use the original recorded detection scores, matches and pixel counts for those aggregate accuracy statistics.

Derived from Dou et al., [CWDset](https://doi.org/10.5281/zenodo.22950251), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Masks were converted to connected components and boxes. This archive supplies derived predictions, relative pixel boxes, evaluation statistics and compressed score grids. No source imagery or model weights are included.

[Download coal-geometry.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/main/coal-geometry.zip) (41,792,835 bytes)

SHA-256 of ZIP

    42ae962d3b0642241dbcfdcf3bc21bc3d51f66f420b20d952de2cfdc96b36fc6

Extract locally. The archive includes SHA256SUMS.txt.
