"""[번트 실험] 타자가 자주 사는 리그(사회인 야구 등)를 위한 두 가지 계산. 사용: python bunt/scripts/amateur.py
1. 번트가 이득이 되는 타자 생존 비율 → bunt/league/data/bunt-safe-rate.csv
   - KBO 2025 평균 타자. 번트 결과는 타자도 삶(무사 1·2루), 타자 아웃·주자 진루(1사 2루), 번트 실패(1사 1루) 셋이다.
   - fail_share: 타자가 살지 못한 번트 가운데 번트 실패의 비율. 병살도 1사 1루로 본다.
   - 생존 비율 p에서 번트의 값은 p × 생존 + (1 - p) × ((1 - fail_share) × 진루 + fail_share × 실패)이고, 강공과 같아지는 p를 구한다.
2. 9이닝 1~30점 환경에서 환경 평균 타자의 번트(실패 제외, 전원 생존) → bunt/runs/data/bunt-runs-extended.csv
환경의 정의는 bunt/scripts/envs.py, 번트 결과 조건은 analysis/sitval/bunt.mjs에 있다. 주루는 sit-val 기본값."""
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from envs import FINE, OUTCOMES, breakeven, envs
from paths import BUNT_LEAGUE, BUNT_RUNS, ensure
import sitval_engine as sv

KBO = envs()[0]


def run(environments, scales, outcomes):
    return pd.DataFrame(sv.node('bunt.mjs', {'runner': sv.DEFAULT_RUNNER, 'envs': environments, 'scales': scales,
                                             'scale_base': 'KBO 2025', 'outcomes': outcomes}))


# 1. 타자 생존 비율. 번트 실패(1사 1루)만 나오는 분포를 넣어 실패의 값을 얻는다.
v = run([KBO], [1], [dict(outs=1, runner_1b=1, runner_2b=0, runner_3b=0, runs=0, share=1.0)]).iloc[0]
rows = []
for fail in [0, 0.1, 0.2, 0.3, 0.4]:
    row = {'fail_share': fail}
    for m in ['re', 'score']:
        out = (1 - fail) * v[f'success_{m}'] + fail * v[f'actual_{m}']
        row[f'safe_rate_{m}'] = (v[f'swing_{m}'] - out) / (v[f'safe_{m}'] - out)
    rows.append(row)
A = pd.DataFrame(rows)
A.round(4).to_csv(ensure(BUNT_LEAGUE) / 'bunt-safe-rate.csv', index=False)

# 2. 9이닝 1~30점
E = [KBO, *({'name': str(r), 'from': 'KBO 2025', 'target': float(r)} for r in range(1, 31))]
R = run(E, FINE, OUTCOMES.to_dict('records'))
rows = []
for env, g in R[R.env != 'KBO 2025'].groupby('env', sort=False):
    f = g.iloc[0]
    row = {'env_runs9': int(env), 'env_obp': f.env_obp, 'env_ops': f.env_ops}
    for case in ['nofail', 'safe']:
        for m in ['re', 'score']:
            d = g[f'{case}_{m}'] - g[f'swing_{m}']
            row[f'{case}_d_{m}'] = np.interp(f.env_ops, g.ops, d)
            row[f'{case}_breakeven_{m}'] = breakeven(g.ops, d)
    rows.append(row)
B = pd.DataFrame(rows)
B.round(4).to_csv(ensure(BUNT_RUNS) / 'bunt-runs-extended.csv', index=False)
print(A.round(4).to_string(index=False))
print(B.round(4).to_string(index=False))
