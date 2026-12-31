# Bunt experiment: scoring environments (1\~10 runs per 9 innings)

- How much bunting with no outs and a runner on 1st changes the inning's expected runs and scoring probability (1 or more runs), in ten environments whose expected runs per 9 innings differ by 1 from 1 to 10 (2026-12-27, model values).
- Change = bunt − swing.
  - A positive value means the bunt is better.
- An individual experiment of the [Bunt experiment](../번트-실험.md).
  - Results for the real leagues are in [Bunt experiment: real leagues (KBO and MLB)](../league/README.md).
  - How much the results move with the inputs is in [Bunt experiment: uncertainty and sensitivity](../uncertainty/README.md).
  - The 2-run and 10-run environments are the same as the low- and high-scoring environments computed earlier on 2026-12-26.
  - Detailed tables by environment are in [Detailed tables](환경별-상세.md), and the results up to 30 runs in [Extending to 30-run environments](30점-환경.md).

## Setup

- Model: sit-val-core v0.1.1, sit-val default baserunning
- Environments: the walk and hit rates of the KBO 2025 average batter were scaled by the same factor so that a lineup of nine average batters expects 1, 2, …, 10 runs per 9 innings.
  - These are hypothetical environments that change only the scoring level, not real leagues.
    - KBO 2025 is at 4.44 runs and MLB 2025 at 4.25, between 4 and 5.
  - The average batter of each environment is as follows.

| Environment | Walk/hit multiplier | AVG | OBP | OPS |
| --- | --- | --- | --- | --- |
| 1 R/9 | 0.479 | 0.117 | 0.162 | 0.336 |
| 2 R/9 | 0.692 | 0.173 | 0.234 | 0.491 |
| 3 R/9 | 0.840 | 0.214 | 0.284 | 0.602 |
| 4 R/9 | 0.956 | 0.246 | 0.324 | 0.690 |
| 5 R/9 | 1.051 | 0.274 | 0.356 | 0.763 |
| 6 R/9 | 1.132 | 0.298 | 0.383 | 0.827 |
| 7 R/9 | 1.204 | 0.320 | 0.407 | 0.883 |
| 8 R/9 | 1.267 | 0.339 | 0.429 | 0.933 |
| 9 R/9 | 1.324 | 0.357 | 0.448 | 0.979 |
| 10 R/9 | 1.376 | 0.373 | 0.466 | 1.021 |

- Current batter: the KBO 2025 average batter with walk and hit rates multiplied by 0, 0.5, 1, 1.5 and 2.
  - The mix of hit types (single, double, triple, home run) is unchanged, and the remaining plate appearances are filled with outs (keeping the strikeout, ground and fly proportions).
  - The same batters are used in all ten environments.
  - OPS = OBP + SLG.
    - OBP = (walks + hit-by-pitches + hits) / PA; SLG = total bases / (PA − walks − hit-by-pitches).
    - Sacrifice bunts and sacrifice flies are taken to be absent.
  - Walks and extra-base hits grow together by the same factor.
    - The share of OBP in OPS is 48% at ×0.5, 47% at ×1 (average batter) and 44% at ×2.

| Multiplier | OPS | AVG | OBP | SLG |
| --- | --- | --- | --- | --- |
| 0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 0.5 | 0.351 | 0.122 | 0.169 | 0.182 |
| 1 | 0.724 | 0.259 | 0.339 | 0.385 |
| 1.5 | 1.122 | 0.414 | 0.508 | 0.615 |
| 2 | 1.552 | 0.589 | 0.677 | 0.875 |

- Batting order: the eight batters after the current one are all average batters of that environment.
- Bunt outcomes
  - Always succeeds: 1 out, runner on 2nd
  - Actual distribution: outcome states of 3,671 MLB bunted balls with no outs and a runner on 1st, innings 1\~8, 2015\~2026 (1 out, 2nd 63.9%; 1 out, 1st 16.8%; no outs, 1st & 2nd 14.7%; 2 outs, empty 1.9%, and so on; [table](../../data/mlb-bunt-outcomes-2015-2026.csv)).
    - The same distribution is used whatever the batter's productivity.
  - Failures removed: the actual distribution without failed bunts (1 out, runner on 1st; 2 outs, empty), with the remaining 81.3% rescaled to 100%
    - 1 out, 2nd 78.5%; batter also safe for no outs, 1st & 2nd 18.1%; and so on. The runner on 1st always advances.
    - No 95% interval was computed for this case.
  - All safe: every bunt leaves the batter safe too, for no outs, 1st & 2nd
    - This looks at defenses that cannot handle bunts, as in amateur baseball.
    - Swinging results and baserunning are the same as in the other cases. Weak defense would also help swinging away, which is not modeled, so the gain from bunting may be overstated.
    - Extra advances on throwing errors are not included.

## Summary

- In the charts, above the dotted line (0) the bunt is better; below it, swinging away.
- ◆ marks the average batter OPS of each environment.
- The higher the scoring environment, the wider the range of batters for whom bunting pays.
  - The OPS at which bunting turns into a loss rises from .423 (1 run) to .563 (10 runs) by expected runs, and from .492 to .795 by scoring probability.
  - The rise gets smaller as scoring grows.
- But the environment's average batter improves faster than that, so the more runs there are, the more the average batter's bunt is a loss.
  - By expected runs, the average batter's bunt pays only in the 1-run environment and loses from the 3-run environment on.
    - The change in the 2-run environment (−0.006 runs) is within the sampling error of the bunt outcome distribution, so neither choice can be called better.
  - By scoring probability it pays up to the 3-run environment and loses from the 4-run environment on.
- A bunt by an OPS .724 batter (KBO 2025 average) lowers expected runs by 0.10\~0.11 in every environment.
  - Scoring probability falls up to the 6-run environment and rises from the 7-run one, but for 6 and 7 runs the [95% interval](../uncertainty/README.md) from the bunt outcome distribution includes 0.
- With failed bunts removed, the OPS at which bunting turns into a loss is .534 (1 run)\~.695 (10 runs) by expected runs and .628\~1.006 by scoring probability.
  - The average batter's bunt pays in the 1\~3 run environments by expected runs and in the 1\~9 run environments by scoring probability.
- If the batter is always safe, bunting loses only for strong hitters in the 1-run environment.
  - There it turns into a loss at OPS 1.449 by expected runs and 1.396 by scoring probability; in the 2\~10 run environments it pays up to OPS 1.552.

[OPS where bunting breaks even and average batter OPS by scoring environment](charts/bunt-breakeven.en.vl.json)

- In environments where the average batter OPS (dotted) is below the solid line, the average batter's bunt pays by that measure.

[Change in expected runs from bunting (choose the bunt outcomes under the chart)](charts/bunt-re.en.vl.json)

[Change in scoring probability from bunting (choose the bunt outcomes under the chart)](charts/bunt-score.en.vl.json)

- The tables of values are in [Detailed tables](환경별-상세.md).

## Try different OPS values

- See the gain or loss from bunting in the ten environments while changing the current batter's walk/hit multiplier between 0 and 2 in steps of 0.05 (choose the bunt outcomes under the chart).
  - The values are read from [data/bunt-runs-fine.csv](data/bunt-runs-fine.csv).
- Above the dotted line (0) the bunt is better; below it, swinging away.
- ◆ is the average batter OPS of each environment; the vertical line and large points are the OPS of the multiplier chosen with the slider under the chart.

[Gain or loss from bunting by walk/hit multiplier (choose the bunt outcomes under the chart)](charts/bunt-ops-slider.en.vl.json)

## Data

- Result tables
  - [data/bunt-runs.csv](data/bunt-runs.csv): results by environment and the five current-batter steps
  - [data/bunt-runs-fine.csv](data/bunt-runs-fine.csv): results at 0.05 intervals
  - [data/bunt-runs-env-average.csv](data/bunt-runs-env-average.csv): values for the environment's average batter (the ◆ in the charts)
  - [data/bunt-runs-breakeven.csv](data/bunt-runs-breakeven.csv): OPS at which bunting turns into a loss
- Scripts: `bunt/scripts/by-ops.py` (environments defined in `bunt/scripts/envs.py`, calculation in `analysis/sitval/bunt.mjs`); bunt outcome distribution from `bunt/scripts/mlb-outcomes.py`
