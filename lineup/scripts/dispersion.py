"""[타순 실험: 실력 분산] KBO 2025 구단별 타자 9명의 실력 분산을 구해 최선·최악 타순 차이와 비교한다.
사용: python lineup/scripts/dispersion.py  (먼저 lineup/scripts/extremes.py, lineup/scripts/runner.py)
- 선수 실력: '그 선수 9명으로만 짠 타선'의 9이닝 기대 득점(KBO 2025 리그 공통 주루). 참고로 출루율·장타율도 쓴다.
- 분산은 9명의 모표준편차로 적는다. 구단은 실력 표준편차가 큰 순서로 정렬한다.
- 엔트로피: 9명의 실력을 합이 1인 몫으로 바꾼 분포의 섀넌 엔트로피(자연로그). 모두 같으면 ln 9다.
  유효 선수 수 = e^엔트로피(모두 같으면 9). 작을수록 실력이 몇 명에게 쏠려 있다.
- 입력: data/kbo-2025-lineup-players.csv, lineup/runner/data/kbo-2025-runner-league.json, lineup/extremes/data/kbo-2025-lineup-extremes.csv, lineup/runner/data/kbo-2025-lineup-runner.csv
- 결과: lineup/dispersion/data/kbo-2025-lineup-dispersion.csv(구단별), lineup/dispersion/data/kbo-2025-player-solo-re.csv(선수별 실력)"""
import json
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, DISPERSION, EXTREMES, RUNNER
import sitval_engine as sv

KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo']
league = json.loads((RUNNER / 'kbo-2025-runner-league.json').read_text())
for *head, last in [['1B_r2_home_safe', '1B_r2_home_out', '1B_r2_r3_safe'], ['1B_r1_r3_safe', '1B_r1_r3_out', '1B_r1_r2_safe'],
                    ['2B_r1_home_safe', '2B_r1_home_out', '2B_r1_r3_safe'], ['fo_r3_home_safe', 'fo_r3_home_out', 'fo_r3_r3_safe']]:
    league[last] = 1 - sum(league[k] for k in head)   # 저장할 때 반올림해서 합을 1로 맞춘다
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv')
players = [{'team': r.team, 'name': r['name'], 'ability': {k: r[k] / r.pa_model for k in KEYS}} for _, r in P.iterrows()]
P = P.merge(pd.DataFrame(sv.node('player-solo.mjs', {'runner': league, 'players': players})), on=['team', 'name'])
P[['team', 'name', 'player_id', 'PA', 'avg', 'obp', 'slg', 'solo']].round(4).to_csv(DISPERSION / 'kbo-2025-player-solo-re.csv', index=False)

sd = lambda x: x.std(ddof=0)


def entropy(x):
    p = x / x.sum()
    return float(-(p * np.log(p)).sum())


T = P.groupby('team').agg(solo_mean=('solo', 'mean'), solo_sd=('solo', sd), solo_max=('solo', 'max'), solo_min=('solo', 'min'),
                          obp_sd=('obp', sd), slg_sd=('slg', sd), entropy=('solo', entropy))
T['effective_n'] = np.exp(T.entropy)
T['solo_cv'] = T.solo_sd / T.solo_mean
ext = pd.read_csv(EXTREMES / 'kbo-2025-lineup-extremes.csv').set_index('team')
run = pd.read_csv(RUNNER / 'kbo-2025-lineup-runner.csv').set_index('team')
T['diff_default'] = ext.best - ext.worst
T['diff_common'] = run.common_diff
T['diff_player'] = run.player_diff
T = T.sort_values('solo_sd', ascending=False)
T.round(4).to_csv(DISPERSION / 'kbo-2025-lineup-dispersion.csv')

top = P.loc[P.groupby('team').solo.idxmax()].set_index('team')['name']
low = P.loc[P.groupby('team').solo.idxmin()].set_index('team')['name']
print('| 구단 | 실력 평균 | 실력 표준편차 | 최고 | 최저 | 출루율 표준편차 | 장타율 표준편차 | 차이(기본값) | 차이(리그 공통) | 차이(선수별 주루) |')
print('| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |')
for t, r in T.iterrows():
    print(f'| {t} | {r.solo_mean:.2f} | {r.solo_sd:.3f} | {r.solo_max:.2f}({top[t]}) | {r.solo_min:.2f}({low[t]}) | {r.obp_sd:.3f} | {r.slg_sd:.3f} | '
          f'{r.diff_default:.3f} | {r.diff_common:.3f} | {r.diff_player:.3f} |')
print('\n상관(10개 구단, 피어슨 / 스피어만)')
for x in ['solo_sd', 'solo_cv', 'entropy', 'obp_sd', 'slg_sd']:
    for y in ['diff_common', 'diff_player']:
        print(f'  {x} ~ {y}: {T[x].corr(T[y]):.2f} / {T[x].corr(T[y], method="spearman"):.2f}')
print('\n| 구단 | 엔트로피 | 유효 선수 수 | 변동계수 | 차이(리그 공통) |')
for t, r in T.sort_values('entropy').iterrows():
    print(f'| {t} | {r.entropy:.4f} | {r.effective_n:.3f} | {r.solo_cv:.3f} | {r.diff_common:.3f} |')
print('엔트로피 근사 ln9 - 변동계수²/2 와의 상관:', np.corrcoef(T.entropy, np.log(9) - T.solo_cv ** 2 / 2)[0, 1].round(4))
print('\n차이(리그 공통) / 실력 표준편차:', (T.diff_common / T.solo_sd).round(3).to_dict())
