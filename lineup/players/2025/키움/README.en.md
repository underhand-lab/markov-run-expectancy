# Kiwoom 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine Kiwoom hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.122 runs (17.6 over 144 games) | 7 |
| Loss of the PA order vs. best | 0.013 runs (1.9 over 144 games) | 10 |
| Percentile of the PA order | 99.7 | 1 |
| Loss of the games order vs. best | 0.034 runs (4.9 over 144 games) | 10 |
| Percentile of the games order | 91.2 | 1 |
| Lineups within 0.010 runs of best | 579 (0.160%) | 3 |
| SD of player skill | 1.215 runs | 5 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 1 | Song Sung-mun (송성문) | 7.07 | 1 |
| 2 | 2 | Lee Ju-hyoung (이주형) | 4.30 | 3 |
| 3 | 3 | Choi Joo-hwan (최주환) | 4.69 | 2 |
| 4 | 7 | Im Ji-yeol (임지열) | 4.11 | 5 |
| 5 | 9 | Cardenas (카디네스) | 4.13 | 4 |
| 6 | 4 | Eo Jun-seo (어준서) | 3.26 | 7 |
| 7 | 5 | Kim Gun-hee (김건희) | 2.87 | 9 |
| 8 | 8 | Kim Tae-jin (김태진) | 3.10 | 8 |
| 9 | 6 | Park Ju-hong (박주홍) | 3.41 | 6 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 4.085 | Lee Ju-hyoung (3) / Song Sung-mun (1) / Cardenas (4) / Choi Joo-hwan (2) / Im Ji-yeol (5) / Kim Gun-hee (9) / Kim Tae-jin (8) / Eo Jun-seo (7) / Park Ju-hong (6) |
| Default | Worst | 3.962 | Kim Gun-hee (9) / Park Ju-hong (6) / Lee Ju-hyoung (3) / Eo Jun-seo (7) / Kim Tae-jin (8) / Cardenas (4) / Im Ji-yeol (5) / Choi Joo-hwan (2) / Song Sung-mun (1) |
| By player | Best | 4.139 | Lee Ju-hyoung (3) / Song Sung-mun (1) / Cardenas (4) / Choi Joo-hwan (2) / Im Ji-yeol (5) / Kim Gun-hee (9) / Kim Tae-jin (8) / Park Ju-hong (6) / Eo Jun-seo (7) |
| By player | Worst | 4.003 | Eo Jun-seo (7) / Kim Tae-jin (8) / Cardenas (4) / Park Ju-hong (6) / Kim Gun-hee (9) / Lee Ju-hyoung (3) / Im Ji-yeol (5) / Choi Joo-hwan (2) / Song Sung-mun (1) |

- With player-specific baserunning, best − worst is 0.135 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.006 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 4.020 runs, SD 0.0224 runs, skewness +0.043, excess kurtosis −0.792.

[Distribution of expected runs per 9 innings over Kiwoom lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 4.0846 | 0.0000 | 100.0 | Lee Ju-hyoung / Song Sung-mun / Cardenas / Choi Joo-hwan / Im Ji-yeol / Kim Gun-hee / Kim Tae-jin / Eo Jun-seo / Park Ju-hong |
| By PA | 4.0716 | 0.0130 | 99.7 | Song Sung-mun / Lee Ju-hyoung / Choi Joo-hwan / Im Ji-yeol / Cardenas / Eo Jun-seo / Kim Gun-hee / Kim Tae-jin / Park Ju-hong |
| By games | 4.0509 | 0.0338 | 91.2 | Song Sung-mun / Lee Ju-hyoung / Choi Joo-hwan / Eo Jun-seo / Kim Gun-hee / Park Ju-hong / Im Ji-yeol / Kim Tae-jin / Cardenas |
| By OPS | 4.0598 | 0.0248 | 96.9 | Song Sung-mun / Choi Joo-hwan / Lee Ju-hyoung / Im Ji-yeol / Cardenas / Park Ju-hong / Eo Jun-seo / Kim Tae-jin / Kim Gun-hee |
| By OBP | 4.0666 | 0.0180 | 99.0 | Song Sung-mun / Lee Ju-hyoung / Choi Joo-hwan / Cardenas / Im Ji-yeol / Park Ju-hong / Eo Jun-seo / Kim Tae-jin / Kim Gun-hee |
| By SLG | 4.0680 | 0.0166 | 99.2 | Song Sung-mun / Choi Joo-hwan / Im Ji-yeol / Cardenas / Lee Ju-hyoung / Kim Gun-hee / Kim Tae-jin / Park Ju-hong / Eo Jun-seo |
| Overall mean | 4.0198 | 0.0649 |  |  |
| Worst | 3.9622 | 0.1224 | 0.0 | Kim Gun-hee / Park Ju-hong / Lee Ju-hyoung / Eo Jun-seo / Kim Tae-jin / Cardenas / Im Ji-yeol / Choi Joo-hwan / Song Sung-mun |

## Slots by player

- Most frequent placements in the top 1% of lineups: Choi Joo-hwan #4 37%, Lee Ju-hyoung #1 35%, Song Sung-mun #4 35%
- Most frequent placements in lineups within 0.010 runs of best: Choi Joo-hwan #5 51%, Song Sung-mun #4 46%, Lee Ju-hyoung #1 45%
- Most frequent placements in the bottom 1% of lineups: Song Sung-mun #9 89%, Kim Gun-hee #1 42%, Choi Joo-hwan #8 40%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Song Sung-mun | 0.114 | 0.747 | 0.321 | 0.497 | 0.591 |
| Lee Ju-hyoung | 0.062 | 0.666 | 0.410 | 0.546 | 0.631 |
| Choi Joo-hwan | 0.018 | 0.612 | 0.178 | 0.343 | 0.598 |
| Im Ji-yeol | 0.096 | 0.695 | 0.205 | 0.330 | 0.572 |
| Cardenas | 0.028 | 0.594 | 0.313 | 0.496 | 0.615 |
| Eo Jun-seo | 0.026 | 0.712 | 0.250 | 0.441 | 0.660 |
| Kim Gun-hee | 0.039 | 0.616 | 0.315 | 0.451 | 0.608 |
| Kim Tae-jin | 0.034 | 0.665 | 0.298 | 0.360 | 0.548 |
| Park Ju-hong | 0.109 | 0.593 | 0.282 | 0.304 | 0.590 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.122 | [+0.064, +0.187] | 0.0% |
| Best − PA order | +0.013 | [−0.010, +0.039] | 14.6% |
| Best − OPS order | +0.025 | [−0.010, +0.059] | 7.1% |
| OPS order − PA order | −0.012 | [−0.036, +0.012] | 15.0% |
| Best − games order | +0.034 | [−0.007, +0.077] | 5.9% |
| Games order − PA order | −0.021 | [−0.054, +0.009] | 9.5% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual Kiwoom lineup is ×0.94 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.578 | 0.542 | 0.036 | 0.0034 | Song Sung-mun (1) / Choi Joo-hwan (2) / Cardenas (5) / Lee Ju-hyoung (4) / Im Ji-yeol (3) / Kim Tae-jin (6) / Kim Gun-hee (9) / Park Ju-hong (8) / Eo Jun-seo (7) | Eo Jun-seo (7) / Kim Gun-hee (9) / Park Ju-hong (8) / Kim Tae-jin (6) / Choi Joo-hwan (2) / Lee Ju-hyoung (4) / Im Ji-yeol (3) / Cardenas (5) / Song Sung-mun (1) |
| ×0.5 | 1.562 | 1.491 | 0.072 | 0.0016 | Lee Ju-hyoung (3) / Im Ji-yeol (4) / Cardenas (5) / Song Sung-mun (1) / Choi Joo-hwan (2) / Kim Tae-jin (8) / Eo Jun-seo (7) / Kim Gun-hee (9) / Park Ju-hong (6) | Kim Gun-hee (9) / Lee Ju-hyoung (3) / Park Ju-hong (6) / Eo Jun-seo (7) / Kim Tae-jin (8) / Cardenas (5) / Im Ji-yeol (4) / Choi Joo-hwan (2) / Song Sung-mun (1) |
| ×1 | 4.458 | 4.328 | 0.130 | 0.0000 | Lee Ju-hyoung (3) / Song Sung-mun (1) / Cardenas (4) / Choi Joo-hwan (2) / Im Ji-yeol (5) / Kim Gun-hee (9) / Kim Tae-jin (8) / Eo Jun-seo (7) / Park Ju-hong (6) | Kim Gun-hee (9) / Park Ju-hong (6) / Lee Ju-hyoung (3) / Eo Jun-seo (7) / Kim Tae-jin (8) / Cardenas (4) / Im Ji-yeol (5) / Choi Joo-hwan (2) / Song Sung-mun (1) |
| ×2 | 12.445 | 12.202 | 0.243 | 0.0068 | Lee Ju-hyoung (3) / Song Sung-mun (1) / Cardenas (4) / Im Ji-yeol (5) / Choi Joo-hwan (2) / Kim Gun-hee (9) / Kim Tae-jin (8) / Eo Jun-seo (7) / Park Ju-hong (6) | Eo Jun-seo (7) / Kim Gun-hee (9) / Cardenas (4) / Park Ju-hong (6) / Kim Tae-jin (8) / Im Ji-yeol (5) / Choi Joo-hwan (2) / Song Sung-mun (1) / Lee Ju-hyoung (3) |
| ×4 | 31.394 | 31.015 | 0.380 | 0.0248 | Lee Ju-hyoung (2) / Song Sung-mun (1) / Cardenas (4) / Im Ji-yeol (5) / Park Ju-hong (6) / Choi Joo-hwan (3) / Kim Gun-hee (9) / Kim Tae-jin (8) / Eo Jun-seo (7) | Eo Jun-seo (7) / Kim Tae-jin (8) / Park Ju-hong (6) / Kim Gun-hee (9) / Im Ji-yeol (5) / Cardenas (4) / Choi Joo-hwan (3) / Song Sung-mun (1) / Lee Ju-hyoung (2) |
