"""[번트 실험] 수비가 약한 리그에서 번트가 이득이 되는 타자 생존 비율. 사용: python bunt/scripts/weak-defense.py
- KBO 2025 평균 타자의 인플레이 아웃(땅볼·뜬공) 가운데 error_share를 실책 출루(단타와 같은 주루)로 바꾼다. 강공에도, 번트 뒤 타자에게도 적용한다.
- case
  - error: 실책만 넣는다. 득점 수준이 함께 오른다.
  - error_matched: 실책을 넣고 볼넷·안타를 같은 배수로 줄여, 9이닝 기대 득점을 실책이 없는 값에 맞춘다.
  - hits_matched: 실책 없이 볼넷·안타를 같은 배수로 늘려, 9이닝 기대 득점을 같은 error_share의 error에 맞춘다.
- 현재 타자와 나머지 8명은 모두 그 환경의 평균 타자다. 생존 비율의 정의와 계산식은 bunt/scripts/amateur.py와 같다.
- 결과: bunt/league/data/bunt-weak-defense.csv"""
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from envs import envs
from paths import BUNT_LEAGUE, ensure
import sitval_engine as sv

KBO = envs()[0]
ERRORS = [0.1, 0.2, 0.3]
FAILS = [0, 0.1, 0.2, 0.3, 0.4]
# 번트 실패(1사 1루)만 나오는 분포를 넣어 실패의 값을 얻는다.
FAIL_ONLY = [dict(outs=1, runner_1b=1, runner_2b=0, runner_3b=0, runs=0, share=1.0)]


def run(environments):
    return sv.node('bunt.mjs', {'runner': sv.DEFAULT_RUNNER, 'envs': environments, 'scales': [1], 'outcomes': FAIL_ONLY})


raw = run([KBO, *({**KBO, 'name': f'error {e}', 'error': e} for e in ERRORS)])
base = raw[0]['env_runs9']
matched = run([KBO,
               *({'name': f'error_matched {e}', 'from': KBO['name'], 'target': base, 'error': e} for e in ERRORS),
               *({'name': f'hits_matched {e}', 'from': KBO['name'], 'target': r['env_runs9']} for e, r in zip(ERRORS, raw[1:]))])[1:]
cases = [*(('error', e, r) for e, r in zip([0, *ERRORS], raw)),
         *(('error_matched', e, r) for e, r in zip(ERRORS, matched[:3])),
         *(('hits_matched', e, r) for e, r in zip(ERRORS, matched[3:]))]

rows = []
for case, e, v in cases:
    for fail in FAILS:
        row = {'case': case, 'error_share': e, 'hit_factor': v['env_factor'], 'env_runs9': v['env_runs9'],
               'env_reach': v['env_obp'], 'fail_share': fail}
        for m in ['re', 'score']:
            out = (1 - fail) * v[f'success_{m}'] + fail * v[f'actual_{m}']
            row[f'safe_rate_{m}'] = (v[f'swing_{m}'] - out) / (v[f'safe_{m}'] - out)
        rows.append(row)
T = pd.DataFrame(rows).round(4)
T.to_csv(ensure(BUNT_LEAGUE) / 'bunt-weak-defense.csv', index=False)
print(T.to_string(index=False))
