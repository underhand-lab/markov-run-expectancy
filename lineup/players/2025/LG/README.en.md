# LG 2025: lineup experiment

- Expected runs per 9 innings when only the batting order of the nine LG hitters with the most plate appearances in KBO 2025 is changed (model values).
  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).
- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).

## Summary

| Item | Value | Rank among 10 teams (largest first) |
| --- | --- | --- |
| Best − worst (per 9 innings) | 0.118 runs (17.0 over 144 games) | 10 |
| Loss of the PA order vs. best | 0.053 runs (7.6 over 144 games) | 4 |
| Percentile of the PA order | 58.4 | 10 |
| Loss of the games order vs. best | 0.070 runs (10.0 over 144 games) | 5 |
| Percentile of the games order | 31.0 | 9 |
| Lineups within 0.010 runs of best | 597 (0.165%) | 2 |
| SD of player skill | 0.988 runs | 9 |

## Players

| PA rank | Games rank | Player | Productivity | Productivity rank |
| --- | --- | --- | --- | --- |
| 1 | 2 | Moon Bo-gyeong (문보경) | 5.90 | 2 |
| 2 | 3 | Kim Hyun-soo (김현수) | 5.79 | 3 |
| 3 | 1 | Park Hae-min (박해민) | 4.81 | 7 |
| 4 | 6 | Moon Sung-ju (문성주) | 4.88 | 6 |
| 5 | 5 | Shin Min-jae (신민재) | 5.50 | 4 |
| 6 | 4 | Park Dong-won (박동원) | 5.29 | 5 |
| 7 | 9 | Austin (오스틴) | 7.87 | 1 |
| 8 | 8 | Oh Ji-hwan (오지환) | 4.45 | 9 |
| 9 | 7 | Koo Bon-hyeok (구본혁) | 4.53 | 8 |

- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).

## Best and worst lineups

- The number in parentheses after a name is the productivity rank from the table above.

| Baserunning | Type | Expected runs per 9 | Order (1st → 9th) |
| --- | --- | --- | --- |
| Default | Best | 5.471 | Park Hae-min (7) / Shin Min-jae (4) / Kim Hyun-soo (3) / Austin (1) / Moon Bo-gyeong (2) / Park Dong-won (5) / Oh Ji-hwan (9) / Koo Bon-hyeok (8) / Moon Sung-ju (6) |
| Default | Worst | 5.352 | Oh Ji-hwan (9) / Moon Sung-ju (6) / Shin Min-jae (4) / Park Hae-min (7) / Koo Bon-hyeok (8) / Park Dong-won (5) / Kim Hyun-soo (3) / Moon Bo-gyeong (2) / Austin (1) |
| By player | Best | 5.505 | Park Hae-min (7) / Shin Min-jae (4) / Austin (1) / Kim Hyun-soo (3) / Moon Bo-gyeong (2) / Park Dong-won (5) / Oh Ji-hwan (9) / Koo Bon-hyeok (8) / Moon Sung-ju (6) |
| By player | Worst | 5.356 | Moon Sung-ju (6) / Koo Bon-hyeok (8) / Shin Min-jae (4) / Park Hae-min (7) / Oh Ji-hwan (9) / Park Dong-won (5) / Austin (1) / Moon Bo-gyeong (2) / Kim Hyun-soo (3) |

- With player-specific baserunning, best − worst is 0.150 runs.
- Using the best lineup found with league baserunning under player-specific baserunning costs 0.016 runs.

## Run distribution

- Values of all 362,880 lineups (default baserunning).
  - Mean 5.412 runs, SD 0.0200 runs, skewness −0.076, excess kurtosis −0.712.

[Distribution of expected runs per 9 innings over LG lineups (gray: actual, blue line: normal with the same mean and SD)](charts/lineup-density.en.vl.json)

| Lineup | Expected runs per 9 | Loss vs. best | Percentile | 1st → 9th |
| --- | --- | --- | --- | --- |
| Best | 5.4705 | 0.0000 | 100.0 | Park Hae-min / Shin Min-jae / Kim Hyun-soo / Austin / Moon Bo-gyeong / Park Dong-won / Oh Ji-hwan / Koo Bon-hyeok / Moon Sung-ju |
| By PA | 5.4178 | 0.0527 | 58.4 | Moon Bo-gyeong / Kim Hyun-soo / Park Hae-min / Moon Sung-ju / Shin Min-jae / Park Dong-won / Austin / Oh Ji-hwan / Koo Bon-hyeok |
| By games | 5.4007 | 0.0698 | 31.0 | Park Hae-min / Moon Bo-gyeong / Kim Hyun-soo / Park Dong-won / Shin Min-jae / Moon Sung-ju / Koo Bon-hyeok / Oh Ji-hwan / Austin |
| By OPS | 5.4458 | 0.0247 | 96.5 | Austin / Moon Bo-gyeong / Kim Hyun-soo / Park Dong-won / Shin Min-jae / Moon Sung-ju / Oh Ji-hwan / Park Hae-min / Koo Bon-hyeok |
| By OBP | 5.4388 | 0.0317 | 91.0 | Shin Min-jae / Austin / Kim Hyun-soo / Park Hae-min / Moon Sung-ju / Moon Bo-gyeong / Koo Bon-hyeok / Park Dong-won / Oh Ji-hwan |
| By SLG | 5.4459 | 0.0246 | 96.6 | Austin / Moon Bo-gyeong / Park Dong-won / Oh Ji-hwan / Kim Hyun-soo / Shin Min-jae / Moon Sung-ju / Koo Bon-hyeok / Park Hae-min |
| Overall mean | 5.4121 | 0.0584 |  |  |
| Worst | 5.3524 | 0.1181 | 0.0 | Oh Ji-hwan / Moon Sung-ju / Shin Min-jae / Park Hae-min / Koo Bon-hyeok / Park Dong-won / Kim Hyun-soo / Moon Bo-gyeong / Austin |

## Slots by player

- Most frequent placements in the top 1% of lineups: Shin Min-jae #1 46%, Austin #4 45%, Koo Bon-hyeok #9 37%
- Most frequent placements in lineups within 0.010 runs of best: Shin Min-jae #1 56%, Austin #4 52%, Koo Bon-hyeok #9 45%
- Most frequent placements in the bottom 1% of lineups: Austin #9 59%, Oh Ji-hwan #1 45%, Park Hae-min #4 33%

[Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)](charts/lineup-slot-heatmap.en.vl.json)

[Fixed-slot loss (outline: slot in the PA order)](charts/lineup-fixed-slot-loss.en.vl.json)

- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.

## Baserunning values by player

| Player | Steal of 2nd succeeds | Scores from 2nd on a single | 1st to 3rd on a single | Scores from 1st on a double | Scores from 3rd on a fly ball |
| --- | --- | --- | --- | --- | --- |
| Moon Bo-gyeong | 0.018 | 0.683 | 0.182 | 0.371 | 0.646 |
| Kim Hyun-soo | 0.033 | 0.577 | 0.230 | 0.420 | 0.577 |
| Park Hae-min | 0.202 | 0.592 | 0.307 | 0.420 | 0.638 |
| Moon Sung-ju | 0.028 | 0.578 | 0.262 | 0.354 | 0.561 |
| Shin Min-jae | 0.074 | 0.666 | 0.261 | 0.513 | 0.699 |
| Park Dong-won | 0.033 | 0.656 | 0.174 | 0.381 | 0.583 |
| Austin | 0.026 | 0.648 | 0.388 | 0.426 | 0.557 |
| Oh Ji-hwan | 0.067 | 0.701 | 0.326 | 0.411 | 0.626 |
| Koo Bon-hyeok | 0.062 | 0.625 | 0.235 | 0.404 | 0.590 |

- Rates per opportunity, shrunk toward the league value.

## Sampling error

- Differences from recomputing the same lineups after resampling the players' plate appearance results (runs per 9 innings).

| Difference | Original record | 95% interval | Share with flipped sign |
| --- | --- | --- | --- |
| Best − worst | +0.118 | [+0.055, +0.190] | 0.0% |
| Best − PA order | +0.053 | [+0.009, +0.105] | 1.1% |
| Best − OPS order | +0.025 | [−0.022, +0.076] | 14.1% |
| OPS order − PA order | +0.028 | [−0.018, +0.073] | 9.5% |
| Best − games order | +0.070 | [+0.012, +0.132] | 0.5% |
| Games order − PA order | −0.017 | [−0.052, +0.018] | 17.4% |

- Best − worst was resampled 500 times, the others 1,000 times.

## Productivity multipliers

- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.
  - The actual LG lineup is ×1.14 on this scale.

| Multiplier | Best | Worst | Difference | Loss of the ×1 best lineup | Best lineup (parentheses: productivity rank at that multiplier) | Worst lineup |
| --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.578 | 0.542 | 0.036 | 0.0103 | Austin (1) / Moon Bo-gyeong (2) / Park Dong-won (3) / Kim Hyun-soo (4) / Park Hae-min (8) / Oh Ji-hwan (5) / Koo Bon-hyeok (9) / Shin Min-jae (6) / Moon Sung-ju (7) | Moon Sung-ju (7) / Koo Bon-hyeok (9) / Shin Min-jae (6) / Park Hae-min (8) / Oh Ji-hwan (5) / Kim Hyun-soo (4) / Moon Bo-gyeong (2) / Park Dong-won (3) / Austin (1) |
| ×0.5 | 1.559 | 1.496 | 0.063 | 0.0017 | Shin Min-jae (5) / Austin (1) / Moon Bo-gyeong (2) / Kim Hyun-soo (4) / Park Dong-won (3) / Oh Ji-hwan (6) / Koo Bon-hyeok (9) / Moon Sung-ju (7) / Park Hae-min (8) | Moon Sung-ju (7) / Koo Bon-hyeok (9) / Shin Min-jae (5) / Park Hae-min (8) / Oh Ji-hwan (6) / Kim Hyun-soo (4) / Park Dong-won (3) / Moon Bo-gyeong (2) / Austin (1) |
| ×1 | 4.491 | 4.387 | 0.104 | 0.0000 | Shin Min-jae (4) / Kim Hyun-soo (3) / Moon Bo-gyeong (2) / Austin (1) / Moon Sung-ju (6) / Park Dong-won (5) / Oh Ji-hwan (8) / Koo Bon-hyeok (9) / Park Hae-min (7) | Oh Ji-hwan (8) / Moon Sung-ju (6) / Shin Min-jae (4) / Park Hae-min (7) / Koo Bon-hyeok (9) / Park Dong-won (5) / Kim Hyun-soo (3) / Moon Bo-gyeong (2) / Austin (1) |
| ×2 | 12.672 | 12.483 | 0.190 | 0.0104 | Shin Min-jae (4) / Park Hae-min (5) / Kim Hyun-soo (2) / Austin (1) / Moon Sung-ju (7) / Moon Bo-gyeong (3) / Park Dong-won (6) / Oh Ji-hwan (9) / Koo Bon-hyeok (8) | Oh Ji-hwan (9) / Kim Hyun-soo (2) / Moon Sung-ju (7) / Park Hae-min (5) / Koo Bon-hyeok (8) / Park Dong-won (6) / Moon Bo-gyeong (3) / Austin (1) / Shin Min-jae (4) |
| ×4 | 32.211 | 31.913 | 0.298 | 0.0305 | Shin Min-jae (2) / Kim Hyun-soo (3) / Park Hae-min (5) / Austin (1) / Moon Sung-ju (6) / Moon Bo-gyeong (4) / Park Dong-won (7) / Oh Ji-hwan (9) / Koo Bon-hyeok (8) | Oh Ji-hwan (9) / Park Hae-min (5) / Moon Sung-ju (6) / Koo Bon-hyeok (8) / Park Dong-won (7) / Moon Bo-gyeong (4) / Austin (1) / Kim Hyun-soo (3) / Shin Min-jae (2) |
