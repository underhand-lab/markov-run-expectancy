# SSG 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine SSG hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.174 runs (25.0 over 144 games) | 2 |
| Loss of the PA order vs. best | 0.071 runs (10.2 over 144 games) | 3 |
| Percentile of the PA order | 84.3 | 7 |
| Loss of the games order vs. best | 0.126 runs (18.1 over 144 games) | 1 |
| Percentile of the games order | 10.8 | 10 |
| Lineups within 0.010 runs of best | 38 (0.010%) | 10 |
| SD of player skill | 1.219 runs | 4 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Choi Ji-hoon (최지훈) | 4.20 | 6 |
| 2 | 5 | Park Seong-han (박성한) | 5.40 | 3 |
| 3 | 4 | Han Yoo-seom (한유섬) | 4.98 | 4 |
| 4 | 3 | Ko Myeong-jun (고명준) | 4.25 | 5 |
| 5 | 2 | Jung Jun-jae (정준재) | 3.37 | 8 |
| 6 | 8 | Heredia (에레디아) | 6.77 | 1 |
| 7 | 9 | Choi Jeong (최정) | 6.03 | 2 |
| 8 | 6 | Cho Hyeong-woo (조형우) | 2.89 | 9 |
| 9 | 7 | An Sang-hyun (안상현) | 3.80 | 7 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 4.640 | Park Seong-han (3) / Heredia (1) / Choi Jeong (2) / Han Yoo-seom (4) / Choi Ji-hoon (6) / Ko Myeong-jun (5) / An Sang-hyun (7) / Cho Hyeong-woo (9) / Jung Jun-jae (8) |
| Default | Worst | 4.466 | Cho Hyeong-woo (9) / Choi Ji-hoon (6) / Park Seong-han (3) / Jung Jun-jae (8) / An Sang-hyun (7) / Ko Myeong-jun (5) / Han Yoo-seom (4) / Choi Jeong (2) / Heredia (1) |
| By player | Best | 4.658 | Park Seong-han (3) / Heredia (1) / Choi Jeong (2) / Han Yoo-seom (4) / Choi Ji-hoon (6) / An Sang-hyun (7) / Ko Myeong-jun (5) / Cho Hyeong-woo (9) / Jung Jun-jae (8) |
| By player | Worst | 4.494 | Cho Hyeong-woo (9) / Choi Ji-hoon (6) / Park Seong-han (3) / Jung Jun-jae (8) / An Sang-hyun (7) / Han Yoo-seom (4) / Ko Myeong-jun (5) / Choi Jeong (2) / Heredia (1) |

- With player-specific baserunning, best − worst is 0.165 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.000 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 4.544 runs, SD 0.0242 runs, skewness +0.206, excess kurtosis −0.180.

[Distribution of expected runs per 9 innings over SSG lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 4.6398 | 0.0000 | 100.0 | Park Seong-han / Heredia / Choi Jeong / Han Yoo-seom / Choi Ji-hoon / Ko Myeong-jun / An Sang-hyun / Cho Hyeong-woo / Jung Jun-jae |
| By PA | 4.5686 | 0.0712 | 84.3 | Choi Ji-hoon / Park Seong-han / Han Yoo-seom / Ko Myeong-jun / Jung Jun-jae / Heredia / Choi Jeong / Cho Hyeong-woo / An Sang-hyun |
| By games | 4.5140 | 0.1258 | 10.8 | Choi Ji-hoon / Jung Jun-jae / Ko Myeong-jun / Han Yoo-seom / Park Seong-han / Cho Hyeong-woo / An Sang-hyun / Heredia / Choi Jeong |
| By OPS | 4.6060 | 0.0338 | 99.3 | Heredia / Choi Jeong / Han Yoo-seom / Park Seong-han / Ko Myeong-jun / Choi Ji-hoon / An Sang-hyun / Jung Jun-jae / Cho Hyeong-woo |
| By OBP | 4.6090 | 0.0308 | 99.6 | Heredia / Park Seong-han / Choi Jeong / Han Yoo-seom / Choi Ji-hoon / Jung Jun-jae / An Sang-hyun / Ko Myeong-jun / Cho Hyeong-woo |
| By SLG | 4.6020 | 0.0377 | 98.9 | Heredia / Choi Jeong / Ko Myeong-jun / Han Yoo-seom / Park Seong-han / An Sang-hyun / Choi Ji-hoon / Cho Hyeong-woo / Jung Jun-jae |
| Overall mean | 4.5437 | 0.0961 |  |  |
| Worst | 4.4659 | 0.1739 | 0.0 | Cho Hyeong-woo / Choi Ji-hoon / Park Seong-han / Jung Jun-jae / An Sang-hyun / Ko Myeong-jun / Han Yoo-seom / Choi Jeong / Heredia |

## Slots by player

- Most frequent placements in the top 1% of lineups: Park Seong-han #1 46%, Jung Jun-jae #9 40%, Cho Hyeong-woo #8 31%
- Most frequent placements in lineups within 0.010 runs of best: Park Seong-han #1 89%, Jung Jun-jae #9 89%, Heredia #2 76%
- Most frequent placements in the bottom 1% of lineups: Heredia #9 48%, Cho Hyeong-woo #1 40%, Choi Jeong #8 36%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Choi Ji-hoon | 0.129 | 0.607 | 0.277 | 0.441 | 0.621 |
| Park Seong-han | 0.037 | 0.635 | 0.208 | 0.390 | 0.505 |
| Han Yoo-seom | 0.023 | 0.582 | 0.264 | 0.371 | 0.659 |
| Ko Myeong-jun | 0.028 | 0.551 | 0.243 | 0.404 | 0.621 |
| Jung Jun-jae | 0.205 | 0.591 | 0.369 | 0.388 | 0.660 |
| Heredia | 0.024 | 0.618 | 0.280 | 0.413 | 0.615 |
| Choi Jeong | 0.030 | 0.676 | 0.299 | 0.297 | 0.572 |
| Cho Hyeong-woo | 0.025 | 0.616 | 0.235 | 0.424 | 0.606 |
| An Sang-hyun | 0.134 | 0.608 | 0.315 | 0.405 | 0.572 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.174 | [+0.095, +0.260] | 0.0% |
| Best − PA order | +0.071 | [+0.027, +0.121] | 0.1% |
| Best − OPS order | +0.034 | [+0.006, +0.064] | 1.1% |
| OPS order − PA order | +0.037 | [−0.005, +0.086] | 4.5% |
| Best − games order | +0.126 | [+0.066, +0.198] | 0.0% |
| Games order − PA order | −0.055 | [−0.089, −0.025] | 0.0% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual SSG lineup is ×1.02 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.577 | 0.535 | 0.042 | 0.0033 | Heredia (2) / Choi Jeong (1) / Ko Myeong-jun (4) / Han Yoo-seom (3) / An Sang-hyun (7) / Cho Hyeong-woo (8) / Jung Jun-jae (9) / Park Seong-han (5) / Choi Ji-hoon (6) | Cho Hyeong-woo (8) / Jung Jun-jae (9) / Park Seong-han (5) / An Sang-hyun (7) / Choi Ji-hoon (6) / Han Yoo-seom (3) / Ko Myeong-jun (4) / Choi Jeong (1) / Heredia (2) |
| ×0.5 | 1.567 | 1.480 | 0.088 | 0.0000 | Park Seong-han (4) / Heredia (1) / Choi Jeong (2) / Han Yoo-seom (3) / Choi Ji-hoon (6) / Ko Myeong-jun (5) / An Sang-hyun (7) / Cho Hyeong-woo (9) / Jung Jun-jae (8) | Cho Hyeong-woo (9) / Choi Ji-hoon (6) / Park Seong-han (4) / Jung Jun-jae (8) / An Sang-hyun (7) / Han Yoo-seom (3) / Ko Myeong-jun (5) / Choi Jeong (2) / Heredia (1) |
| ×1 | 4.514 | 4.344 | 0.171 | 0.0000 | Park Seong-han (3) / Heredia (1) / Choi Jeong (2) / Han Yoo-seom (4) / Choi Ji-hoon (6) / Ko Myeong-jun (5) / An Sang-hyun (7) / Cho Hyeong-woo (9) / Jung Jun-jae (8) | Cho Hyeong-woo (9) / Choi Ji-hoon (6) / Park Seong-han (3) / Jung Jun-jae (8) / An Sang-hyun (7) / Ko Myeong-jun (5) / Han Yoo-seom (4) / Choi Jeong (2) / Heredia (1) |
| ×2 | 12.695 | 12.375 | 0.320 | 0.0000 | Park Seong-han (3) / Heredia (1) / Choi Jeong (2) / Han Yoo-seom (4) / Choi Ji-hoon (5) / Ko Myeong-jun (6) / An Sang-hyun (7) / Cho Hyeong-woo (9) / Jung Jun-jae (8) | Cho Hyeong-woo (9) / An Sang-hyun (7) / Choi Ji-hoon (5) / Jung Jun-jae (8) / Ko Myeong-jun (6) / Han Yoo-seom (4) / Choi Jeong (2) / Heredia (1) / Park Seong-han (3) |
| ×4 | 32.132 | 31.623 | 0.509 | 0.0083 | Heredia (1) / Park Seong-han (2) / Choi Jeong (3) / Han Yoo-seom (4) / Choi Ji-hoon (5) / An Sang-hyun (7) / Ko Myeong-jun (8) / Cho Hyeong-woo (9) / Jung Jun-jae (6) | Jung Jun-jae (6) / Cho Hyeong-woo (9) / An Sang-hyun (7) / Choi Ji-hoon (5) / Ko Myeong-jun (8) / Choi Jeong (3) / Han Yoo-seom (4) / Heredia (1) / Park Seong-han (2) |
