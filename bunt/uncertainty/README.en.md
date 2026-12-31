# Bunt experiment: uncertainty and sensitivity

- How much the gain or loss from bunting in the [real leagues (KBO and MLB)](../league/README.md) and [scoring environments (1\~10 runs per 9 innings)](../runs/README.md) experiments moves with sampling error in the inputs and with assumptions (2026-12-27, model values).
  - An individual experiment of the [Bunt experiment](../번트-실험.md).

## What can move

- The engine calculation itself has no randomness.
  - What moves the results is the input.
  - Bunt outcome distribution: these are proportions from 3,671 MLB bunts, so they carry sampling error.
    - The intervals below are 95% percentile intervals from resampling this distribution 5,000 times as a multinomial.
    - "Always succeeds" uses no sample, so it has no interval.
  - Average batters of the environments: these are the league totals of the KBO 2025 and MLB 2025 regular seasons, whose sampling error is far smaller than that of the bunt distribution, so it is not included.
  - Baserunning and ground-ball share: these are assumptions, not samples.
    - Results recomputed with them changed are listed separately as sensitivity.
- Values are only estimated, not tested, so no correction for multiple comparisons is applied.

## 95% intervals of the bunt gain or loss (actual outcomes)

- The width of the interval of the change in expected runs is ±0.008\~0.017 runs, and of the change in scoring probability ±0.4\~0.5 percentage points, regardless of environment and OPS.
- Only two cells among the five steps have intervals that include 0.
  - They are the change in scoring probability of an OPS .724 batter in the 6-run and 7-run environments, where neither swinging nor bunting can be called better.
  - For the KBO average batter's change in scoring probability (−0.9 pp), the interval is [−1.4, −0.5] pp and does not cross 0.
- Change in expected runs (runs)

| Environment \\ batter OPS | 0.351 | 0.724 | 1.122 |
| --- | --- | --- | --- |
| KBO 2025 | +0.097 [+0.085, +0.109] | −0.104 [−0.116, −0.092] | −0.307 [−0.319, −0.295] |
| MLB 2025 | +0.089 [+0.077, +0.100] | −0.105 [−0.117, −0.094] | −0.300 [−0.311, −0.288] |
| 1 R/9 | +0.027 [+0.019, +0.035] | −0.108 [−0.115, −0.100] | −0.243 [−0.250, −0.235] |
| 2 R/9 | +0.055 [+0.046, +0.065] | −0.104 [−0.113, −0.095] | −0.264 [−0.273, −0.254] |
| 3 R/9 | +0.075 [+0.065, +0.086] | −0.103 [−0.114, −0.093] | −0.282 [−0.293, −0.272] |
| 4 R/9 | +0.091 [+0.080, +0.103] | −0.104 [−0.116, −0.092] | −0.300 [−0.311, −0.288] |
| 5 R/9 | +0.104 [+0.092, +0.117] | −0.105 [−0.118, −0.093] | −0.316 [−0.329, −0.303] |
| 6 R/9 | +0.116 [+0.103, +0.130] | −0.107 [−0.120, −0.093] | −0.332 [−0.345, −0.318] |
| 7 R/9 | +0.127 [+0.113, +0.141] | −0.108 [−0.123, −0.094] | −0.346 [−0.361, −0.332] |
| 8 R/9 | +0.137 [+0.121, +0.151] | −0.110 [−0.126, −0.095] | −0.360 [−0.376, −0.345] |
| 9 R/9 | +0.145 [+0.130, +0.161] | −0.112 [−0.128, −0.096] | −0.374 [−0.390, −0.358] |
| 10 R/9 | +0.154 [+0.137, +0.170] | −0.114 [−0.131, −0.097] | −0.387 [−0.404, −0.370] |

- Change in scoring probability (pp)

| Environment \\ batter OPS | 0.351 | 0.724 | 1.122 |
| --- | --- | --- | --- |
| KBO 2025 | +7.3 [+6.8, +7.7] | −0.9 [−1.4, −0.5] | −9.1 [−9.6, −8.6] |
| MLB 2025 | +6.5 [+6.0, +6.9] | −1.5 [−2.0, −1.1] | −9.5 [−9.9, −9.0] |
| 1 R/9 | +3.1 [+2.7, +3.6] | −5.0 [−5.4, −4.5] | −13.0 [−13.5, −12.6] |
| 2 R/9 | +5.1 [+4.6, +5.5] | −3.2 [−3.7, −2.7] | −11.5 [−11.9, −11.0] |
| 3 R/9 | +6.2 [+5.8, +6.7] | −2.1 [−2.5, −1.6] | −10.4 [−10.8, −9.9] |
| 4 R/9 | +7.0 [+6.5, +7.5] | −1.2 [−1.7, −0.8] | −9.5 [−9.9, −9.0] |
| 5 R/9 | +7.5 [+7.1, +8.0] | −0.6 [−1.0, −0.1] | −8.7 [−9.2, −8.2] |
| 6 R/9 | +8.0 [+7.5, +8.4] | −0.1 [−0.5, +0.4] | −8.1 [−8.5, −7.6] |
| 7 R/9 | +8.3 [+7.8, +8.7] | +0.4 [−0.1, +0.8] | −7.5 [−7.9, −7.0] |
| 8 R/9 | +8.5 [+8.1, +9.0] | +0.8 [+0.3, +1.2] | −7.0 [−7.4, −6.6] |
| 9 R/9 | +8.7 [+8.3, +9.2] | +1.1 [+0.7, +1.5] | −6.5 [−7.0, −6.1] |
| 10 R/9 | +8.9 [+8.4, +9.3] | +1.4 [+0.9, +1.8] | −6.1 [−6.5, −5.7] |

- 95% intervals of the OPS at which bunting turns from a gain into a loss.

| Environment | Expected runs | Scoring probability |
| --- | --- | --- |
| KBO 2025 | 0.528 [0.506, 0.550] | 0.680 [0.659, 0.702] |
| MLB 2025 | 0.519 [0.497, 0.541] | 0.651 [0.630, 0.673] |
| 1 R/9 | 0.423 [0.403, 0.444] | 0.492 [0.471, 0.514] |
| 2 R/9 | 0.478 [0.456, 0.499] | 0.577 [0.555, 0.598] |
| 3 R/9 | 0.505 [0.484, 0.527] | 0.628 [0.607, 0.650] |
| 4 R/9 | 0.522 [0.500, 0.544] | 0.666 [0.645, 0.688] |
| 5 R/9 | 0.534 [0.512, 0.556] | 0.696 [0.675, 0.718] |
| 6 R/9 | 0.543 [0.520, 0.565] | 0.721 [0.700, 0.743] |
| 7 R/9 | 0.550 [0.527, 0.572] | 0.743 [0.721, 0.765] |
| 8 R/9 | 0.555 [0.532, 0.578] | 0.762 [0.740, 0.784] |
| 9 R/9 | 0.559 [0.536, 0.583] | 0.779 [0.757, 0.801] |
| 10 R/9 | 0.563 [0.540, 0.586] | 0.795 [0.773, 0.817] |

[OPS where bunting starts to lose, with 95% intervals (expected runs)](charts/bunt-breakeven-re.en.vl.json)

[OPS where bunting starts to lose, with 95% intervals (scoring probability)](charts/bunt-breakeven-score.en.vl.json)

- The KBO and MLB intervals overlap by both measures.
- Intervals of neighboring scoring environments overlap, but those of 1 run and 10 runs do not by either measure.
- All environments share the same bunt distribution, so their values move together in each resample.

## Sensitivity: baserunning and ground-ball share

- The OPS at which bunting turns into a loss (actual outcomes, 0.05 intervals) was recomputed under each assumption.
  - Left is by expected runs, right by scoring probability.

| Environment | Base (sit-val default baserunning, 50% grounders) | KBO 2025 league baserunning | 40% grounders | 60% grounders |
| --- | --- | --- | --- | --- |
| KBO 2025 | 0.528 / 0.680 | 0.561 / 0.775 | 0.511 / 0.660 | 0.544 / 0.700 |
| MLB 2025 | 0.519 / 0.651 | 0.552 / 0.746 | 0.507 / 0.641 | 0.531 / 0.661 |
| 1 R/9 | 0.423 / 0.492 | 0.469 / 0.572 | 0.415 / 0.482 | 0.430 / 0.501 |
| 2 R/9 | 0.478 / 0.577 | 0.521 / 0.665 | 0.466 / 0.563 | 0.488 / 0.589 |
| 3 R/9 | 0.505 / 0.628 | 0.544 / 0.721 | 0.491 / 0.612 | 0.518 / 0.644 |
| 4 R/9 | 0.522 / 0.666 | 0.557 / 0.759 | 0.506 / 0.647 | 0.537 / 0.684 |
| 5 R/9 | 0.534 / 0.696 | 0.565 / 0.790 | 0.516 / 0.674 | 0.551 / 0.717 |
| 6 R/9 | 0.543 / 0.721 | 0.570 / 0.815 | 0.524 / 0.697 | 0.561 / 0.744 |
| 7 R/9 | 0.550 / 0.743 | 0.574 / 0.836 | 0.529 / 0.717 | 0.569 / 0.767 |
| 8 R/9 | 0.555 / 0.762 | 0.577 / 0.855 | 0.533 / 0.734 | 0.576 / 0.788 |
| 9 R/9 | 0.559 / 0.779 | 0.579 / 0.871 | 0.537 / 0.749 | 0.581 / 0.807 |
| 10 R/9 | 0.563 / 0.795 | 0.581 / 0.886 | 0.540 / 0.763 | 0.586 / 0.824 |

- Switching baserunning to the KBO 2025 league values ([Lineup experiment: method](../../lineup/players/방법.md#extracting-baserunning-values)) raises the OPS by 0.02\~0.05 by expected runs and by 0.08\~0.09 by scoring probability.
  - The change by scoring probability is larger than the sampling interval of the bunt distribution (±0.02).
- The ground-ball share is the assumption of a half-and-half split, because KBO records do not classify in-play outs.
  - Changing it by ±10 pp moves the OPS by ±0.01\~0.03.
  - More ground balls mean more double plays when swinging, which tilts toward bunting.
- Under every assumption, the OPS at which bunting turns into a loss is higher in higher-scoring environments, and MLB is lower than KBO.
- The conclusion that the scoring-probability measure allows bunting up to a higher OPS than the expected-runs measure also holds under every assumption.

## Data

- Result tables: [data/uncertainty-bunt.csv](data/uncertainty-bunt.csv) (95% intervals by environment and step), [data/uncertainty-bunt-breakeven.csv](data/uncertainty-bunt-breakeven.csv) (95% intervals of the break-even OPS), [data/sensitivity-bunt.csv](data/sensitivity-bunt.csv) (sensitivity)
- Script: `bunt/scripts/uncertainty.py` (statistics functions in `analysis/stats.py`)
