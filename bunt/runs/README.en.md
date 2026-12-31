# Bunt experiment: scoring environments (1\~10 runs per 9 innings)

- How much bunting with no outs and a runner on 1st changes the inning's expected runs and scoring probability (1 or more runs), in ten environments whose expected runs per 9 innings differ by 1 from 1 to 10 (2026-12-27, model values).
- Change = bunt − swing.
  - A positive value means the bunt is better.
- An individual experiment of the [Bunt experiment](../번트-실험.md).
  - Results for the real leagues are in [Bunt experiment: real leagues (KBO and MLB)](../league/README.md).
  - How much the results move with the inputs is in [Bunt experiment: uncertainty and sensitivity](../uncertainty/README.md).
  - The 2-run and 10-run environments are the same as the low- and high-scoring environments computed earlier on 2026-12-26.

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
- Change when the environment's average batter bunts (actual bunt outcomes)

| Environment | Average batter OPS | Change in expected runs | Change in scoring probability |
| --- | --- | --- | --- |
| 1 R/9 | 0.336 | +0.033 | +3.5%p |
| 2 R/9 | 0.491 | -0.006 | +1.9%p |
| 3 R/9 | 0.602 | -0.046 | +0.6%p |
| 4 R/9 | 0.690 | -0.087 | -0.5%p |
| 5 R/9 | 0.763 | -0.127 | -1.4%p |
| 6 R/9 | 0.827 | -0.166 | -2.2%p |
| 7 R/9 | 0.883 | -0.205 | -2.8%p |
| 8 R/9 | 0.933 | -0.243 | -3.4%p |
| 9 R/9 | 0.979 | -0.281 | -3.9%p |
| 10 R/9 | 1.021 | -0.319 | -4.3%p |

[Change in expected runs from bunting (choose the bunt outcomes under the chart)](charts/bunt-re.en.vl.json)

- Change in expected runs (actual bunt outcomes)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | +0.161 | +0.027 | -0.108 | -0.243 | -0.377 |
| 2 R/9 | +0.214 | +0.055 | -0.104 | -0.264 | -0.423 |
| 3 R/9 | +0.253 | +0.075 | -0.103 | -0.282 | -0.462 |
| 4 R/9 | +0.285 | +0.091 | -0.104 | -0.300 | -0.496 |
| 5 R/9 | +0.313 | +0.104 | -0.105 | -0.316 | -0.528 |
| 6 R/9 | +0.337 | +0.116 | -0.107 | -0.332 | -0.558 |
| 7 R/9 | +0.359 | +0.127 | -0.108 | -0.346 | -0.587 |
| 8 R/9 | +0.380 | +0.137 | -0.110 | -0.360 | -0.614 |
| 9 R/9 | +0.399 | +0.145 | -0.112 | -0.374 | -0.640 |
| 10 R/9 | +0.416 | +0.154 | -0.114 | -0.387 | -0.666 |

- Change in expected runs (failed bunts removed)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | +0.202 | +0.067 | -0.068 | -0.202 | -0.337 |
| 2 R/9 | +0.267 | +0.107 | -0.052 | -0.211 | -0.371 |
| 3 R/9 | +0.314 | +0.136 | -0.043 | -0.222 | -0.401 |
| 4 R/9 | +0.352 | +0.158 | -0.037 | -0.232 | -0.429 |
| 5 R/9 | +0.386 | +0.177 | -0.032 | -0.243 | -0.455 |
| 6 R/9 | +0.415 | +0.194 | -0.029 | -0.253 | -0.480 |
| 7 R/9 | +0.441 | +0.209 | -0.026 | -0.264 | -0.504 |
| 8 R/9 | +0.465 | +0.223 | -0.024 | -0.273 | -0.527 |
| 9 R/9 | +0.488 | +0.235 | -0.022 | -0.283 | -0.549 |
| 10 R/9 | +0.508 | +0.247 | -0.020 | -0.292 | -0.571 |

- Change in expected runs (all safe)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | +0.507 | +0.373 | +0.238 | +0.103 | -0.031 |
| 2 R/9 | +0.697 | +0.538 | +0.379 | +0.220 | +0.061 |
| 3 R/9 | +0.841 | +0.664 | +0.486 | +0.308 | +0.130 |
| 4 R/9 | +0.961 | +0.768 | +0.575 | +0.381 | +0.186 |
| 5 R/9 | +1.065 | +0.859 | +0.653 | +0.445 | +0.236 |
| 6 R/9 | +1.157 | +0.940 | +0.722 | +0.502 | +0.280 |
| 7 R/9 | +1.240 | +1.014 | +0.785 | +0.554 | +0.320 |
| 8 R/9 | +1.316 | +1.082 | +0.844 | +0.602 | +0.357 |
| 9 R/9 | +1.387 | +1.145 | +0.898 | +0.647 | +0.391 |
| 10 R/9 | +1.452 | +1.203 | +0.949 | +0.689 | +0.424 |

[Change in scoring probability from bunting (choose the bunt outcomes under the chart)](charts/bunt-score.en.vl.json)

- Change in scoring probability (actual bunt outcomes)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | +11.2%p | +3.1%p | -5.0%p | -13.0%p | -21.1%p |
| 2 R/9 | +13.3%p | +5.1%p | -3.2%p | -11.5%p | -19.8%p |
| 3 R/9 | +14.5%p | +6.2%p | -2.1%p | -10.4%p | -18.6%p |
| 4 R/9 | +15.2%p | +7.0%p | -1.2%p | -9.5%p | -17.7%p |
| 5 R/9 | +15.7%p | +7.5%p | -0.6%p | -8.7%p | -16.8%p |
| 6 R/9 | +16.0%p | +8.0%p | -0.1%p | -8.1%p | -16.1%p |
| 7 R/9 | +16.2%p | +8.3%p | +0.4%p | -7.5%p | -15.4%p |
| 8 R/9 | +16.3%p | +8.5%p | +0.8%p | -7.0%p | -14.7%p |
| 9 R/9 | +16.3%p | +8.7%p | +1.1%p | -6.5%p | -14.1%p |
| 10 R/9 | +16.4%p | +8.9%p | +1.4%p | -6.1%p | -13.6%p |

- Change in scoring probability (failed bunts removed)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | +14.1%p | +6.1%p | -2.0%p | -10.1%p | -18.2%p |
| 2 R/9 | +16.8%p | +8.5%p | +0.2%p | -8.0%p | -16.3%p |
| 3 R/9 | +18.2%p | +9.9%p | +1.6%p | -6.6%p | -14.9%p |
| 4 R/9 | +19.1%p | +10.8%p | +2.6%p | -5.6%p | -13.8%p |
| 5 R/9 | +19.6%p | +11.5%p | +3.4%p | -4.8%p | -12.9%p |
| 6 R/9 | +20.0%p | +12.0%p | +3.9%p | -4.1%p | -12.1%p |
| 7 R/9 | +20.2%p | +12.3%p | +4.4%p | -3.5%p | -11.4%p |
| 8 R/9 | +20.3%p | +12.5%p | +4.8%p | -3.0%p | -10.7%p |
| 9 R/9 | +20.3%p | +12.7%p | +5.1%p | -2.5%p | -10.2%p |
| 10 R/9 | +20.3%p | +12.8%p | +5.4%p | -2.1%p | -9.6%p |

- Change in scoring probability (all safe)

| Environment \\ batter OPS | 0.000 | 0.351 | 0.724 | 1.122 | 1.552 |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | +29.5%p | +21.4%p | +13.3%p | +5.2%p | -2.9%p |
| 2 R/9 | +34.0%p | +25.8%p | +17.5%p | +9.2%p | +0.9%p |
| 3 R/9 | +36.3%p | +28.0%p | +19.7%p | +11.5%p | +3.2%p |
| 4 R/9 | +37.5%p | +29.3%p | +21.1%p | +12.9%p | +4.7%p |
| 5 R/9 | +38.2%p | +30.1%p | +22.0%p | +13.8%p | +5.7%p |
| 6 R/9 | +38.5%p | +30.5%p | +22.5%p | +14.5%p | +6.5%p |
| 7 R/9 | +38.6%p | +30.7%p | +22.9%p | +15.0%p | +7.1%p |
| 8 R/9 | +38.6%p | +30.8%p | +23.0%p | +15.3%p | +7.5%p |
| 9 R/9 | +38.4%p | +30.8%p | +23.1%p | +15.5%p | +7.9%p |
| 10 R/9 | +38.1%p | +30.6%p | +23.1%p | +15.6%p | +8.1%p |

- OPS at which bunting turns from a gain into a loss (linear interpolation between neighboring steps of the 0.05-interval results)
  - "none" in the break-even table means bunting does not turn into a loss within the computed OPS 0\~1.552.

| Environment | Average batter OPS | Expected runs: actual outcomes | Expected runs: failures removed | Expected runs: all safe | Expected runs: always succeeds | Scoring probability: actual outcomes | Scoring probability: failures removed | Scoring probability: all safe | Scoring probability: always succeeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 R/9 | 0.336 | 0.423 | 0.533 | 1.449 | 0.230 | 0.492 | 0.628 | 1.396 | 0.339 |
| 2 R/9 | 0.491 | 0.478 | 0.600 | none | 0.272 | 0.577 | 0.735 | none | 0.441 |
| 3 R/9 | 0.602 | 0.505 | 0.632 | none | 0.290 | 0.628 | 0.800 | none | 0.504 |
| 4 R/9 | 0.690 | 0.522 | 0.652 | none | 0.300 | 0.666 | 0.848 | none | 0.550 |
| 5 R/9 | 0.763 | 0.534 | 0.665 | none | 0.306 | 0.696 | 0.885 | none | 0.587 |
| 6 R/9 | 0.827 | 0.543 | 0.675 | none | 0.310 | 0.721 | 0.916 | none | 0.618 |
| 7 R/9 | 0.883 | 0.550 | 0.682 | none | 0.313 | 0.743 | 0.943 | none | 0.644 |
| 8 R/9 | 0.933 | 0.555 | 0.687 | none | 0.315 | 0.762 | 0.966 | none | 0.668 |
| 9 R/9 | 0.979 | 0.559 | 0.692 | none | 0.317 | 0.779 | 0.987 | none | 0.690 |
| 10 R/9 | 1.021 | 0.563 | 0.695 | none | 0.318 | 0.795 | 1.006 | none | 0.709 |

## Extending to 30-run environments

- To see whether bunting turns into a loss when scoring gets very high, the same kind of environment was extended to 30 runs per 9 innings.
  - The average batter of the 30-run environment has OBP .659 and OPS 1.504, an extreme assumption.

| Environment | Average batter OPS | All safe: expected runs | All safe: scoring probability | Failures removed: expected runs | Failures removed: scoring probability |
| --- | --- | --- | --- | --- | --- |
| 1 R/9 | 0.336 | +0.378 | +21.7%p | +0.073 | +6.4%p |
| 2 R/9 | 0.491 | +0.477 | +22.6%p | +0.046 | +5.3%p |
| 3 R/9 | 0.602 | +0.543 | +22.4%p | +0.014 | +4.3%p |
| 4 R/9 | 0.690 | +0.592 | +21.8%p | -0.019 | +3.4%p |
| 5 R/9 | 0.763 | +0.631 | +21.1%p | -0.053 | +2.5%p |
| 10 R/9 | 1.021 | +0.754 | +17.5%p | -0.224 | -0.3%p |
| 15 R/9 | 1.191 | +0.822 | +14.5%p | -0.390 | -1.8%p |
| 20 R/9 | 1.319 | +0.865 | +12.2%p | -0.551 | -2.7%p |
| 25 R/9 | 1.420 | +0.896 | +10.3%p | -0.708 | -3.2%p |
| 30 R/9 | 1.504 | +0.919 | +8.9%p | -0.863 | -3.5%p |

- Values are the change (bunt − swing) when the average batter of each environment bunts.
- With the batter always safe, bunting does not turn into a loss up to 30 runs.
  - In the 2\~30 run environments it pays across the whole computed range of OPS 0\~1.552.
  - The gain in scoring probability peaks in the 2-run environment and then shrinks, but is still +8.9%p at 30 runs.
- With failed bunts removed, the average batter's bunt loses from the 4-run environment by expected runs and from the 10-run environment by scoring probability.
- The values are in [data/bunt-runs-extended.csv](data/bunt-runs-extended.csv), made by `bunt/scripts/amateur.py`.

## Try different OPS values

- See the gain or loss from bunting in the ten environments while changing the current batter's walk/hit multiplier between 0 and 2 in steps of 0.05 (choose the bunt outcomes under the chart).
  - The values are read from [data/bunt-runs-fine.csv](data/bunt-runs-fine.csv).
- Above the dotted line (0) the bunt is better; below it, swinging away.
- ◆ is the average batter OPS of each environment; the vertical line and large points are the OPS of the multiplier chosen with the slider under the chart.

[Gain or loss from bunting by walk/hit multiplier (choose the bunt outcomes under the chart)](charts/bunt-ops-slider.en.vl.json)

## 1 run per 9 innings

- 1.00 expected runs per 9 innings.
- Average batter AVG 0.117, OBP 0.162, OPS 0.336 (walk/hit multiplier 0.479)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.150 | +0.089 | +0.202 | +0.507 | +0.161 | 10.7% | +7.8%p | +14.1%p | +29.5%p | +11.2%p |
| 0.351 | 0.284 | -0.046 | +0.067 | +0.373 | +0.027 | 18.8% | -0.3%p | +6.1%p | +21.4%p | +3.1%p |
| 0.724 | 0.419 | -0.180 | -0.068 | +0.238 | -0.108 | 26.9% | -8.3%p | -2.0%p | +13.3%p | -5.0%p |
| 1.122 | 0.554 | -0.315 | -0.202 | +0.103 | -0.243 | 35.0% | -16.4%p | -10.1%p | +5.2%p | -13.0%p |
| 1.552 | 0.689 | -0.450 | -0.337 | -0.031 | -0.377 | 43.0% | -24.5%p | -18.2%p | -2.9%p | -21.1%p |

## 2 runs per 9 innings

- 2.00 expected runs per 9 innings.
- Average batter AVG 0.173, OBP 0.234, OPS 0.491 (walk/hit multiplier 0.692)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.251 | +0.124 | +0.267 | +0.697 | +0.214 | 16.4% | +10.3%p | +16.8%p | +34.0%p | +13.3%p |
| 0.351 | 0.411 | -0.035 | +0.107 | +0.538 | +0.055 | 24.7% | +2.0%p | +8.5%p | +25.8%p | +5.1%p |
| 0.724 | 0.570 | -0.195 | -0.052 | +0.379 | -0.104 | 32.9% | -6.2%p | +0.2%p | +17.5%p | -3.2%p |
| 1.122 | 0.730 | -0.354 | -0.211 | +0.220 | -0.264 | 41.2% | -14.5%p | -8.0%p | +9.2%p | -11.5%p |
| 1.552 | 0.889 | -0.513 | -0.371 | +0.061 | -0.423 | 49.5% | -22.8%p | -16.3%p | +0.9%p | -19.8%p |

## 3 runs per 9 innings

- 3.00 expected runs per 9 innings.
- Average batter AVG 0.214, OBP 0.284, OPS 0.602 (walk/hit multiplier 0.840)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.342 | +0.148 | +0.314 | +0.841 | +0.253 | 20.8% | +11.8%p | +18.2%p | +36.3%p | +14.5%p |
| 0.351 | 0.520 | -0.030 | +0.136 | +0.664 | +0.075 | 29.0% | +3.5%p | +9.9%p | +28.0%p | +6.2%p |
| 0.724 | 0.699 | -0.209 | -0.043 | +0.486 | -0.103 | 37.3% | -4.8%p | +1.6%p | +19.7%p | -2.1%p |
| 1.122 | 0.878 | -0.388 | -0.222 | +0.308 | -0.282 | 45.6% | -13.1%p | -6.6%p | +11.5%p | -10.4%p |
| 1.552 | 1.058 | -0.568 | -0.401 | +0.130 | -0.462 | 53.9% | -21.4%p | -14.9%p | +3.2%p | -18.6%p |

## 4 runs per 9 innings

- 4.00 expected runs per 9 innings.
- Average batter AVG 0.246, OBP 0.324, OPS 0.690 (walk/hit multiplier 0.956)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.426 | +0.167 | +0.352 | +0.961 | +0.285 | 24.4% | +12.7%p | +19.1%p | +37.5%p | +15.2%p |
| 0.351 | 0.621 | -0.028 | +0.158 | +0.768 | +0.091 | 32.6% | +4.5%p | +10.8%p | +29.3%p | +7.0%p |
| 0.724 | 0.817 | -0.223 | -0.037 | +0.575 | -0.104 | 40.8% | -3.8%p | +2.6%p | +21.1%p | -1.2%p |
| 1.122 | 1.013 | -0.419 | -0.232 | +0.381 | -0.300 | 49.1% | -12.0%p | -5.6%p | +12.9%p | -9.5%p |
| 1.552 | 1.211 | -0.616 | -0.429 | +0.186 | -0.496 | 57.3% | -20.2%p | -13.8%p | +4.7%p | -17.7%p |

## 5 runs per 9 innings

- 5.00 expected runs per 9 innings.
- Average batter AVG 0.274, OBP 0.356, OPS 0.763 (walk/hit multiplier 1.051)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.507 | +0.183 | +0.386 | +1.065 | +0.313 | 27.6% | +13.3%p | +19.6%p | +38.2%p | +15.7%p |
| 0.351 | 0.716 | -0.026 | +0.177 | +0.859 | +0.104 | 35.7% | +5.2%p | +11.5%p | +30.1%p | +7.5%p |
| 0.724 | 0.927 | -0.236 | -0.032 | +0.653 | -0.105 | 43.8% | -2.9%p | +3.4%p | +22.0%p | -0.6%p |
| 1.122 | 1.140 | -0.448 | -0.243 | +0.445 | -0.316 | 51.9% | -11.1%p | -4.8%p | +13.8%p | -8.7%p |
| 1.552 | 1.353 | -0.661 | -0.455 | +0.236 | -0.528 | 60.1% | -19.2%p | -12.9%p | +5.7%p | -16.8%p |

## 6 runs per 9 innings

- 6.00 expected runs per 9 innings.
- Average batter AVG 0.298, OBP 0.383, OPS 0.827 (walk/hit multiplier 1.132)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.584 | +0.197 | +0.415 | +1.157 | +0.337 | 30.3% | +13.8%p | +20.0%p | +38.5%p | +16.0%p |
| 0.351 | 0.807 | -0.025 | +0.194 | +0.940 | +0.116 | 38.4% | +5.8%p | +12.0%p | +30.5%p | +8.0%p |
| 0.724 | 1.033 | -0.249 | -0.029 | +0.722 | -0.107 | 46.4% | -2.2%p | +3.9%p | +22.5%p | -0.1%p |
| 1.122 | 1.260 | -0.475 | -0.253 | +0.502 | -0.332 | 54.4% | -10.2%p | -4.1%p | +14.5%p | -8.1%p |
| 1.552 | 1.489 | -0.703 | -0.480 | +0.280 | -0.558 | 62.4% | -18.3%p | -12.1%p | +6.5%p | -16.1%p |

## 7 runs per 9 innings

- 7.00 expected runs per 9 innings.
- Average batter AVG 0.320, OBP 0.407, OPS 0.883 (walk/hit multiplier 1.204)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.660 | +0.209 | +0.441 | +1.240 | +0.359 | 32.9% | +14.1%p | +20.2%p | +38.6%p | +16.2%p |
| 0.351 | 0.895 | -0.025 | +0.209 | +1.014 | +0.127 | 40.8% | +6.2%p | +12.3%p | +30.7%p | +8.3%p |
| 0.724 | 1.134 | -0.261 | -0.026 | +0.785 | -0.108 | 48.6% | -1.6%p | +4.4%p | +22.9%p | +0.4%p |
| 1.122 | 1.375 | -0.501 | -0.264 | +0.554 | -0.346 | 56.5% | -9.5%p | -3.5%p | +15.0%p | -7.5%p |
| 1.552 | 1.619 | -0.743 | -0.504 | +0.320 | -0.587 | 64.4% | -17.4%p | -11.4%p | +7.1%p | -15.4%p |

## 8 runs per 9 innings

- 8.00 expected runs per 9 innings.
- Average batter AVG 0.339, OBP 0.429, OPS 0.933 (walk/hit multiplier 1.267)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.733 | +0.220 | +0.465 | +1.316 | +0.380 | 35.1% | +14.4%p | +20.3%p | +38.6%p | +16.3%p |
| 0.351 | 0.981 | -0.025 | +0.223 | +1.082 | +0.137 | 42.9% | +6.6%p | +12.5%p | +30.8%p | +8.5%p |
| 0.724 | 1.232 | -0.273 | -0.024 | +0.844 | -0.110 | 50.7% | -1.1%p | +4.8%p | +23.0%p | +0.8%p |
| 1.122 | 1.487 | -0.525 | -0.273 | +0.602 | -0.360 | 58.4% | -8.9%p | -3.0%p | +15.3%p | -7.0%p |
| 1.552 | 1.745 | -0.780 | -0.527 | +0.357 | -0.614 | 66.2% | -16.6%p | -10.7%p | +7.5%p | -14.7%p |

## 9 runs per 9 innings

- 9.00 expected runs per 9 innings.
- Average batter AVG 0.357, OBP 0.448, OPS 0.979 (walk/hit multiplier 1.324)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.805 | +0.231 | +0.488 | +1.387 | +0.399 | 37.2% | +14.6%p | +20.3%p | +38.4%p | +16.3%p |
| 0.351 | 1.064 | -0.025 | +0.235 | +1.145 | +0.145 | 44.9% | +6.9%p | +12.7%p | +30.8%p | +8.7%p |
| 0.724 | 1.327 | -0.284 | -0.022 | +0.898 | -0.112 | 52.5% | -0.7%p | +5.1%p | +23.1%p | +1.1%p |
| 1.122 | 1.595 | -0.548 | -0.283 | +0.647 | -0.374 | 60.1% | -8.3%p | -2.5%p | +15.5%p | -6.5%p |
| 1.552 | 1.868 | -0.817 | -0.549 | +0.391 | -0.640 | 67.8% | -15.9%p | -10.2%p | +7.9%p | -14.1%p |

## 10 runs per 9 innings

- 10.00 expected runs per 9 innings.
- Average batter AVG 0.373, OBP 0.466, OPS 1.021 (walk/hit multiplier 1.376)

| Batter OPS | Expected runs, swinging | Change in expected runs: always succeeds | Change in expected runs: failures removed | Change in expected runs: all safe | Change in expected runs: actual outcomes | Scoring probability, swinging | Change in scoring probability: always succeeds | Change in scoring probability: failures removed | Change in scoring probability: all safe | Change in scoring probability: actual outcomes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.000 | 0.876 | +0.240 | +0.508 | +1.452 | +0.416 | 39.2% | +14.7%p | +20.3%p | +38.1%p | +16.4%p |
| 0.351 | 1.145 | -0.025 | +0.247 | +1.203 | +0.154 | 46.7% | +7.2%p | +12.8%p | +30.6%p | +8.9%p |
| 0.724 | 1.421 | -0.295 | -0.020 | +0.949 | -0.114 | 54.2% | -0.3%p | +5.4%p | +23.1%p | +1.4%p |
| 1.122 | 1.701 | -0.571 | -0.292 | +0.689 | -0.387 | 61.7% | -7.8%p | -2.1%p | +15.6%p | -6.1%p |
| 1.552 | 1.988 | -0.852 | -0.571 | +0.424 | -0.666 | 69.2% | -15.3%p | -9.6%p | +8.1%p | -13.6%p |

## Data

- Result tables
  - [data/bunt-runs.csv](data/bunt-runs.csv): results by environment and the five current-batter steps
  - [data/bunt-runs-fine.csv](data/bunt-runs-fine.csv): results at 0.05 intervals
  - [data/bunt-runs-env-average.csv](data/bunt-runs-env-average.csv): values for the environment's average batter (the ◆ in the charts)
  - [data/bunt-runs-breakeven.csv](data/bunt-runs-breakeven.csv): OPS at which bunting turns into a loss
- Scripts: `bunt/scripts/by-ops.py` (environments defined in `bunt/scripts/envs.py`, calculation in `analysis/sitval/bunt.mjs`); bunt outcome distribution from `bunt/scripts/mlb-outcomes.py`
