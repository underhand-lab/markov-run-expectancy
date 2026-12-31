# Lineup experiment: productivity multipliers

- Whether the best and worst lineups change when only the productivity of the whole team lineup is changed, keeping the differences between players (2026-12-26, model values).
  - Results with the actual records as they are are in the [Actual-record baseline](../실제-기록-기준.md); common settings and terms are in [Data, baserunning estimates and verification](../방법.md).
- The multiplier is applied to each player's ratio of on-base to out (on-base odds).
  - The composition within on-base events and within outs is unchanged.
- Multiplier results by team: [KIA](../2025/KIA/README.md), [KT](../2025/KT/README.md), [LG](../2025/LG/README.md), [NC](../2025/NC/README.md), [SSG](../2025/SSG/README.md), [Doosan](../2025/두산/README.md), [Lotte](../2025/롯데/README.md), [Samsung](../2025/삼성/README.md), [Kiwoom](../2025/키움/README.md), [Hanwha](../2025/한화/README.md)

## Individual experiments

| Experiment | Baseline (×1) | Teams |
| --- | --- | --- |
| This document | KBO 2025 league-average level | 10 teams |
| [League-environment baseline (Samsung)](삼성-리그-환경-기준.md) | KBO 2025 league-average level | Samsung |
| [Actual-record baseline (Samsung)](삼성-실제-기록-기준.md) | Actual record | Samsung |

## Summary

- On the league-environment baseline, the best lineup changed for all 10 teams at ×0.25 and ×4, for 8 at ×0.5 and for 7 at ×2.
  - At ×0.25, with very few runs, nine teams put team ranks 1 and 2 in slots 1 and 2; at ×0.5\~×2, rank 1 was spread over slots 1\~5.
- Using the ×1 best lineup as it is cost a little over 2% of the best − worst gap at ×0.5 and ×2.
- For Samsung on the actual-record baseline, the best and worst lineups were the same at ×1 and ×2, and changed at ×0.25, ×0.5 and ×4.
  - Using the ×1 best lineup as it is cost at most 0.0063 runs per game.
- Starting Samsung from the league-average level, the best lineup changed at every multiplier except ×1, and the cost grew to 0.021 runs at ×4 (4% of best − worst at that multiplier).

## Settings

- Model, baserunning (default), players and the definition of productivity are as in [Data, baserunning estimates and verification](../방법.md).
  - All 9! (362,880) lineups were computed for each team.
- Baseline (×1): for each team, the on-base odds of all nine were multiplied by the same value c so that the expected runs per 9 innings of the PA order equal those of a lineup of nine KBO 2025 league-average batters (4.444 runs).
  - Multiplier ×k multiplies the on-base odds by k on top of that.
- How many times the league baseline each team's actual lineup is (1/c):

| Team | Samsung | LG | KIA | NC | Hanwha | KT | SSG | Lotte | Doosan | Kiwoom |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Actual / league baseline | ×1.16 | ×1.14 | ×1.12 | ×1.09 | ×1.06 | ×1.05 | ×1.02 | ×1.02 | ×1.01 | ×0.94 |

## Results

| Multiplier | Best − worst (mean) | Teams with the same best lineup as ×1 | Loss of ×1 best lineup (mean / max) | Loss / gap (mean) | Teams with the same worst lineup as ×1 |
| --- | --- | --- | --- | --- | --- |
| ×0.25 | 0.040 | 0 / 10 | 0.0053 / 0.0124 | 13.6% | 0 / 10 |
| ×0.5 | 0.076 | 2 / 10 | 0.0016 / 0.0047 | 2.2% | 1 / 10 |
| ×1 | 0.139 | 10 / 10 | 0 / 0 | 0% | 10 / 10 |
| ×2 | 0.265 | 3 / 10 | 0.0055 / 0.0162 | 2.1% | 1 / 10 |
| ×4 | 0.418 | 0 / 10 | 0.0227 / 0.0540 | 5.6% | 0 / 10 |

- Values are expected runs per 9 innings.
- "Loss of the ×1 best lineup" is how far below the best at that multiplier the best lineup found at league-baseline ×1 falls when used as it is.
- "Loss / gap" is the mean of that loss divided by the best − worst gap of that team and multiplier.
- The best lineup changed for all 10 teams at ×0.25 and ×4, for 8 at ×0.5 and for 7 at ×2.
- The loss of the ×1 best lineup is small at ×0.5 and ×2, a little over 2% of the gap.
  - At ×0.25 it grows to a mean of 13.6%, with NC (29.0%), LG (28.6%) and KIA (27.0%) large.
  - At ×4, KIA is largest at 0.054 runs (11.5%).
- The best − worst gap grows on average 1.6\~1.9 times with each doubling of the multiplier.
  - At ×1 it is largest for Samsung (0.177), SSG (0.171) and KT (0.162), and smallest for LG (0.104), Hanwha (0.112) and Lotte (0.117).

| Team | ×0.25 | ×0.5 | ×1 | ×2 | ×4 |
| --- | --- | --- | --- | --- | --- |
| Samsung | 0.052 | 0.099 | 0.177 | 0.343 | 0.517 |
| SSG | 0.042 | 0.088 | 0.171 | 0.320 | 0.509 |
| KT | 0.048 | 0.089 | 0.162 | 0.294 | 0.449 |
| NC | 0.043 | 0.078 | 0.149 | 0.305 | 0.503 |
| Doosan | 0.036 | 0.072 | 0.135 | 0.256 | 0.397 |
| KIA | 0.040 | 0.072 | 0.130 | 0.276 | 0.468 |
| Kiwoom | 0.036 | 0.072 | 0.130 | 0.243 | 0.380 |
| Lotte | 0.033 | 0.064 | 0.117 | 0.209 | 0.314 |
| Hanwha | 0.031 | 0.063 | 0.112 | 0.213 | 0.346 |
| LG | 0.036 | 0.063 | 0.104 | 0.190 | 0.298 |

## Mean rank by batting slot

- The rank is the team productivity rank at that multiplier (by expected runs of a lineup of nine copies of the player).
  - Averaged over the 10 teams.

| Best lineup | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 1.3 | 1.8 | 4.3 | 3.3 | 6.0 | 7.1 | 6.5 | 7.0 | 7.7 |
| ×0.5 | 3.4 | 2.0 | 2.8 | 3.0 | 4.5 | 6.1 | 7.2 | 7.9 | 8.1 |
| ×1 | 2.8 | 2.2 | 2.5 | 3.3 | 4.7 | 6.0 | 7.6 | 8.0 | 7.9 |
| ×2 | 2.9 | 2.4 | 3.0 | 3.0 | 4.3 | 6.3 | 6.9 | 8.3 | 7.9 |
| ×4 | 2.4 | 1.8 | 3.8 | 2.9 | 5.4 | 5.3 | 7.9 | 8.0 | 7.5 |

| Worst lineup | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ×0.25 | 8.0 | 7.8 | 6.6 | 6.9 | 4.6 | 3.3 | 3.3 | 2.4 | 2.1 |
| ×0.5 | 8.1 | 6.4 | 5.2 | 8.1 | 6.3 | 4.2 | 3.5 | 1.7 | 1.5 |
| ×1 | 8.2 | 6.0 | 4.3 | 7.7 | 7.1 | 4.7 | 3.1 | 2.1 | 1.8 |
| ×2 | 8.3 | 6.8 | 5.2 | 6.8 | 6.5 | 4.9 | 2.2 | 2.0 | 2.3 |
| ×4 | 8.1 | 7.3 | 5.9 | 7.0 | 5.8 | 4.4 | 2.8 | 2.3 | 1.4 |

[Team productivity rank by batting slot at each multiplier (10-team mean)](../2025/charts/lineup-scale-league-slot-rank.en.vl.json)

- Whatever the multiplier, slots 1\~4 of best lineups mostly hold team ranks 1\~4 (of 40 slots: 35 at ×0.25, 34 at ×0.5, 37 at ×1, 34 at ×2, 33 at ×4).
- What changes with the multiplier is the order within them.
  - ×0.25: the mean ranks of slots 1 and 2 are 1.3 and 1.8, and nine of 10 teams put ranks 1 and 2 there (the other, NC, ranks 1 and 3).
    - When runs are rare, the best arrangement gives the best hitters even one more plate appearance.
  - ×0.5\~×2: only 0\~1 teams have ranks 1 and 2 together in slots 1 and 2.
    - Slot 2 has the highest mean rank (2.0\~2.4), and rank 1 is spread over slots 1\~5.
  - ×4: slots 1 and 2 rise again to 2.4 and 1.8, and 8 teams have rank 1 in slot 1 or 2.
- Worst lineups, whatever the multiplier, put a low rank (a little over 8 on average) first and ranks 1\~3 8th and 9th.

### Slot of the top hitter

| Best lineup (teams) | 1st | 2nd | 3rd | 4th | 5th |
| --- | --- | --- | --- | --- | --- |
| ×0.25 | 7 | 3 | 0 | 0 | 0 |
| ×0.5 | 1 | 4 | 2 | 3 | 0 |
| ×1 | 1 | 3 | 3 | 2 | 1 |
| ×2 | 1 | 4 | 1 | 3 | 1 |
| ×4 | 3 | 5 | 0 | 2 | 0 |

| Worst lineup (teams) | 6th | 7th | 8th | 9th |
| --- | --- | --- | --- | --- |
| ×0.25 | 1 | 0 | 4 | 5 |
| ×0.5 | 0 | 0 | 4 | 6 |
| ×1 | 1 | 2 | 2 | 5 |
| ×2 | 1 | 2 | 4 | 3 |
| ×4 | 0 | 2 | 2 | 6 |

- The top hitter's slot in best lineups follows a U shape.
  - With very few (×0.25) or very many (×4) runs it is 1st or 2nd; near the league average (×0.5\~×2) it is spread over 2\~4.
- Samsung (3rd at ×1, 4th at ×2) tends to keep rank 1 in the middle of the order even near the league average, but 4\~5 teams also have rank 1 3rd or 4th at those multipliers, so it is not alone.
  - Where Samsung differs from the ×1 average is slot 2.
    - The 10-team average has the highest rank in slot 2 (2.2), while Samsung's #2 at ×1 is rank 3, Koo Ja-wook.

## Comparison with the best and worst lineups on actual records

- The best and worst lineups of the [Actual-record baseline](../실제-기록-기준.md) (actual records, default baserunning) were matched against those of each league-baseline multiplier.

| Team | Actual / league baseline | Multipliers with the same best lineup | Multipliers with the same worst lineup |
| --- | --- | --- | --- |
| Samsung | ×1.16 | ×2 | ×1, ×2 |
| LG | ×1.14 | None | ×1 |
| KIA | ×1.12 | None | None |
| NC | ×1.09 | ×1 | ×1 |
| Hanwha | ×1.06 | ×1 | ×1 |
| KT | ×1.05 | ×0.5, ×1 | ×0.5, ×1 |
| SSG | ×1.02 | ×0.5, ×1, ×2 | ×1 |
| Lotte | ×1.02 | ×1, ×2 | ×1 |
| Doosan | ×1.01 | ×1, ×2 | ×1 |
| Kiwoom | ×0.94 | ×1 | ×1 |

- For the seven teams whose actual lineup is ×0.94\~×1.09 of the league baseline, the actual best and worst lineups are the same as at league-baseline ×1.
  - For Samsung (×1.16), furthest from the baseline, the best matches ×2; LG's (×1.14) best lineup and KIA's (×1.12) best and worst lineups match none of the five multipliers.
