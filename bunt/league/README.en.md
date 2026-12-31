# Bunt experiment: real leagues (KBO and MLB)

- How much the inning's expected runs and scoring probability (1 or more runs) differ between swinging away and bunting with no outs and a runner on 1st, in KBO 2025 and MLB 2025 (2026-12-26, model values).
- Change = bunt − swing.
  - A positive value means the bunt is better.
- An individual experiment of the [Bunt experiment](../번트-실험.md).
  - Results with the scoring level changed from 1 to 10 runs per 9 innings are in [Bunt experiment: scoring environments](../runs/README.md).
  - How much the results move with the inputs is in [Bunt experiment: uncertainty and sensitivity](../uncertainty/README.md).
- The first results, with steps by batting average, are kept in [Bunt experiment: by batting average](../../appendix/번트-실험-타율.md).

## Setup

- Model: sit-val-core v0.1.1, sit-val default baserunning
- Environments (league-average batters)
  - KBO 2025: KBO 2025 league batting totals.
    - Hit-by-pitches are merged into walks and sacrifice bunts removed.
    - In-play outs are half ground, half fly.
  - MLB 2025: Retrosheet MLB 2025 regular-season batting totals
  - Average batter OPS: KBO 2025 .724, MLB 2025 .715.
    - This is the ◆ in the charts.
- Current batter: the KBO 2025 average batter with walk and hit rates multiplied by 0, 0.5, 1, 1.5 and 2.
  - The mix of hit types (single, double, triple, home run) is unchanged, and the remaining plate appearances are filled with outs (keeping the strikeout, ground and fly proportions).
  - The same batters are used for both leagues.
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
- The two leagues give similar results.
  - The OPS at which bunting turns into a loss is .528 for KBO and .519 for MLB by expected runs, and .680 for KBO and .651 for MLB by scoring probability.
  - In both leagues the average batter should swing away by either measure.
- With failed bunts removed, the OPS at which bunting turns into a loss rises.
  - It is .658 for KBO and .646 for MLB by expected runs, and .866 for KBO and .827 for MLB by scoring probability.
  - For the average batter, bunting still loses 0.035 expected runs, but raises the scoring probability by 3.0%p (KBO) and 2.3%p (MLB).
- If the batter is always safe, bunting pays in both leagues across the whole range of OPS 0\~1.552.
  - For the KBO batter with OPS .724 it adds 0.611 (KBO) and 0.573 (MLB) expected runs, and 21.5%p and 19.8%p of scoring probability.

[Change in expected runs from bunting (choose the bunt outcomes under the chart)](charts/bunt-re.en.vl.json)

- Change in expected runs (actual bunt outcomes)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| KBO 2025 | +0.298 | +0.097 | -0.104 | -0.307 | -0.511 |
| MLB 2025 | +0.282 | +0.089 | -0.105 | -0.300 | -0.495 |

- Change in expected runs (failed bunts removed)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| KBO 2025 | +0.368 | +0.167 | -0.035 | -0.237 | -0.441 |
| MLB 2025 | +0.348 | +0.155 | -0.039 | -0.234 | -0.429 |

- Change in expected runs (all safe)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| KBO 2025 | +1.008 | +0.810 | +0.611 | +0.410 | +0.209 |
| MLB 2025 | +0.958 | +0.766 | +0.573 | +0.380 | +0.186 |

[Change in scoring probability from bunting (choose the bunt outcomes under the chart)](charts/bunt-score.en.vl.json)

- Change in scoring probability (actual bunt outcomes)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| KBO 2025 | +15.4%p | +7.3%p | -0.9%p | -9.1%p | -17.3%p |
| MLB 2025 | +14.4%p | +6.5%p | -1.5%p | -9.5%p | -17.4%p |

- Change in scoring probability (failed bunts removed)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| KBO 2025 | +19.4%p | +11.2%p | +3.0%p | -5.2%p | -13.4%p |
| MLB 2025 | +18.1%p | +10.1%p | +2.1%p | -5.8%p | -13.8%p |

- Change in scoring probability (all safe)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| KBO 2025 | +37.9%p | +29.7%p | +21.5%p | +13.4%p | +5.2%p |
| MLB 2025 | +35.8%p | +27.8%p | +19.8%p | +11.8%p | +3.9%p |

- OPS at which bunting turns from a gain into a loss (linear interpolation between neighboring steps of the 0.05-interval results)
  - "none" in the break-even table means bunting does not turn into a loss within the computed OPS 0\~1.552.

| Environment | Average batter OPS | Expected runs: actual outcomes | Expected runs: failures removed | Expected runs: all safe | Expected runs: always succeeds | Scoring probability: actual outcomes | Scoring probability: failures removed | Scoring probability: all safe | Scoring probability: always succeeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| KBO 2025 | 0.724 | 0.528 | 0.658 | none | 0.303 | 0.680 | 0.866 | none | 0.567 |
| MLB 2025 | 0.715 | 0.519 | 0.646 | none | 0.293 | 0.651 | 0.827 | none | 0.531 |

## Try different OPS values

- See the gain or loss from bunting in both leagues while changing the current batter's walk/hit multiplier between 0 and 2 in steps of 0.05 (choose the bunt outcomes under the chart).
  - The values are read from [data/bunt-league-fine.csv](data/bunt-league-fine.csv).
- Above the dotted line (0) the bunt is better; below it, swinging away.
- ◆ is the average batter OPS of each environment; the vertical line and large points are the OPS of the multiplier chosen with the slider under the chart.

[Gain or loss from bunting by walk/hit multiplier (choose the bunt outcomes under the chart)](charts/bunt-ops-slider.en.vl.json)

## KBO 2025

- 4.44 expected runs per 9 innings.
- Average batter AVG 0.259, OBP 0.339, OPS 0.724 (walk/hit multiplier 1.000)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.462 | +0.174 | +0.368 | +1.008 | +0.298 | 25.9% | +13.0%p | +19.4%p | +37.9%p | +15.4%p |
| 0.351 | 0.664 | -0.027 | +0.167 | +0.810 | +0.097 | 34.0% | +4.8%p | +11.2%p | +29.7%p | +7.3%p |
| 0.724 | 0.867 | -0.229 | -0.035 | +0.611 | -0.104 | 42.2% | -3.4%p | +3.0%p | +21.5%p | -0.9%p |
| 1.122 | 1.070 | -0.432 | -0.237 | +0.410 | -0.307 | 50.4% | -11.6%p | -5.2%p | +13.4%p | -9.1%p |
| 1.552 | 1.275 | -0.636 | -0.441 | +0.209 | -0.511 | 58.6% | -19.8%p | -13.4%p | +5.2%p | -17.3%p |

## MLB 2025

- 4.25 expected runs per 9 innings.
- Average batter AVG 0.243, OBP 0.315, OPS 0.715 (walk/hit multiplier 1.000)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.454 | +0.163 | +0.348 | +0.958 | +0.282 | 25.1% | +11.9%p | +18.1%p | +35.8%p | +14.4%p |
| 0.351 | 0.648 | -0.031 | +0.155 | +0.766 | +0.089 | 33.0% | +3.9%p | +10.1%p | +27.8%p | +6.5%p |
| 0.724 | 0.843 | -0.225 | -0.039 | +0.573 | -0.105 | 41.0% | -4.1%p | +2.1%p | +19.8%p | -1.5%p |
| 1.122 | 1.038 | -0.420 | -0.234 | +0.380 | -0.300 | 49.0% | -12.0%p | -5.8%p | +11.8%p | -9.5%p |
| 1.552 | 1.234 | -0.616 | -0.429 | +0.186 | -0.495 | 56.9% | -20.0%p | -13.8%p | +3.9%p | -17.4%p |

## Data

- Result tables
  - [data/bunt-league.csv](data/bunt-league.csv): results by environment and the five current-batter steps
  - [data/bunt-league-fine.csv](data/bunt-league-fine.csv): results at 0.05 intervals
  - [data/bunt-league-env-average.csv](data/bunt-league-env-average.csv): values for the environment's average batter (the ◆ in the charts)
  - [data/bunt-league-breakeven.csv](data/bunt-league-breakeven.csv): OPS at which bunting turns into a loss
- Scripts: `bunt/scripts/by-ops.py` (environments defined in `bunt/scripts/envs.py`, calculation in `analysis/sitval/bunt.mjs`); bunt outcome distribution from `bunt/scripts/mlb-outcomes.py`
