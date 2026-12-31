# Doosan 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine Doosan hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.136 runs (19.6 over 144 games) | 6 |
| Loss of the PA order vs. best | 0.037 runs (5.3 over 144 games) | 8 |
| Percentile of the PA order | 93.0 | 4 |
| Loss of the games order vs. best | 0.042 runs (6.0 over 144 games) | 9 |
| Percentile of the games order | 89.2 | 2 |
| Lineups within 0.010 runs of best | 391 (0.108%) | 5 |
| SD of player skill | 1.276 runs | 3 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Cave (케이브) | 5.37 | 2 |
| 2 | 2 | Jung Soo-bin (정수빈) | 4.42 | 4 |
| 3 | 3 | Yang Eui-ji (양의지) | 7.55 | 1 |
| 4 | 6 | Kim Jae-hwan (김재환) | 5.04 | 3 |
| 5 | 4 | Kang Seung-ho (강승호) | 3.67 | 7 |
| 6 | 5 | Oh Myeong-jin (오명진) | 3.80 | 6 |
| 7 | 8 | Lee Yu-chan (이유찬) | 3.18 | 9 |
| 8 | 7 | Park Jun-soon (박준순) | 3.64 | 8 |
| 9 | 9 | Yang Suk-hwan (양석환) | 4.24 | 5 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 4.538 | Jung Soo-bin (4) / Yang Eui-ji (1) / Kim Jae-hwan (3) / Cave (2) / Yang Suk-hwan (5) / Kang Seung-ho (7) / Park Jun-soon (8) / Oh Myeong-jin (6) / Lee Yu-chan (9) |
| Default | Worst | 4.401 | Park Jun-soon (8) / Oh Myeong-jin (6) / Jung Soo-bin (4) / Lee Yu-chan (9) / Kang Seung-ho (7) / Yang Suk-hwan (5) / Cave (2) / Kim Jae-hwan (3) / Yang Eui-ji (1) |
| By player | Best | 4.595 | Kim Jae-hwan (3) / Jung Soo-bin (4) / Yang Eui-ji (1) / Cave (2) / Yang Suk-hwan (5) / Kang Seung-ho (7) / Park Jun-soon (8) / Oh Myeong-jin (6) / Lee Yu-chan (9) |
| By player | Worst | 4.460 | Park Jun-soon (8) / Oh Myeong-jin (6) / Lee Yu-chan (9) / Jung Soo-bin (4) / Kang Seung-ho (7) / Yang Suk-hwan (5) / Kim Jae-hwan (3) / Cave (2) / Yang Eui-ji (1) |

- With player-specific baserunning, best − worst is 0.135 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.003 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 4.467 runs, SD 0.0224 runs, skewness +0.020, excess kurtosis −0.561.

[Distribution of expected runs per 9 innings over Doosan lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 4.5376 | 0.0000 | 100.0 | Jung Soo-bin / Yang Eui-ji / Kim Jae-hwan / Cave / Yang Suk-hwan / Kang Seung-ho / Park Jun-soon / Oh Myeong-jin / Lee Yu-chan |
| By PA | 4.5005 | 0.0371 | 93.0 | Cave / Jung Soo-bin / Yang Eui-ji / Kim Jae-hwan / Kang Seung-ho / Oh Myeong-jin / Lee Yu-chan / Park Jun-soon / Yang Suk-hwan |
| By games | 4.4957 | 0.0419 | 89.2 | Cave / Jung Soo-bin / Yang Eui-ji / Kang Seung-ho / Oh Myeong-jin / Kim Jae-hwan / Park Jun-soon / Lee Yu-chan / Yang Suk-hwan |
| By OPS | 4.5237 | 0.0139 | 99.8 | Yang Eui-ji / Cave / Kim Jae-hwan / Yang Suk-hwan / Jung Soo-bin / Oh Myeong-jin / Park Jun-soon / Kang Seung-ho / Lee Yu-chan |
| By OBP | 4.5085 | 0.0291 | 97.2 | Yang Eui-ji / Jung Soo-bin / Kim Jae-hwan / Cave / Lee Yu-chan / Oh Myeong-jin / Yang Suk-hwan / Park Jun-soon / Kang Seung-ho |
| By SLG | 4.5248 | 0.0128 | 99.8 | Yang Eui-ji / Cave / Kim Jae-hwan / Yang Suk-hwan / Park Jun-soon / Kang Seung-ho / Oh Myeong-jin / Jung Soo-bin / Lee Yu-chan |
| Overall mean | 4.4671 | 0.0705 |  |  |
| Worst | 4.4014 | 0.1362 | 0.0 | Park Jun-soon / Oh Myeong-jin / Jung Soo-bin / Lee Yu-chan / Kang Seung-ho / Yang Suk-hwan / Cave / Kim Jae-hwan / Yang Eui-ji |

## Slots by player

- Most frequent placements in the top 1% of lineups: Lee Yu-chan #9 53%, Yang Eui-ji #1 35%, Kim Jae-hwan #2 31%
- Most frequent placements in lineups within 0.010 runs of best: Lee Yu-chan #9 84%, Cave #4 50%, Kim Jae-hwan #2 38%
- Most frequent placements in the bottom 1% of lineups: Yang Eui-ji #9 80%, Cave #8 40%, Cave #7 33%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Cave | 0.092 | 0.641 | 0.297 | 0.364 | 0.659 |
| Jung Soo-bin | 0.122 | 0.796 | 0.463 | 0.411 | 0.672 |
| Yang Eui-ji | 0.038 | 0.625 | 0.210 | 0.330 | 0.608 |
| Kim Jae-hwan | 0.061 | 0.608 | 0.242 | 0.330 | 0.608 |
| Kang Seung-ho | 0.126 | 0.693 | 0.267 | 0.477 | 0.635 |
| Oh Myeong-jin | 0.048 | 0.608 | 0.237 | 0.273 | 0.583 |
| Lee Yu-chan | 0.095 | 0.721 | 0.274 | 0.437 | 0.572 |
| Park Jun-soon | 0.089 | 0.625 | 0.282 | 0.405 | 0.659 |
| Yang Suk-hwan | 0.042 | 0.690 | 0.260 | 0.377 | 0.643 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.136 | [+0.071, +0.211] | 0.0% |
| Best − PA order | +0.037 | [+0.000, +0.079] | 2.4% |
| Best − OPS order | +0.014 | [−0.016, +0.048] | 20.6% |
| OPS order − PA order | +0.023 | [−0.021, +0.069] | 12.6% |
| Best − games order | +0.042 | [−0.001, +0.091] | 3.1% |
| Games order − PA order | −0.005 | [−0.028, +0.017] | 35.9% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual Doosan lineup is ×1.01 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.570 | 0.534 | 0.036 | 0.0051 | Yang Eui-ji (1) / Cave (2) / Jung Soo-bin (5) / Kim Jae-hwan (3) / Kang Seung-ho (6) / Park Jun-soon (7) / Yang Suk-hwan (4) / Oh Myeong-jin (8) / Lee Yu-chan (9) | Lee Yu-chan (9) / Park Jun-soon (7) / Oh Myeong-jin (8) / Jung Soo-bin (5) / Kang Seung-ho (6) / Cave (2) / Kim Jae-hwan (3) / Yang Suk-hwan (4) / Yang Eui-ji (1) |
| ×0.5 | 1.554 | 1.481 | 0.072 | 0.0023 | Kim Jae-hwan (3) / Cave (2) / Jung Soo-bin (5) / Yang Eui-ji (1) / Yang Suk-hwan (4) / Park Jun-soon (8) / Kang Seung-ho (6) / Oh Myeong-jin (7) / Lee Yu-chan (9) | Park Jun-soon (8) / Lee Yu-chan (9) / Jung Soo-bin (5) / Oh Myeong-jin (7) / Kang Seung-ho (6) / Yang Suk-hwan (4) / Cave (2) / Kim Jae-hwan (3) / Yang Eui-ji (1) |
| ×1 | 4.481 | 4.346 | 0.135 | 0.0000 | Jung Soo-bin (4) / Yang Eui-ji (1) / Kim Jae-hwan (3) / Cave (2) / Yang Suk-hwan (5) / Kang Seung-ho (7) / Park Jun-soon (8) / Oh Myeong-jin (6) / Lee Yu-chan (9) | Park Jun-soon (8) / Oh Myeong-jin (6) / Jung Soo-bin (4) / Lee Yu-chan (9) / Kang Seung-ho (7) / Yang Suk-hwan (5) / Cave (2) / Kim Jae-hwan (3) / Yang Eui-ji (1) |
| ×2 | 12.617 | 12.361 | 0.256 | 0.0000 | Jung Soo-bin (4) / Yang Eui-ji (1) / Kim Jae-hwan (3) / Cave (2) / Yang Suk-hwan (5) / Kang Seung-ho (7) / Park Jun-soon (8) / Oh Myeong-jin (6) / Lee Yu-chan (9) | Lee Yu-chan (9) / Park Jun-soon (8) / Jung Soo-bin (4) / Oh Myeong-jin (6) / Kang Seung-ho (7) / Yang Suk-hwan (5) / Kim Jae-hwan (3) / Cave (2) / Yang Eui-ji (1) |
| ×4 | 31.957 | 31.561 | 0.397 | 0.0004 | Yang Eui-ji (1) / Jung Soo-bin (4) / Kim Jae-hwan (2) / Cave (3) / Yang Suk-hwan (5) / Kang Seung-ho (8) / Park Jun-soon (9) / Oh Myeong-jin (6) / Lee Yu-chan (7) | Lee Yu-chan (7) / Park Jun-soon (9) / Oh Myeong-jin (6) / Jung Soo-bin (4) / Kang Seung-ho (8) / Yang Suk-hwan (5) / Kim Jae-hwan (2) / Cave (3) / Yang Eui-ji (1) |
