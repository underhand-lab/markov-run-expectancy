# Hanwha 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine Hanwha hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.120 runs (17.3 over 144 games) | 9 |
| Loss of the PA order vs. best | 0.049 runs (7.1 over 144 games) | 6 |
| Percentile of the PA order | 82.7 | 8 |
| Loss of the games order vs. best | 0.058 runs (8.4 over 144 games) | 6 |
| Percentile of the games order | 67.9 | 5 |
| Lineups within 0.010 runs of best | 838 (0.231%) | 1 |
| SD of player skill | 0.831 runs | 10 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Roh Si-hwan (노시환) | 6.03 | 1 |
| 2 | 2 | Moon Hyun-bin (문현빈) | 5.62 | 3 |
| 3 | 3 | Chae Eun-seong (채은성) | 5.46 | 4 |
| 4 | 8 | Son Ah-seop (손아섭) | 4.46 | 6 |
| 5 | 7 | Lee Jin-young (이진영) | 4.88 | 5 |
| 6 | 4 | Choi Jae-hoon (최재훈) | 5.89 | 2 |
| 7 | 5 | Kim Tae-yean (김태연) | 3.73 | 9 |
| 8 | 9 | Ha Ju-suk (하주석) | 4.25 | 7 |
| 9 | 6 | Hwang Yeong-mook (황영묵) | 3.90 | 8 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 4.929 | Choi Jae-hoon (2) / Moon Hyun-bin (3) / Roh Si-hwan (1) / Chae Eun-seong (4) / Lee Jin-young (5) / Son Ah-seop (6) / Ha Ju-suk (7) / Hwang Yeong-mook (8) / Kim Tae-yean (9) |
| Default | Worst | 4.809 | Kim Tae-yean (9) / Ha Ju-suk (7) / Son Ah-seop (6) / Lee Jin-young (5) / Hwang Yeong-mook (8) / Chae Eun-seong (4) / Roh Si-hwan (1) / Moon Hyun-bin (3) / Choi Jae-hoon (2) |
| By player | Best | 4.920 | Choi Jae-hoon (2) / Moon Hyun-bin (3) / Roh Si-hwan (1) / Chae Eun-seong (4) / Ha Ju-suk (7) / Lee Jin-young (5) / Hwang Yeong-mook (8) / Kim Tae-yean (9) / Son Ah-seop (6) |
| By player | Worst | 4.795 | Kim Tae-yean (9) / Ha Ju-suk (7) / Son Ah-seop (6) / Hwang Yeong-mook (8) / Lee Jin-young (5) / Moon Hyun-bin (3) / Roh Si-hwan (1) / Chae Eun-seong (4) / Choi Jae-hoon (2) |

- With player-specific baserunning, best − worst is 0.125 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.001 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 4.864 runs, SD 0.0176 runs, skewness +0.365, excess kurtosis +0.115.

[Distribution of expected runs per 9 innings over Hanwha lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 4.9290 | 0.0000 | 100.0 | Choi Jae-hoon / Moon Hyun-bin / Roh Si-hwan / Chae Eun-seong / Lee Jin-young / Son Ah-seop / Ha Ju-suk / Hwang Yeong-mook / Kim Tae-yean |
| By PA | 4.8797 | 0.0493 | 82.7 | Roh Si-hwan / Moon Hyun-bin / Chae Eun-seong / Son Ah-seop / Lee Jin-young / Choi Jae-hoon / Kim Tae-yean / Ha Ju-suk / Hwang Yeong-mook |
| By games | 4.8706 | 0.0583 | 67.9 | Roh Si-hwan / Moon Hyun-bin / Chae Eun-seong / Choi Jae-hoon / Kim Tae-yean / Hwang Yeong-mook / Lee Jin-young / Son Ah-seop / Ha Ju-suk |
| By OPS | 4.8903 | 0.0387 | 92.6 | Roh Si-hwan / Moon Hyun-bin / Chae Eun-seong / Choi Jae-hoon / Lee Jin-young / Ha Ju-suk / Son Ah-seop / Hwang Yeong-mook / Kim Tae-yean |
| By OBP | 4.9196 | 0.0093 | 99.8 | Choi Jae-hoon / Moon Hyun-bin / Roh Si-hwan / Son Ah-seop / Lee Jin-young / Chae Eun-seong / Ha Ju-suk / Kim Tae-yean / Hwang Yeong-mook |
| By SLG | 4.8740 | 0.0550 | 74.1 | Roh Si-hwan / Chae Eun-seong / Moon Hyun-bin / Lee Jin-young / Ha Ju-suk / Son Ah-seop / Hwang Yeong-mook / Choi Jae-hoon / Kim Tae-yean |
| Overall mean | 4.8635 | 0.0655 |  |  |
| Worst | 4.8091 | 0.1198 | 0.0 | Kim Tae-yean / Ha Ju-suk / Son Ah-seop / Lee Jin-young / Hwang Yeong-mook / Chae Eun-seong / Roh Si-hwan / Moon Hyun-bin / Choi Jae-hoon |

## Slots by player

- Most frequent placements in the top 1% of lineups: Choi Jae-hoon #1 81%, Kim Tae-yean #9 34%, Roh Si-hwan #3 33%
- Most frequent placements in lineups within 0.010 runs of best: Choi Jae-hoon #1 93%, Roh Si-hwan #2 40%, Kim Tae-yean #9 39%
- Most frequent placements in the bottom 1% of lineups: Choi Jae-hoon #9 51%, Choi Jae-hoon #3 30%, Roh Si-hwan #8 29%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Roh Si-hwan | 0.087 | 0.760 | 0.344 | 0.430 | 0.541 |
| Moon Hyun-bin | 0.084 | 0.772 | 0.287 | 0.343 | 0.552 |
| Chae Eun-seong | 0.023 | 0.475 | 0.205 | 0.352 | 0.660 |
| Son Ah-seop | 0.018 | 0.630 | 0.364 | 0.304 | 0.626 |
| Lee Jin-young | 0.026 | 0.595 | 0.271 | 0.357 | 0.660 |
| Choi Jae-hoon | 0.025 | 0.588 | 0.347 | 0.343 | 0.566 |
| Kim Tae-yean | 0.043 | 0.740 | 0.262 | 0.371 | 0.579 |
| Ha Ju-suk | 0.039 | 0.608 | 0.250 | 0.455 | 0.572 |
| Hwang Yeong-mook | 0.023 | 0.695 | 0.346 | 0.357 | 0.506 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.120 | [+0.043, +0.203] | 0.0% |
| Best − PA order | +0.049 | [+0.014, +0.092] | 0.6% |
| Best − OPS order | +0.039 | [+0.011, +0.074] | 0.3% |
| OPS order − PA order | +0.011 | [−0.016, +0.041] | 21.7% |
| Best − games order | +0.058 | [+0.017, +0.108] | 0.4% |
| Games order − PA order | −0.009 | [−0.036, +0.020] | 24.8% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual Hanwha lineup is ×1.06 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.548 | 0.517 | 0.031 | 0.0038 | Roh Si-hwan (1) / Chae Eun-seong (2) / Lee Jin-young (4) / Moon Hyun-bin (3) / Son Ah-seop (7) / Hwang Yeong-mook (8) / Ha Ju-suk (6) / Choi Jae-hoon (5) / Kim Tae-yean (9) | Hwang Yeong-mook (8) / Ha Ju-suk (6) / Choi Jae-hoon (5) / Kim Tae-yean (9) / Lee Jin-young (4) / Son Ah-seop (7) / Chae Eun-seong (2) / Roh Si-hwan (1) / Moon Hyun-bin (3) |
| ×0.5 | 1.532 | 1.470 | 0.063 | 0.0012 | Choi Jae-hoon (4) / Roh Si-hwan (1) / Chae Eun-seong (2) / Moon Hyun-bin (3) / Lee Jin-young (5) / Ha Ju-suk (7) / Son Ah-seop (6) / Hwang Yeong-mook (8) / Kim Tae-yean (9) | Ha Ju-suk (7) / Hwang Yeong-mook (8) / Choi Jae-hoon (4) / Kim Tae-yean (9) / Lee Jin-young (5) / Son Ah-seop (6) / Chae Eun-seong (2) / Roh Si-hwan (1) / Moon Hyun-bin (3) |
| ×1 | 4.490 | 4.378 | 0.112 | 0.0000 | Choi Jae-hoon (2) / Moon Hyun-bin (3) / Roh Si-hwan (1) / Chae Eun-seong (4) / Lee Jin-young (5) / Son Ah-seop (6) / Ha Ju-suk (7) / Hwang Yeong-mook (8) / Kim Tae-yean (9) | Kim Tae-yean (9) / Ha Ju-suk (7) / Son Ah-seop (6) / Lee Jin-young (5) / Hwang Yeong-mook (8) / Chae Eun-seong (4) / Roh Si-hwan (1) / Moon Hyun-bin (3) / Choi Jae-hoon (2) |
| ×2 | 12.717 | 12.504 | 0.213 | 0.0031 | Choi Jae-hoon (1) / Moon Hyun-bin (3) / Lee Jin-young (5) / Roh Si-hwan (2) / Chae Eun-seong (4) / Son Ah-seop (6) / Ha Ju-suk (7) / Hwang Yeong-mook (8) / Kim Tae-yean (9) | Kim Tae-yean (9) / Hwang Yeong-mook (8) / Ha Ju-suk (7) / Son Ah-seop (6) / Lee Jin-young (5) / Chae Eun-seong (4) / Roh Si-hwan (2) / Moon Hyun-bin (3) / Choi Jae-hoon (1) |
| ×4 | 32.240 | 31.893 | 0.346 | 0.0319 | Moon Hyun-bin (3) / Choi Jae-hoon (1) / Lee Jin-young (5) / Roh Si-hwan (2) / Son Ah-seop (6) / Chae Eun-seong (4) / Hwang Yeong-mook (8) / Ha Ju-suk (7) / Kim Tae-yean (9) | Kim Tae-yean (9) / Hwang Yeong-mook (8) / Ha Ju-suk (7) / Son Ah-seop (6) / Lee Jin-young (5) / Chae Eun-seong (4) / Roh Si-hwan (2) / Moon Hyun-bin (3) / Choi Jae-hoon (1) |
