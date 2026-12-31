# KT 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine KT hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.170 runs (24.4 over 144 games) | 3 |
| Loss of the PA order vs. best | 0.051 runs (7.3 over 144 games) | 5 |
| Percentile of the PA order | 85.6 | 6 |
| Loss of the games order vs. best | 0.091 runs (13.1 over 144 games) | 3 |
| Percentile of the games order | 40.2 | 7 |
| Lineups within 0.010 runs of best | 312 (0.086%) | 6 |
| SD of player skill | 1.822 runs | 1 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 5 | Ahn Hyun-min (안현민) | 9.49 | 1 |
| 2 | 3 | Hur Kyoung-min (허경민) | 4.52 | 4 |
| 3 | 1 | Jang Sung-woo (장성우) | 4.27 | 5 |
| 4 | 6 | Hwang Jae-gyun (황재균) | 4.21 | 6 |
| 5 | 4 | Kim Sang-su (김상수) | 4.10 | 7 |
| 6 | 7 | Kim Min-hyuck (김민혁) | 3.71 | 8 |
| 7 | 8 | Rojas (로하스) | 4.89 | 3 |
| 8 | 9 | Kang Baek-ho (강백호) | 5.79 | 2 |
| 9 | 2 | Kwon Dong-jin (권동진) | 2.96 | 9 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 4.823 | Ahn Hyun-min (1) / Kang Baek-ho (2) / Hur Kyoung-min (4) / Rojas (3) / Hwang Jae-gyun (6) / Jang Sung-woo (5) / Kwon Dong-jin (9) / Kim Min-hyuck (8) / Kim Sang-su (7) |
| Default | Worst | 4.653 | Kim Min-hyuck (8) / Kim Sang-su (7) / Hur Kyoung-min (4) / Kwon Dong-jin (9) / Jang Sung-woo (5) / Hwang Jae-gyun (6) / Rojas (3) / Kang Baek-ho (2) / Ahn Hyun-min (1) |
| By player | Best | 4.863 | Hur Kyoung-min (4) / Ahn Hyun-min (1) / Kang Baek-ho (2) / Rojas (3) / Kim Min-hyuck (8) / Hwang Jae-gyun (6) / Jang Sung-woo (5) / Kwon Dong-jin (9) / Kim Sang-su (7) |
| By player | Worst | 4.687 | Jang Sung-woo (5) / Kim Sang-su (7) / Hur Kyoung-min (4) / Kim Min-hyuck (8) / Kwon Dong-jin (9) / Hwang Jae-gyun (6) / Rojas (3) / Kang Baek-ho (2) / Ahn Hyun-min (1) |

- With player-specific baserunning, best − worst is 0.176 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.004 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 4.739 runs, SD 0.0294 runs, skewness −0.032, excess kurtosis −0.523.

[Distribution of expected runs per 9 innings over KT lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 4.8226 | 0.0000 | 100.0 | Ahn Hyun-min / Kang Baek-ho / Hur Kyoung-min / Rojas / Hwang Jae-gyun / Jang Sung-woo / Kwon Dong-jin / Kim Min-hyuck / Kim Sang-su |
| By PA | 4.7718 | 0.0508 | 85.6 | Ahn Hyun-min / Hur Kyoung-min / Jang Sung-woo / Hwang Jae-gyun / Kim Sang-su / Kim Min-hyuck / Rojas / Kang Baek-ho / Kwon Dong-jin |
| By games | 4.7315 | 0.0912 | 40.2 | Jang Sung-woo / Kwon Dong-jin / Hur Kyoung-min / Kim Sang-su / Ahn Hyun-min / Hwang Jae-gyun / Kim Min-hyuck / Rojas / Kang Baek-ho |
| By OPS | 4.8127 | 0.0099 | 99.9 | Ahn Hyun-min / Kang Baek-ho / Rojas / Hur Kyoung-min / Hwang Jae-gyun / Jang Sung-woo / Kim Sang-su / Kim Min-hyuck / Kwon Dong-jin |
| By OBP | 4.7975 | 0.0251 | 98.1 | Ahn Hyun-min / Hur Kyoung-min / Kang Baek-ho / Kim Sang-su / Kim Min-hyuck / Hwang Jae-gyun / Rojas / Jang Sung-woo / Kwon Dong-jin |
| By SLG | 4.8080 | 0.0146 | 99.7 | Ahn Hyun-min / Kang Baek-ho / Rojas / Jang Sung-woo / Hwang Jae-gyun / Hur Kyoung-min / Kim Sang-su / Kim Min-hyuck / Kwon Dong-jin |
| Overall mean | 4.7392 | 0.0834 |  |  |
| Worst | 4.6532 | 0.1695 | 0.0 | Kim Min-hyuck / Kim Sang-su / Hur Kyoung-min / Kwon Dong-jin / Jang Sung-woo / Hwang Jae-gyun / Rojas / Kang Baek-ho / Ahn Hyun-min |

## Slots by player

- Most frequent placements in the top 1% of lineups: Ahn Hyun-min #1 76%, Kang Baek-ho #2 38%, Kang Baek-ho #3 31%
- Most frequent placements in lineups within 0.010 runs of best: Ahn Hyun-min #1 73%, Kang Baek-ho #2 54%, Rojas #4 53%
- Most frequent placements in the bottom 1% of lineups: Ahn Hyun-min #9 96%, Kang Baek-ho #8 44%, Kang Baek-ho #7 33%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Ahn Hyun-min | 0.048 | 0.695 | 0.364 | 0.515 | 0.561 |
| Hur Kyoung-min | 0.035 | 0.625 | 0.290 | 0.352 | 0.643 |
| Jang Sung-woo | 0.019 | 0.539 | 0.174 | 0.357 | 0.646 |
| Hwang Jae-gyun | 0.032 | 0.655 | 0.359 | 0.458 | 0.631 |
| Kim Sang-su | 0.035 | 0.573 | 0.307 | 0.371 | 0.606 |
| Kim Min-hyuck | 0.068 | 0.761 | 0.343 | 0.455 | 0.631 |
| Rojas | 0.029 | 0.653 | 0.309 | 0.388 | 0.660 |
| Kang Baek-ho | 0.036 | 0.621 | 0.315 | 0.343 | 0.598 |
| Kwon Dong-jin | 0.046 | 0.701 | 0.270 | 0.437 | 0.552 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.170 | [+0.104, +0.236] | 0.0% |
| Best − PA order | +0.051 | [−0.003, +0.107] | 3.1% |
| Best − OPS order | +0.010 | [−0.009, +0.031] | 17.5% |
| OPS order − PA order | +0.041 | [−0.004, +0.094] | 4.2% |
| Best − games order | +0.091 | [+0.026, +0.165] | 0.3% |
| Games order − PA order | −0.040 | [−0.073, −0.008] | 0.9% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual KT lineup is ×1.05 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.577 | 0.529 | 0.048 | 0.0000 | Ahn Hyun-min (1) / Kang Baek-ho (2) / Hur Kyoung-min (6) / Rojas (3) / Hwang Jae-gyun (5) / Jang Sung-woo (4) / Kim Sang-su (7) / Kwon Dong-jin (9) / Kim Min-hyuck (8) | Kim Min-hyuck (8) / Hur Kyoung-min (6) / Kwon Dong-jin (9) / Kim Sang-su (7) / Hwang Jae-gyun (5) / Kang Baek-ho (2) / Jang Sung-woo (4) / Rojas (3) / Ahn Hyun-min (1) |
| ×0.5 | 1.558 | 1.469 | 0.089 | 0.0000 | Ahn Hyun-min (1) / Kang Baek-ho (2) / Hur Kyoung-min (5) / Rojas (3) / Hwang Jae-gyun (6) / Jang Sung-woo (4) / Kwon Dong-jin (9) / Kim Min-hyuck (8) / Kim Sang-su (7) | Kim Min-hyuck (8) / Kim Sang-su (7) / Hur Kyoung-min (5) / Kwon Dong-jin (9) / Jang Sung-woo (4) / Hwang Jae-gyun (6) / Rojas (3) / Kang Baek-ho (2) / Ahn Hyun-min (1) |
| ×1 | 4.493 | 4.331 | 0.162 | 0.0000 | Ahn Hyun-min (1) / Kang Baek-ho (2) / Hur Kyoung-min (4) / Rojas (3) / Hwang Jae-gyun (6) / Jang Sung-woo (5) / Kwon Dong-jin (9) / Kim Min-hyuck (8) / Kim Sang-su (7) | Kim Min-hyuck (8) / Kim Sang-su (7) / Hur Kyoung-min (4) / Kwon Dong-jin (9) / Jang Sung-woo (5) / Hwang Jae-gyun (6) / Rojas (3) / Kang Baek-ho (2) / Ahn Hyun-min (1) |
| ×2 | 12.672 | 12.378 | 0.294 | 0.0075 | Hur Kyoung-min (4) / Ahn Hyun-min (1) / Kang Baek-ho (2) / Kim Sang-su (5) / Rojas (3) / Hwang Jae-gyun (6) / Jang Sung-woo (7) / Kwon Dong-jin (9) / Kim Min-hyuck (8) | Kwon Dong-jin (9) / Jang Sung-woo (7) / Hur Kyoung-min (4) / Kim Min-hyuck (8) / Kim Sang-su (5) / Hwang Jae-gyun (6) / Rojas (3) / Kang Baek-ho (2) / Ahn Hyun-min (1) |
| ×4 | 32.214 | 31.765 | 0.449 | 0.0274 | Hur Kyoung-min (3) / Ahn Hyun-min (1) / Kim Sang-su (5) / Kang Baek-ho (2) / Rojas (4) / Hwang Jae-gyun (7) / Jang Sung-woo (6) / Kwon Dong-jin (9) / Kim Min-hyuck (8) | Kwon Dong-jin (9) / Jang Sung-woo (6) / Hur Kyoung-min (3) / Kim Min-hyuck (8) / Kim Sang-su (5) / Hwang Jae-gyun (7) / Rojas (4) / Kang Baek-ho (2) / Ahn Hyun-min (1) |
