"""[번트 실험] 도루가 쉬운 리그에서 무사 1루의 강공, 번트, 도루 후 강공 비교. 사용: python bunt/scripts/steal.py
- 도루 후 강공: 현재 타자의 타석 전에 1루 주자가 한 번 뛴다. 성공률 p면 값은 p × (무사 2루) + (1 - p) × (1사 주자 없음)이다.
- case
  - once: 이번 한 번만 뛰고 나머지 주루는 sit-val 기본값이다. 환경은 KBO 2025와 9이닝 1~10점.
    현재 타자는 모든 환경에서 KBO 2025 평균 타자를 기준으로 한다.
  - often: 리그 전체에서 자주 뛴다(KBO 2025). 타석마다 1루 주자는 attempt_2nd, 2루 주자는 attempt_2nd의 1/3 비율로 시도하고 성공률은 p다.
    강공과 번트 뒤의 도루에도 적용한다.
  - often_matched: often에서 볼넷·안타를 같은 배수로 조정해 9이닝 기대 득점을 sit-val 기본 주루의 KBO 2025 값에 맞춘다.
- 타자: 현재 타자는 KBO 2025 평균 타자(often_matched는 조정한 평균 타자)의 볼넷·안타 비율을 k배 한 타자, 나머지 8명은 환경 평균 타자다.
- 번트는 success(항상 성공), nofail(실패 제외), actual(MLB 실제 분포), safe(전원 생존)다(analysis/sitval/bunt.mjs).
- 결과: bunt/league/data/bunt-steal.csv(성공률별 값), bunt/league/data/bunt-steal-breakeven.csv(도루 후 강공이 강공·번트와 같아지는 성공률)"""
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from envs import OUTCOMES, SCALES, envs
from paths import BUNT_LEAGUE, ensure
import sitval_engine as sv

E = envs()
KBO, RUNS = E[0], E[2:]
P = [round(0.05 * i, 2) for i in range(21)]              # 도루 성공률 0~1, 0.05 간격
ATTEMPTS = [0.3, 0.5]                                     # often: 타석마다 1루 주자가 2루를 노리는 비율
M = ['re', 'score']
VS = ['swing', 'success', 'nofail', 'actual', 'safe']


def run(environments, runner, scale_base):
    d = pd.DataFrame(sv.node('bunt.mjs', {'runner': runner, 'envs': environments, 'scales': SCALES, 'steal': True,
                                          'scale_base': scale_base, 'outcomes': OUTCOMES.to_dict('records')}))
    return d


def with_steal(d, case, attempt, p):
    d = d.assign(case=case, attempt_2nd=attempt, success_rate=p)
    for m in M:
        d[f'steal_{m}'] = p * d[f'steal_ok_{m}'] + (1 - p) * d[f'steal_out_{m}']
    return d


# once: 주루는 그대로이므로 상태 값은 한 번만 계산한다.
once = run([KBO, E[1], *RUNS], sv.DEFAULT_RUNNER, KBO['name'])
once = once[once.env != E[1]['name']]
base_runs = once[once.env == KBO['name']].env_runs9.iloc[0]
tables = [with_steal(once, 'once', np.nan, p) for p in P]

for a in ATTEMPTS:
    for p in P:
        runner = {**sv.DEFAULT_RUNNER, 's_r1_r2_safe': a * p, 's_r1_r2_out': a * (1 - p),
                  's_r2_r3_safe': a / 3 * p, 's_r2_r3_out': a / 3 * (1 - p)}
        tables.append(with_steal(run([KBO], runner, KBO['name']), 'often', a, p))
        d = run([KBO, {'name': 'matched', 'from': KBO['name'], 'target': float(base_runs)}], runner, None)
        tables.append(with_steal(d[d.env == 'matched'].assign(env=KBO['name']), 'often_matched', a, p))

T = pd.concat(tables, ignore_index=True)
keys = ['case', 'attempt_2nd', 'env', 'k']
cols = [*keys, 'success_rate', 'env_runs9', 'ops', *(f'{c}_{m}' for c in ['swing', 'steal', *VS[1:]] for m in M)]
T = T.sort_values(['case', 'attempt_2nd', 'env_runs9', 'k', 'success_rate'], kind='stable')
T[cols].round(4).to_csv(ensure(BUNT_LEAGUE) / 'bunt-steal.csv', index=False)


def cross(p, delta):
    """delta(도루 후 강공 - 상대)가 0 이상이 되는 성공률(이웃한 두 점 사이 직선). 성공률 0%에서 이미 이득이면 0, 100%에서도 손해면 nan"""
    if delta[0] >= 0:
        return 0.0
    for i in range(len(p) - 1):
        if delta[i] < 0 <= delta[i + 1]:
            return p[i] + (p[i + 1] - p[i]) * delta[i] / (delta[i] - delta[i + 1])
    return np.nan


rows = []
for key, g in T.groupby(keys, sort=False, dropna=False):
    f = g.iloc[0]
    row = {**dict(zip(keys, key)), 'ops': f.ops}
    for c in VS:
        for m in M:
            row[f'vs_{c}_{m}'] = cross(g.success_rate.to_numpy(), (g[f'steal_{m}'] - g[f'{c}_{m}']).to_numpy())
    rows.append(row)
B = pd.DataFrame(rows)
B.round(4).to_csv(BUNT_LEAGUE / 'bunt-steal-breakeven.csv', index=False)
pd.set_option('display.width', 250)
print(B.round(3).to_string(index=False))
a = T[(T.env == KBO['name']) & (T.k == 1) & T.success_rate.isin([0.6, 0.7, 0.8, 0.9])]
print(a[['case', 'attempt_2nd', 'success_rate', 'env_runs9', *(f'{c}_{m}' for m in M for c in ['swing', 'steal', 'success', 'actual', 'safe'])]].round(3).to_string(index=False))
