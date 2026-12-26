# Survey replay for satellite maps near coal mines

This compact release tests how one map affects the choice of survey blocks and the adjustment of a mining-area estimate. It contains native predictions and aggregated inventory fractions for 138 windows. The target is the area recorded in a specified inventory. An empty intersection means no record. All map translations are controlled perturbations.

## Run offline

Download the repository as a ZIP and extract it. In a Python 3.10 or newer environment with NumPy, run the following command from the extracted directory.

```sh
python -B replay.py
```

The program reads core.npz without pickle, checks its SHA-256, builds both trees and verifies key numerical results. It creates CSV files in rebuilt/. Rerunning replaces those generated CSVs. No model weights, GPU, network or paper source are needed. See [DATA.md](DATA.md) for field definitions, sources and usage terms. The implementation starts from fixed predictions. Image acquisition, model fitting and auxiliary baselines are outside the scope of this compact release.

## Results to check

The columns D, H and F use image ranking with adjustment coefficients 0, 0.5 and 1. The Center column uses distance ranking without adjustment. CenterFull applies the map to that same distance order with coefficient 1. The units of all variances are squared fractions multiplied by one million. A negative percentage indicates lower variance than the stated baseline.

| File | Calculation |
| --- | --- |
| schedules.csv | Each grid, reference, group, geographic weighting, shift and schedule. order and net_full compare D and F with Center. step_full compares F with D. shift_cost compares F with unshifted F. rank_full compares F with CenterFull. |
| budgets.csv | Pointwise estimates for 81 coarse and 321 fine counts per scenario. For a schedule, average the variances before taking their ratio. |
| windows.csv | Site means over three fits and, for each nonzero shift, four directions. Counts of opposing effects require D below Center and F above D in the same row. |
| pairs.csv | One native block of displacement in Added. Match by grid, inventory, site, fit and direction across reporting schedules. The 912 pairs per comparison share windows. |
| coefficients.csv | Equal-window comparisons on Added, relative to H. Matched uses the stated schedule on unshifted Shared, Single keeps the historical Single coefficient and ShiftMatched applies the assumed displacement to Shared. Oracle uses the Added target and supplies a retrospective minimum. |

For both grids, W denotes equal window weights and K equal country weights. One native block spans 1280 m on the 256 grid and 640 m on the 1024 grid. For an imposed translation the program repeats the nearest edge. V00 uses unshifted predictions for both tasks. V10 moves only the ordering input. V01 moves only the correction input. F moves both. The interaction is F minus V10 minus V01 plus V00.

Uniform gives equal mass to all integers between N/16 and 3N/8 inclusive. Narrow uses N/8 through 5N/16. Six uses the six multiples of N/16. Early and Single use N/8 and 3N/16. Middle uses the common mean of Uniform, Narrow and Six (7N/32). These schedules are independent of the observed values.

## Numerical checks

* In schedules.csv, select Original, maus, W, zero blocks and Uniform. The rank_full column gives −11.41% and −16.74%.
* Select Added, maus, W, 1024 blocks, one block of translation and Single. The order, step_full and net_full columns give −26.17%, +5.26% and −22.29%. The shift_cost entry is +31.82%. Switching the schedule to Uniform or Narrow gives step_full of −3.50% or +2.14%.
* For the plotted curves use budgets.csv, Added, maus, W and one block of translation. For each row compute 100 times the ratio minus 100 for H/D, F/D, D/Center, H/Center and F/Center. To reproduce the cumulative contribution, divide the running sum of F minus D by the sum of D across the chosen schedule and multiply by 100.
* For a fixed map order and a coefficient b the variance is D + b² M − b twoC. For b strictly between 0 and 1, improvement on both endpoints at every count requires max(twoC/M) − 1 < b < min(twoC/M) when all M are positive. Use extrema over the intended comparisons. These are empirical checks on a given set of windows.
