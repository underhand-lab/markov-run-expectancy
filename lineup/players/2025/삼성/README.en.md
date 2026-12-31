# Samsung 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine Samsung hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.210 runs (30.3 over 144 games) | 1 |
| Loss of the PA order vs. best | 0.079 runs (11.3 over 144 games) | 2 |
| Percentile of the PA order | 87.7 | 5 |
| Loss of the games order vs. best | 0.088 runs (12.7 over 144 games) | 4 |
| Percentile of the games order | 80.1 | 4 |
| Lineups within 0.010 runs of best | 123 (0.034%) | 9 |
| SD of player skill | 1.474 runs | 2 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Diaz (디아즈) | 8.08 | 1 |
| 2 | 2 | Koo Ja-wook (구자욱) | 7.31 | 3 |
| 3 | 3 | Lee Jae-hyeon (이재현) | 5.35 | 4 |
| 4 | 5 | Kim Sung-yoon (김성윤) | 7.37 | 2 |
| 5 | 7 | Kim Young-woong (김영웅) | 4.92 | 6 |
| 6 | 6 | Kang Min-ho (강민호) | 4.71 | 7 |
| 7 | 4 | Ryu Ji-hyuk (류지혁) | 3.81 | 9 |
| 8 | 8 | Kim Ji-chan (김지찬) | 4.11 | 8 |
| 9 | 9 | Park Byung-ho (박병호) | 5.00 | 5 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 5.647 | Kim Sung-yoon (2) / Koo Ja-wook (3) / Lee Jae-hyeon (4) / Diaz (1) / Kang Min-ho (7) / Park Byung-ho (5) / Kim Young-woong (6) / Ryu Ji-hyuk (9) / Kim Ji-chan (8) |
| Default | Worst | 5.438 | Kim Young-woong (6) / Lee Jae-hyeon (4) / Kim Ji-chan (8) / Ryu Ji-hyuk (9) / Kang Min-ho (7) / Park Byung-ho (5) / Diaz (1) / Koo Ja-wook (3) / Kim Sung-yoon (2) |
| By player | Best | 5.700 | Kim Sung-yoon (2) / Koo Ja-wook (3) / Lee Jae-hyeon (4) / Diaz (1) / Kang Min-ho (7) / Park Byung-ho (5) / Kim Young-woong (6) / Kim Ji-chan (8) / Ryu Ji-hyuk (9) |
| By player | Worst | 5.477 | Kang Min-ho (7) / Ryu Ji-hyuk (9) / Kim Ji-chan (8) / Lee Jae-hyeon (4) / Park Byung-ho (5) / Kim Young-woong (6) / Diaz (1) / Koo Ja-wook (3) / Kim Sung-yoon (2) |

- With player-specific baserunning, best − worst is 0.224 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.001 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 5.535 runs, SD 0.0292 runs, skewness +0.125, excess kurtosis +0.033.

[Distribution of expected runs per 9 innings over Samsung lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 5.6475 | 0.0000 | 100.0 | Kim Sung-yoon / Koo Ja-wook / Lee Jae-hyeon / Diaz / Kang Min-ho / Park Byung-ho / Kim Young-woong / Ryu Ji-hyuk / Kim Ji-chan |
| By PA | 5.5688 | 0.0787 | 87.7 | Diaz / Koo Ja-wook / Lee Jae-hyeon / Kim Sung-yoon / Kim Young-woong / Kang Min-ho / Ryu Ji-hyuk / Kim Ji-chan / Park Byung-ho |
| By games | 5.5593 | 0.0883 | 80.1 | Diaz / Koo Ja-wook / Lee Jae-hyeon / Ryu Ji-hyuk / Kim Sung-yoon / Kang Min-ho / Kim Young-woong / Kim Ji-chan / Park Byung-ho |
| By OPS | 5.5890 | 0.0586 | 96.4 | Diaz / Koo Ja-wook / Kim Sung-yoon / Lee Jae-hyeon / Kim Young-woong / Park Byung-ho / Kang Min-ho / Kim Ji-chan / Ryu Ji-hyuk |
| By OBP | 5.5898 | 0.0577 | 96.6 | Kim Sung-yoon / Koo Ja-wook / Diaz / Kim Ji-chan / Lee Jae-hyeon / Ryu Ji-hyuk / Kang Min-ho / Kim Young-woong / Park Byung-ho |
| By SLG | 5.5848 | 0.0628 | 95.2 | Diaz / Koo Ja-wook / Kim Sung-yoon / Kim Young-woong / Park Byung-ho / Lee Jae-hyeon / Kang Min-ho / Ryu Ji-hyuk / Kim Ji-chan |
| Overall mean | 5.5351 | 0.1125 |  |  |
| Worst | 5.4375 | 0.2101 | 0.0 | Kim Young-woong / Lee Jae-hyeon / Kim Ji-chan / Ryu Ji-hyuk / Kang Min-ho / Park Byung-ho / Diaz / Koo Ja-wook / Kim Sung-yoon |

## Slots by player

- Most frequent placements in the top 1% of lineups: Kim Sung-yoon #1 50%, Diaz #4 44%, Kim Sung-yoon #2 35%
- Most frequent placements in lineups within 0.010 runs of best: Diaz #3 72%, Kim Sung-yoon #1 67%, Koo Ja-wook #2 63%
- Most frequent placements in the bottom 1% of lineups: Kim Sung-yoon #9 45%, Diaz #8 42%, Koo Ja-wook #9 37%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Diaz | 0.022 | 0.504 | 0.257 | 0.320 | 0.590 |
| Koo Ja-wook | 0.029 | 0.683 | 0.343 | 0.384 | 0.522 |
| Lee Jae-hyeon | 0.033 | 0.610 | 0.250 | 0.411 | 0.598 |
| Kim Sung-yoon | 0.110 | 0.674 | 0.306 | 0.384 | 0.671 |
| Kim Young-woong | 0.053 | 0.622 | 0.271 | 0.413 | 0.590 |
| Kang Min-ho | 0.032 | 0.574 | 0.218 | 0.371 | 0.615 |
| Ryu Ji-hyuk | 0.072 | 0.666 | 0.311 | 0.367 | 0.605 |
| Kim Ji-chan | 0.133 | 0.768 | 0.359 | 0.404 | 0.660 |
| Park Byung-ho | 0.031 | 0.636 | 0.241 | 0.360 | 0.643 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.210 | [+0.134, +0.292] | 0.0% |
| Best − PA order | +0.079 | [+0.034, +0.131] | 0.1% |
| Best − OPS order | +0.059 | [+0.012, +0.109] | 0.8% |
| OPS order − PA order | +0.020 | [−0.009, +0.053] | 9.2% |
| Best − games order | +0.088 | [+0.045, +0.142] | 0.0% |
| Games order − PA order | −0.010 | [−0.046, +0.026] | 28.6% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual Samsung lineup is ×1.16 on this scale.
- An experiment with the actual record as ×1 and detailed results by multiplier are on separate pages: [Actual-record baseline](../../생산성-배율/삼성-실제-기록-기준.md), [League-environment baseline](../../생산성-배율/삼성-리그-환경-기준.md).

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.625 | 0.573 | 0.052 | 0.0025 | Koo Ja-wook (2) / Diaz (1) / Park Byung-ho (3) / Kim Young-woong (5) / Kang Min-ho (7) / Ryu Ji-hyuk (9) / Lee Jae-hyeon (6) / Kim Sung-yoon (4) / Kim Ji-chan (8) | Kim Ji-chan (8) / Ryu Ji-hyuk (9) / Lee Jae-hyeon (6) / Kang Min-ho (7) / Kim Young-woong (5) / Kim Sung-yoon (4) / Park Byung-ho (3) / Diaz (1) / Koo Ja-wook (2) |
| ×0.5 | 1.630 | 1.532 | 0.099 | 0.0004 | Kim Sung-yoon (3) / Koo Ja-wook (2) / Diaz (1) / Kang Min-ho (7) / Kim Young-woong (5) / Park Byung-ho (4) / Lee Jae-hyeon (6) / Ryu Ji-hyuk (9) / Kim Ji-chan (8) | Ryu Ji-hyuk (9) / Kang Min-ho (7) / Lee Jae-hyeon (6) / Kim Ji-chan (8) / Kim Young-woong (5) / Kim Sung-yoon (3) / Park Byung-ho (4) / Diaz (1) / Koo Ja-wook (2) |
| ×1 | 4.511 | 4.335 | 0.177 | 0.0000 | Kim Sung-yoon (2) / Koo Ja-wook (3) / Diaz (1) / Kang Min-ho (7) / Lee Jae-hyeon (4) / Park Byung-ho (5) / Kim Young-woong (6) / Ryu Ji-hyuk (9) / Kim Ji-chan (8) | Kim Young-woong (6) / Lee Jae-hyeon (4) / Kim Ji-chan (8) / Ryu Ji-hyuk (9) / Kang Min-ho (7) / Park Byung-ho (5) / Diaz (1) / Koo Ja-wook (3) / Kim Sung-yoon (2) |
| ×2 | 12.395 | 12.052 | 0.343 | 0.0105 | Kim Sung-yoon (2) / Koo Ja-wook (3) / Lee Jae-hyeon (4) / Diaz (1) / Kang Min-ho (7) / Park Byung-ho (6) / Kim Young-woong (5) / Ryu Ji-hyuk (9) / Kim Ji-chan (8) | Kim Young-woong (5) / Lee Jae-hyeon (4) / Kim Ji-chan (8) / Ryu Ji-hyuk (9) / Kang Min-ho (7) / Park Byung-ho (6) / Diaz (1) / Koo Ja-wook (3) / Kim Sung-yoon (2) |
| ×4 | 31.160 | 30.643 | 0.517 | 0.0209 | Kim Sung-yoon (1) / Koo Ja-wook (2) / Lee Jae-hyeon (4) / Diaz (3) / Kim Young-woong (6) / Kang Min-ho (7) / Park Byung-ho (8) / Ryu Ji-hyuk (9) / Kim Ji-chan (5) | Park Byung-ho (8) / Lee Jae-hyeon (4) / Kim Ji-chan (5) / Ryu Ji-hyuk (9) / Kang Min-ho (7) / Kim Young-woong (6) / Diaz (3) / Koo Ja-wook (2) / Kim Sung-yoon (1) |
