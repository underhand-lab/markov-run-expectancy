# Model and validation

- Every value in the experiments was computed with this model.
- What was compared with actual records is run expectancy by base-out state (RE24); batting order differences were not compared with actual game records.

## Model

- A baseball inning is treated as an absorbing Markov chain.
  - 24 transient states: 0\~2 outs and 8 runner configurations
  - 1 absorbing state: three outs
- State transitions are built from the batter's plate appearance probabilities and baserunning probabilities, and the expected runs from a state to the end of the inning are solved as $(I - Q)^{-1} R$.
- The engine is sit-val-core v0.1.1 from [sit-val](https://github.com/underhand-lab/sit-val).
- Not handled by the engine: sacrifice bunts, fielding errors and extra advances, the infield fly, reaching on an uncaught third strike, some advance attempts with runners on second and third
  - The bunt experiment adds the outcome distribution of actual bunted balls separately.

## Comparison with actual records

- Actual RE24 computed from MLB 2024 and 2025 regular-season play-by-play was compared with the model fed with the league batting totals of the same season.
  - Baserunning uses the sit-val defaults.
- The model's runs per plate appearance were below the actual value by 5.6% in 2025 and 6.3% in 2024.
  - 2025: model 0.1119, actual 0.1185
- The difference "runner on first with no outs − runner on second with one out", which corresponds to the gain or loss of a bunt, was nearly the same as the actual one.
  - 2025: model 0.215, actual 0.220
  - 2024: model 0.210, actual 0.212
- For KBO 2025 there are no actual records by state, so only runs per plate appearance were compared; the model was about 9% low (2026-12-23, engine before the fix).
- Differences by state in 2025 (model − actual)

| Outs | Empty | 1B | 2B | 1B·2B | 3B | 1B·3B | 2B·3B | Loaded |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | −0.028 | −0.047 | −0.094 | −0.190 | +0.089 | −0.119 | +0.003 | −0.155 |
| 1 | −0.014 | −0.030 | −0.042 | −0.081 | +0.117 | −0.032 | −0.010 | −0.009 |
| 2 | −0.007 | −0.019 | −0.054 | −0.070 | +0.008 | −0.007 | −0.040 | −0.048 |

- States with a runner on second were mostly underestimated, and the state with a runner only on third was overestimated.
  - One cause is that the default baserunning values differ from actual rates.
  - The probability of scoring from second on a single is 0.40 by default and 0.61 in actual MLB.
- Values by state: [RE24 comparison table](../appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv)

## How far the results can be read

- The difference between the two states used by the bunt experiment was checked against actual records.
  - How much the results move with the inputs is in [Uncertainty and sensitivity](../bunt/uncertainty/README.md).
- The checks in the lineup experiments test whether the computation is correct ([verification](../lineup/players/방법.md#verification)).
  - Whether actual scoring changes by that much when the batting order changes was not checked.

## Hypothesis

- The first hypothesis, that the value of a bunt depends more on the following hitters than on the current one, was not supported by the experiment of 2026-12-23.

## Original records

- [Model and hypothesis](../appendix/모델과-가설.md)
- [Validating the model](../appendix/모델-검증.md)
