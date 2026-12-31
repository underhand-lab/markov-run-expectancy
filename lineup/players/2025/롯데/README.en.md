# Lotte 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine Lotte hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.120 runs (17.3 over 144 games) | 8 |
| Loss of the PA order vs. best | 0.028 runs (4.0 over 144 games) | 9 |
| Percentile of the PA order | 96.2 | 2 |
| Loss of the games order vs. best | 0.058 runs (8.3 over 144 games) | 7 |
| Percentile of the games order | 61.5 | 6 |
| Lineups within 0.010 runs of best | 555 (0.153%) | 4 |
| SD of player skill | 1.047 runs | 8 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Reyes (레이예스) | 6.36 | 1 |
| 2 | 2 | Ko Seung-min (고승민) | 4.20 | 6 |
| 3 | 4 | Jeon Jun-woo (전준우) | 5.36 | 3 |
| 4 | 9 | Yoon Dong-hee (윤동희) | 6.01 | 2 |
| 5 | 6 | Na Seung-yeup (나승엽) | 4.51 | 5 |
| 6 | 8 | Son Ho-young (손호영) | 3.27 | 8 |
| 7 | 7 | Jeon Min-jae (전민재) | 4.16 | 7 |
| 8 | 5 | Yoo Kang-nam (유강남) | 4.58 | 4 |
| 9 | 3 | Jang Du-seong (장두성) | 3.17 | 9 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 4.635 | Yoon Dong-hee (2) / Jeon Jun-woo (3) / Na Seung-yeup (5) / Reyes (1) / Yoo Kang-nam (4) / Ko Seung-min (6) / Jeon Min-jae (7) / Son Ho-young (8) / Jang Du-seong (9) |
| Default | Worst | 4.515 | Son Ho-young (8) / Yoo Kang-nam (4) / Ko Seung-min (6) / Jang Du-seong (9) / Na Seung-yeup (5) / Jeon Min-jae (7) / Jeon Jun-woo (3) / Reyes (1) / Yoon Dong-hee (2) |
| By player | Best | 4.663 | Yoon Dong-hee (2) / Jeon Jun-woo (3) / Ko Seung-min (6) / Reyes (1) / Jeon Min-jae (7) / Yoo Kang-nam (4) / Na Seung-yeup (5) / Son Ho-young (8) / Jang Du-seong (9) |
| By player | Worst | 4.547 | Son Ho-young (8) / Yoo Kang-nam (4) / Ko Seung-min (6) / Jang Du-seong (9) / Na Seung-yeup (5) / Jeon Min-jae (7) / Jeon Jun-woo (3) / Reyes (1) / Yoon Dong-hee (2) |

- With player-specific baserunning, best − worst is 0.117 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.003 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 4.572 runs, SD 0.0193 runs, skewness +0.140, excess kurtosis −0.420.

[Distribution of expected runs per 9 innings over Lotte lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 4.6350 | 0.0000 | 100.0 | Yoon Dong-hee / Jeon Jun-woo / Na Seung-yeup / Reyes / Yoo Kang-nam / Ko Seung-min / Jeon Min-jae / Son Ho-young / Jang Du-seong |
| By PA | 4.6073 | 0.0277 | 96.2 | Reyes / Ko Seung-min / Jeon Jun-woo / Yoon Dong-hee / Na Seung-yeup / Son Ho-young / Jeon Min-jae / Yoo Kang-nam / Jang Du-seong |
| By games | 4.5774 | 0.0576 | 61.5 | Reyes / Ko Seung-min / Jang Du-seong / Jeon Jun-woo / Yoo Kang-nam / Na Seung-yeup / Jeon Min-jae / Son Ho-young / Yoon Dong-hee |
| By OPS | 4.6233 | 0.0117 | 99.8 | Reyes / Yoon Dong-hee / Jeon Jun-woo / Yoo Kang-nam / Jeon Min-jae / Na Seung-yeup / Ko Seung-min / Son Ho-young / Jang Du-seong |
| By OBP | 4.6214 | 0.0136 | 99.6 | Yoon Dong-hee / Reyes / Jeon Jun-woo / Yoo Kang-nam / Ko Seung-min / Na Seung-yeup / Jeon Min-jae / Jang Du-seong / Son Ho-young |
| By SLG | 4.6233 | 0.0117 | 99.8 | Reyes / Yoon Dong-hee / Jeon Jun-woo / Yoo Kang-nam / Jeon Min-jae / Na Seung-yeup / Ko Seung-min / Son Ho-young / Jang Du-seong |
| Overall mean | 4.5718 | 0.0632 |  |  |
| Worst | 4.5152 | 0.1199 | 0.0 | Son Ho-young / Yoo Kang-nam / Ko Seung-min / Jang Du-seong / Na Seung-yeup / Jeon Min-jae / Jeon Jun-woo / Reyes / Yoon Dong-hee |

## Slots by player

- Most frequent placements in the top 1% of lineups: Jang Du-seong #9 59%, Yoon Dong-hee #1 48%, Reyes #4 38%
- Most frequent placements in lineups within 0.010 runs of best: Jang Du-seong #9 87%, Yoon Dong-hee #1 66%, Son Ho-young #8 54%
- Most frequent placements in the bottom 1% of lineups: Yoon Dong-hee #9 61%, Son Ho-young #1 40%, Reyes #8 34%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Reyes | 0.038 | 0.605 | 0.287 | 0.361 | 0.567 |
| Ko Seung-min | 0.039 | 0.636 | 0.364 | 0.480 | 0.673 |
| Jeon Jun-woo | 0.031 | 0.618 | 0.250 | 0.330 | 0.606 |
| Yoon Dong-hee | 0.039 | 0.629 | 0.283 | 0.330 | 0.615 |
| Na Seung-yeup | 0.022 | 0.607 | 0.237 | 0.388 | 0.606 |
| Son Ho-young | 0.067 | 0.707 | 0.461 | 0.371 | 0.541 |
| Jeon Min-jae | 0.037 | 0.643 | 0.325 | 0.405 | 0.626 |
| Yoo Kang-nam | 0.021 | 0.518 | 0.267 | 0.330 | 0.528 |
| Jang Du-seong | 0.095 | 0.657 | 0.336 | 0.441 | 0.591 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.120 | [+0.063, +0.182] | 0.0% |
| Best − PA order | +0.028 | [−0.007, +0.066] | 7.0% |
| Best − OPS order | +0.012 | [−0.017, +0.045] | 20.9% |
| OPS order − PA order | +0.016 | [−0.026, +0.061] | 23.9% |
| Best − games order | +0.058 | [+0.008, +0.109] | 1.3% |
| Games order − PA order | −0.030 | [−0.079, +0.012] | 8.5% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual Lotte lineup is ×1.02 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.524 | 0.491 | 0.033 | 0.0009 | Yoon Dong-hee (2) / Reyes (1) / Na Seung-yeup (4) / Jeon Jun-woo (3) / Yoo Kang-nam (5) / Son Ho-young (8) / Jeon Min-jae (6) / Jang Du-seong (9) / Ko Seung-min (7) | Jang Du-seong (9) / Jeon Min-jae (6) / Ko Seung-min (7) / Son Ho-young (8) / Yoo Kang-nam (5) / Reyes (1) / Na Seung-yeup (4) / Jeon Jun-woo (3) / Yoon Dong-hee (2) |
| ×0.5 | 1.494 | 1.430 | 0.064 | 0.0001 | Yoon Dong-hee (2) / Na Seung-yeup (4) / Jeon Jun-woo (3) / Reyes (1) / Yoo Kang-nam (5) / Ko Seung-min (7) / Jeon Min-jae (6) / Son Ho-young (8) / Jang Du-seong (9) | Son Ho-young (8) / Yoo Kang-nam (5) / Ko Seung-min (7) / Jang Du-seong (9) / Jeon Min-jae (6) / Jeon Jun-woo (3) / Na Seung-yeup (4) / Reyes (1) / Yoon Dong-hee (2) |
| ×1 | 4.471 | 4.354 | 0.117 | 0.0000 | Yoon Dong-hee (2) / Jeon Jun-woo (3) / Na Seung-yeup (5) / Reyes (1) / Yoo Kang-nam (4) / Ko Seung-min (6) / Jeon Min-jae (7) / Son Ho-young (8) / Jang Du-seong (9) | Son Ho-young (8) / Yoo Kang-nam (4) / Ko Seung-min (6) / Jang Du-seong (9) / Na Seung-yeup (5) / Jeon Min-jae (7) / Jeon Jun-woo (3) / Reyes (1) / Yoon Dong-hee (2) |
| ×2 | 12.861 | 12.652 | 0.209 | 0.0000 | Yoon Dong-hee (2) / Jeon Jun-woo (3) / Na Seung-yeup (5) / Reyes (1) / Yoo Kang-nam (4) / Ko Seung-min (6) / Jeon Min-jae (7) / Son Ho-young (9) / Jang Du-seong (8) | Jang Du-seong (8) / Son Ho-young (9) / Yoo Kang-nam (4) / Ko Seung-min (6) / Na Seung-yeup (5) / Jeon Min-jae (7) / Jeon Jun-woo (3) / Reyes (1) / Yoon Dong-hee (2) |
| ×4 | 32.883 | 32.568 | 0.314 | 0.0058 | Reyes (2) / Yoon Dong-hee (1) / Na Seung-yeup (5) / Jeon Jun-woo (3) / Ko Seung-min (6) / Yoo Kang-nam (4) / Jeon Min-jae (7) / Son Ho-young (9) / Jang Du-seong (8) | Jang Du-seong (8) / Son Ho-young (9) / Ko Seung-min (6) / Jeon Min-jae (7) / Na Seung-yeup (5) / Yoo Kang-nam (4) / Jeon Jun-woo (3) / Reyes (2) / Yoon Dong-hee (1) |
