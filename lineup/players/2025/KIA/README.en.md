# KIA 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine KIA hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.149 runs (21.4 over 144 games) | 5 |
| Loss of the PA order vs. best | 0.041 runs (5.9 over 144 games) | 7 |
| Percentile of the PA order | 94.7 | 3 |
| Loss of the games order vs. best | 0.055 runs (8.0 over 144 games) | 8 |
| Percentile of the games order | 84.6 | 3 |
| Lineups within 0.010 runs of best | 224 (0.062%) | 7 |
| SD of player skill | 1.097 runs | 7 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Park Chan-ho (박찬호) | 4.51 | 7 |
| 2 | 2 | Choi Hyoung-woo (최형우) | 7.39 | 1 |
| 3 | 4 | Wisdom (위즈덤) | 5.78 | 4 |
| 4 | 3 | Oh Sun-woo (오선우) | 4.58 | 6 |
| 5 | 5 | Kim Ho-ryeong (김호령) | 5.33 | 5 |
| 6 | 9 | Na Sung-bum (나성범) | 6.04 | 3 |
| 7 | 8 | Kim Sun-bin (김선빈) | 6.12 | 2 |
| 8 | 6 | Han Jun-su (한준수) | 3.80 | 9 |
| 9 | 7 | Kim Tae-gun (김태군) | 4.21 | 8 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 5.294 | Kim Sun-bin (2) / Na Sung-bum (3) / Choi Hyoung-woo (1) / Wisdom (4) / Kim Ho-ryeong (5) / Oh Sun-woo (6) / Han Jun-su (9) / Kim Tae-gun (8) / Park Chan-ho (7) |
| Default | Worst | 5.146 | Oh Sun-woo (6) / Kim Tae-gun (8) / Kim Ho-ryeong (5) / Park Chan-ho (7) / Han Jun-su (9) / Wisdom (4) / Choi Hyoung-woo (1) / Kim Sun-bin (2) / Na Sung-bum (3) |
| By player | Best | 5.349 | Kim Ho-ryeong (5) / Kim Sun-bin (2) / Na Sung-bum (3) / Choi Hyoung-woo (1) / Wisdom (4) / Park Chan-ho (7) / Oh Sun-woo (6) / Han Jun-su (9) / Kim Tae-gun (8) |
| By player | Worst | 5.177 | Oh Sun-woo (6) / Kim Tae-gun (8) / Kim Sun-bin (2) / Park Chan-ho (7) / Han Jun-su (9) / Wisdom (4) / Choi Hyoung-woo (1) / Kim Ho-ryeong (5) / Na Sung-bum (3) |

- With player-specific baserunning, best − worst is 0.172 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.005 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 5.215 runs, SD 0.0226 runs, skewness +0.194, excess kurtosis −0.257.

[Distribution of expected runs per 9 innings over KIA lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 5.2942 | 0.0000 | 100.0 | Kim Sun-bin / Na Sung-bum / Choi Hyoung-woo / Wisdom / Kim Ho-ryeong / Oh Sun-woo / Han Jun-su / Kim Tae-gun / Park Chan-ho |
| By PA | 5.2533 | 0.0408 | 94.7 | Park Chan-ho / Choi Hyoung-woo / Wisdom / Oh Sun-woo / Kim Ho-ryeong / Na Sung-bum / Kim Sun-bin / Han Jun-su / Kim Tae-gun |
| By games | 5.2387 | 0.0555 | 84.6 | Park Chan-ho / Choi Hyoung-woo / Oh Sun-woo / Wisdom / Kim Ho-ryeong / Han Jun-su / Kim Tae-gun / Kim Sun-bin / Na Sung-bum |
| By OPS | 5.2551 | 0.0391 | 95.4 | Choi Hyoung-woo / Wisdom / Na Sung-bum / Kim Sun-bin / Kim Ho-ryeong / Oh Sun-woo / Park Chan-ho / Kim Tae-gun / Han Jun-su |
| By OBP | 5.2526 | 0.0416 | 94.3 | Choi Hyoung-woo / Kim Sun-bin / Na Sung-bum / Park Chan-ho / Kim Ho-ryeong / Kim Tae-gun / Oh Sun-woo / Wisdom / Han Jun-su |
| By SLG | 5.2378 | 0.0564 | 83.6 | Wisdom / Choi Hyoung-woo / Na Sung-bum / Kim Ho-ryeong / Oh Sun-woo / Kim Sun-bin / Kim Tae-gun / Han Jun-su / Park Chan-ho |
| Overall mean | 5.2150 | 0.0791 |  |  |
| Worst | 5.1456 | 0.1486 | 0.0 | Oh Sun-woo / Kim Tae-gun / Kim Ho-ryeong / Park Chan-ho / Han Jun-su / Wisdom / Choi Hyoung-woo / Kim Sun-bin / Na Sung-bum |

## Slots by player

- Most frequent placements in the top 1% of lineups: Kim Sun-bin #1 34%, Han Jun-su #8 32%, Choi Hyoung-woo #2 30%
- Most frequent placements in lineups within 0.010 runs of best: Park Chan-ho #9 72%, Wisdom #5 45%, Kim Sun-bin #1 44%
- Most frequent placements in the bottom 1% of lineups: Choi Hyoung-woo #9 46%, Han Jun-su #1 38%, Wisdom #7 32%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Park Chan-ho | 0.106 | 0.720 | 0.283 | 0.391 | 0.695 |
| Choi Hyoung-woo | 0.020 | 0.706 | 0.244 | 0.283 | 0.583 |
| Wisdom | 0.043 | 0.677 | 0.379 | 0.420 | 0.621 |
| Oh Sun-woo | 0.018 | 0.565 | 0.238 | 0.441 | 0.528 |
| Kim Ho-ryeong | 0.097 | 0.676 | 0.307 | 0.405 | 0.598 |
| Na Sung-bum | 0.021 | 0.625 | 0.313 | 0.396 | 0.552 |
| Kim Sun-bin | 0.035 | 0.601 | 0.259 | 0.413 | 0.646 |
| Han Jun-su | 0.030 | 0.472 | 0.218 | 0.360 | 0.548 |
| Kim Tae-gun | 0.024 | 0.601 | 0.198 | 0.360 | 0.598 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.149 | [+0.070, +0.248] | 0.0% |
| Best − PA order | +0.041 | [−0.021, +0.102] | 10.2% |
| Best − OPS order | +0.039 | [−0.001, +0.087] | 2.9% |
| OPS order − PA order | +0.002 | [−0.036, +0.040] | 51.3% |
| Best − games order | +0.055 | [−0.022, +0.126] | 7.0% |
| Games order − PA order | −0.015 | [−0.040, +0.008] | 11.0% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual KIA lineup is ×1.12 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.607 | 0.567 | 0.040 | 0.0109 | Choi Hyoung-woo (1) / Wisdom (2) / Oh Sun-woo (5) / Na Sung-bum (3) / Kim Ho-ryeong (6) / Kim Tae-gun (7) / Kim Sun-bin (4) / Park Chan-ho (9) / Han Jun-su (8) | Kim Tae-gun (7) / Park Chan-ho (9) / Kim Ho-ryeong (6) / Han Jun-su (8) / Na Sung-bum (3) / Kim Sun-bin (4) / Oh Sun-woo (5) / Wisdom (2) / Choi Hyoung-woo (1) |
| ×0.5 | 1.596 | 1.524 | 0.072 | 0.0038 | Na Sung-bum (3) / Choi Hyoung-woo (1) / Wisdom (2) / Kim Sun-bin (4) / Kim Ho-ryeong (5) / Kim Tae-gun (7) / Han Jun-su (9) / Oh Sun-woo (6) / Park Chan-ho (8) | Kim Tae-gun (7) / Oh Sun-woo (6) / Kim Sun-bin (4) / Park Chan-ho (8) / Han Jun-su (9) / Kim Ho-ryeong (5) / Na Sung-bum (3) / Wisdom (2) / Choi Hyoung-woo (1) |
| ×1 | 4.479 | 4.349 | 0.130 | 0.0000 | Na Sung-bum (3) / Kim Sun-bin (2) / Choi Hyoung-woo (1) / Wisdom (4) / Kim Ho-ryeong (5) / Oh Sun-woo (6) / Han Jun-su (9) / Kim Tae-gun (8) / Park Chan-ho (7) | Kim Tae-gun (8) / Oh Sun-woo (6) / Kim Sun-bin (2) / Park Chan-ho (7) / Han Jun-su (9) / Kim Ho-ryeong (5) / Wisdom (4) / Choi Hyoung-woo (1) / Na Sung-bum (3) |
| ×2 | 12.422 | 12.146 | 0.276 | 0.0162 | Kim Sun-bin (2) / Na Sung-bum (3) / Choi Hyoung-woo (1) / Kim Ho-ryeong (4) / Wisdom (5) / Kim Tae-gun (8) / Oh Sun-woo (7) / Han Jun-su (9) / Park Chan-ho (6) | Han Jun-su (9) / Oh Sun-woo (7) / Kim Ho-ryeong (4) / Park Chan-ho (6) / Kim Tae-gun (8) / Wisdom (5) / Choi Hyoung-woo (1) / Kim Sun-bin (2) / Na Sung-bum (3) |
| ×4 | 31.313 | 30.845 | 0.468 | 0.0540 | Park Chan-ho (6) / Kim Sun-bin (2) / Na Sung-bum (3) / Choi Hyoung-woo (1) / Kim Ho-ryeong (4) / Wisdom (5) / Kim Tae-gun (8) / Oh Sun-woo (7) / Han Jun-su (9) | Han Jun-su (9) / Oh Sun-woo (7) / Park Chan-ho (6) / Kim Tae-gun (8) / Kim Ho-ryeong (4) / Wisdom (5) / Choi Hyoung-woo (1) / Na Sung-bum (3) / Kim Sun-bin (2) |
