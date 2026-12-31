# NC 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine NC hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.166 runs (23.9 over 144 games) | 4 |
| Loss of the PA order vs. best | 0.083 runs (11.9 over 144 games) | 1 |
| Percentile of the PA order | 64.5 | 9 |
| Loss of the games order vs. best | 0.101 runs (14.5 over 144 games) | 2 |
| Percentile of the games order | 38.2 | 8 |
| Lineups within 0.010 runs of best | 142 (0.039%) | 8 |
| SD of player skill | 1.125 runs | 6 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Kim Ju-won (김주원) | 6.01 | 2 |
| 2 | 2 | Kim Hwi-jip (김휘집) | 5.12 | 6 |
| 3 | 7 | Park Min-woo (박민우) | 5.82 | 3 |
| 4 | 3 | Kwon Hui-dong (권희동) | 5.62 | 4 |
| 5 | 5 | Choi Won-jun (최원준) | 3.05 | 9 |
| 6 | 6 | Park Kun-woo (박건우) | 5.50 | 5 |
| 7 | 8 | Davidson (데이비슨) | 6.89 | 1 |
| 8 | 4 | Kim Hyung-jun (김형준) | 4.50 | 7 |
| 9 | 9 | Lee Woo-sung (이우성) | 3.87 | 8 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 5.156 | Kwon Hui-dong (4) / Park Min-woo (3) / Kim Ju-won (2) / Park Kun-woo (5) / Davidson (1) / Kim Hwi-jip (6) / Kim Hyung-jun (7) / Lee Woo-sung (8) / Choi Won-jun (9) |
| Default | Worst | 4.990 | Choi Won-jun (9) / Lee Woo-sung (8) / Park Min-woo (3) / Kim Hyung-jun (7) / Kim Hwi-jip (6) / Davidson (1) / Park Kun-woo (5) / Kim Ju-won (2) / Kwon Hui-dong (4) |
| By player | Best | 5.172 | Kim Ju-won (2) / Kwon Hui-dong (4) / Park Min-woo (3) / Park Kun-woo (5) / Davidson (1) / Kim Hwi-jip (6) / Kim Hyung-jun (7) / Choi Won-jun (9) / Lee Woo-sung (8) |
| By player | Worst | 5.008 | Kim Hyung-jun (7) / Lee Woo-sung (8) / Kwon Hui-dong (4) / Choi Won-jun (9) / Kim Hwi-jip (6) / Davidson (1) / Park Kun-woo (5) / Park Min-woo (3) / Kim Ju-won (2) |

- With player-specific baserunning, best − worst is 0.164 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.003 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 5.064 runs, SD 0.0257 runs, skewness +0.276, excess kurtosis −0.348.

[Distribution of expected runs per 9 innings over NC lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 5.1559 | 0.0000 | 100.0 | Kwon Hui-dong / Park Min-woo / Kim Ju-won / Park Kun-woo / Davidson / Kim Hwi-jip / Kim Hyung-jun / Lee Woo-sung / Choi Won-jun |
| By PA | 5.0733 | 0.0827 | 64.5 | Kim Ju-won / Kim Hwi-jip / Park Min-woo / Kwon Hui-dong / Choi Won-jun / Park Kun-woo / Davidson / Kim Hyung-jun / Lee Woo-sung |
| By games | 5.0549 | 0.1010 | 38.2 | Kim Ju-won / Kim Hwi-jip / Kwon Hui-dong / Kim Hyung-jun / Choi Won-jun / Park Kun-woo / Park Min-woo / Davidson / Lee Woo-sung |
| By OPS | 5.0965 | 0.0594 | 88.2 | Davidson / Kim Ju-won / Park Min-woo / Park Kun-woo / Kim Hwi-jip / Kwon Hui-dong / Kim Hyung-jun / Lee Woo-sung / Choi Won-jun |
| By OBP | 5.1439 | 0.0121 | 99.9 | Kwon Hui-dong / Park Min-woo / Kim Ju-won / Park Kun-woo / Kim Hwi-jip / Davidson / Lee Woo-sung / Kim Hyung-jun / Choi Won-jun |
| By SLG | 5.0913 | 0.0647 | 84.1 | Davidson / Kim Ju-won / Park Kun-woo / Park Min-woo / Kim Hwi-jip / Kim Hyung-jun / Kwon Hui-dong / Lee Woo-sung / Choi Won-jun |
| Overall mean | 5.0645 | 0.0915 |  |  |
| Worst | 4.9899 | 0.1660 | 0.0 | Choi Won-jun / Lee Woo-sung / Park Min-woo / Kim Hyung-jun / Kim Hwi-jip / Davidson / Park Kun-woo / Kim Ju-won / Kwon Hui-dong |

## Slots by player

- Most frequent placements in the top 1% of lineups: Kwon Hui-dong #1 45%, Choi Won-jun #9 35%, Davidson #4 35%
- Most frequent placements in lineups within 0.010 runs of best: Kwon Hui-dong #1 85%, Davidson #5 58%, Kim Hyung-jun #7 49%
- Most frequent placements in the bottom 1% of lineups: Choi Won-jun #1 60%, Kwon Hui-dong #9 32%, Davidson #7 32%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Kim Ju-won | 0.159 | 0.646 | 0.362 | 0.404 | 0.651 |
| Kim Hwi-jip | 0.052 | 0.607 | 0.215 | 0.405 | 0.590 |
| Park Min-woo | 0.120 | 0.701 | 0.482 | 0.437 | 0.591 |
| Kwon Hui-dong | 0.033 | 0.666 | 0.327 | 0.437 | 0.621 |
| Choi Won-jun | 0.112 | 0.612 | 0.364 | 0.478 | 0.630 |
| Park Kun-woo | 0.044 | 0.707 | 0.315 | 0.477 | 0.526 |
| Davidson | 0.031 | 0.601 | 0.198 | 0.404 | 0.643 |
| Kim Hyung-jun | 0.034 | 0.545 | 0.188 | 0.293 | 0.486 |
| Lee Woo-sung | 0.036 | 0.523 | 0.345 | 0.344 | 0.646 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.166 | [+0.089, +0.274] | 0.0% |
| Best − PA order | +0.083 | [+0.031, +0.139] | 0.2% |
| Best − OPS order | +0.059 | [+0.020, +0.105] | 0.1% |
| OPS order − PA order | +0.023 | [−0.025, +0.069] | 16.0% |
| Best − games order | +0.101 | [+0.043, +0.166] | 0.1% |
| Games order − PA order | −0.018 | [−0.059, +0.023] | 18.1% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual NC lineup is ×1.09 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.607 | 0.564 | 0.043 | 0.0124 | Davidson (1) / Kim Hwi-jip (3) / Kim Hyung-jun (4) / Kim Ju-won (2) / Park Min-woo (6) / Choi Won-jun (9) / Park Kun-woo (5) / Kwon Hui-dong (7) / Lee Woo-sung (8) | Choi Won-jun (9) / Lee Woo-sung (8) / Park Min-woo (6) / Kim Hyung-jun (4) / Park Kun-woo (5) / Kim Ju-won (2) / Kim Hwi-jip (3) / Davidson (1) / Kwon Hui-dong (7) |
| ×0.5 | 1.605 | 1.528 | 0.078 | 0.0047 | Kwon Hui-dong (6) / Kim Ju-won (2) / Davidson (1) / Park Min-woo (3) / Park Kun-woo (4) / Kim Hwi-jip (5) / Kim Hyung-jun (7) / Lee Woo-sung (8) / Choi Won-jun (9) | Choi Won-jun (9) / Park Kun-woo (4) / Kwon Hui-dong (6) / Lee Woo-sung (8) / Kim Hyung-jun (7) / Park Min-woo (3) / Kim Hwi-jip (5) / Davidson (1) / Kim Ju-won (2) |
| ×1 | 4.519 | 4.369 | 0.149 | 0.0000 | Kwon Hui-dong (4) / Park Min-woo (3) / Kim Ju-won (2) / Park Kun-woo (5) / Davidson (1) / Kim Hwi-jip (6) / Kim Hyung-jun (7) / Lee Woo-sung (8) / Choi Won-jun (9) | Choi Won-jun (9) / Lee Woo-sung (8) / Park Min-woo (3) / Kim Hyung-jun (7) / Kim Hwi-jip (6) / Davidson (1) / Park Kun-woo (5) / Kim Ju-won (2) / Kwon Hui-dong (4) |
| ×2 | 12.544 | 12.239 | 0.305 | 0.0007 | Park Min-woo (4) / Kwon Hui-dong (3) / Kim Ju-won (2) / Park Kun-woo (5) / Davidson (1) / Kim Hwi-jip (6) / Kim Hyung-jun (7) / Lee Woo-sung (8) / Choi Won-jun (9) | Choi Won-jun (9) / Kim Hyung-jun (7) / Park Kun-woo (5) / Lee Woo-sung (8) / Kim Hwi-jip (6) / Davidson (1) / Kim Ju-won (2) / Park Min-woo (4) / Kwon Hui-dong (3) |
| ×4 | 31.635 | 31.132 | 0.503 | 0.0226 | Park Min-woo (3) / Kwon Hui-dong (1) / Kim Ju-won (2) / Park Kun-woo (5) / Kim Hwi-jip (6) / Davidson (4) / Choi Won-jun (9) / Kim Hyung-jun (7) / Lee Woo-sung (8) | Choi Won-jun (9) / Lee Woo-sung (8) / Kim Hyung-jun (7) / Kim Hwi-jip (6) / Davidson (4) / Kim Ju-won (2) / Park Kun-woo (5) / Park Min-woo (3) / Kwon Hui-dong (1) |
