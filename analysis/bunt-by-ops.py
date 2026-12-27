"""[번트 실험] 네 환경(KBO 2025, MLB 2025, 극단적 고득점, 극단적 저득점)과 현재 타자의 생산성(OPS)별로
무사 1루 강공과 번트(항상 성공, MLB 실제 번트 타구 결과 분포)의 기대 득점·득점 확률(1점 이상)을 계산한다.
결과는 bunt/ops/data/bunt-by-ops.csv. 사용: python bunt-by-ops.py
같은 계산을 배수 0~2, 0.05 간격으로 한 결과는 bunt/ops/data/bunt-by-ops-fine.csv(번트 실험 문서의 그래프와 OPS 슬라이더가 읽는다).
각 환경의 평균 타자 OPS에서의 값(그래프의 ◆, 0.05 간격 사이는 직선으로 이은 값)은 bunt/ops/data/bunt-by-ops-env-average.csv.
- KBO 2025: data/kbo-team-batting-2025.csv의 리그 합계. 몸에 맞는 공은 볼넷에, 희생번트는 뺀다. 인플레이 아웃은 땅볼·뜬공 반씩.
- MLB 2025: data/sitval-input-mlb-2025.json(Retrosheet 타석 기록 합계)
- 극단적 고득점·저득점: KBO 2025 평균 타자의 볼넷·안타 비율을 같은 배수로 늘리거나 줄여 9이닝 기대 득점을 10점, 2점에 맞춘다.
- 생산성별 타자: KBO 2025 평균 타자의 볼넷·안타 비율을 0, 0.5, 1, 1.5, 2배로 한 타자. 안타 종류 비율은 지키고,
  나머지 타석은 아웃(삼진·땅볼·뜬공 비율 유지)으로 채운다. 네 환경 모두 같은 타자라 단계마다 OPS가 하나다.
  OPS = 출루율 + 장타율. 출루율 = (볼넷 + 몸에 맞는 공 + 안타) / 타석, 장타율 = 루타 / (타석 - 볼넷 - 몸에 맞는 공). 희생번트는 뺐다.
- 타순: 현재 타자만 생산성별 타자, 나머지 8명은 그 환경의 평균 타자. 주루는 sit-val 기본값. 값은 그 이닝이 끝날 때까지다."""
import json
import numpy as np
import pandas as pd
from paths import DATA, KBO_TEAM_BATTING_2025, BUNT_OPS
import sitval_engine as sv

d = pd.read_csv(KBO_TEAM_BATTING_2025).sum(numeric_only=True)
bb, hits, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
bip = pa - bb - hits - d['SO']
kbo = {'bb': int(bb), '1B': int(hits - d['2B'] - d['3B'] - d['HR']), '2B': int(d['2B']), '3B': int(d['3B']), 'hr': int(d['HR']),
       'so': int(d['SO']), 'go': int(bip // 2), 'fo': int(bip - bip // 2)}
mlb = json.load(open(DATA / 'sitval-input-mlb-2025.json'))['batter']
outcomes = pd.read_csv(DATA / 'mlb-bunt-outcomes-2015-2026.csv').to_dict('records')

ENVS = [('KBO 2025', {'counts': kbo}), ('MLB 2025', {'counts': mlb}),
        ('고득점(9이닝 10점)', {'from': 'KBO 2025', 'target': 10.0}), ('저득점(9이닝 2점)', {'from': 'KBO 2025', 'target': 2.0})]
SCALES = [0, 0.5, 1, 1.5, 2]
FINE = [round(i * 0.05, 2) for i in range(41)]


def run(scales):
    res = sv.node('bunt.mjs', {'runner': sv.DEFAULT_RUNNER, 'envs': [{'name': n, **e} for n, e in ENVS], 'scales': scales,
                               'scale_base': 'KBO 2025', 'outcomes': outcomes})
    R = pd.DataFrame(res)
    R['success_d_re'] = R.success_re - R.swing_re
    R['success_d_score'] = R.success_score - R.swing_score
    R['actual_d_re'] = R.actual_re - R.swing_re
    R['actual_d_score'] = R.actual_score - R.swing_score
    return R


R = run(SCALES)
R.round(4).to_csv(BUNT_OPS / 'bunt-by-ops.csv', index=False)
F = run(FINE)[['env', 'env_ops', 'k', 'ops', 'swing_re', 'swing_score', 'actual_d_re', 'actual_d_score', 'success_d_re', 'success_d_score']]
F.round(4).to_csv(BUNT_OPS / 'bunt-by-ops-fine.csv', index=False)
AVG_COLS = ['swing_re', 'swing_score', 'actual_d_re', 'actual_d_score', 'success_d_re', 'success_d_score']
pd.DataFrame([{'env': env, 'ops': g.env_ops.iloc[0], **{c: np.interp(g.env_ops.iloc[0], g.ops, g[c]) for c in AVG_COLS}}
              for env, g in F.groupby('env', sort=False)]).round(4).to_csv(BUNT_OPS / 'bunt-by-ops-env-average.csv', index=False)

for env, g in R.groupby('env', sort=False):
    f = g.iloc[0]
    print(f'\n## {env}: 9이닝 기대 득점 {f.env_runs9:.2f}, 평균 타자 타율 {f.env_avg:.3f}·출루율 {f.env_obp:.3f} (볼넷·안타 배수 {f.env_factor:.3f})')
    print('| 배수 | OPS | 타율 / 출루율 / 장타율 | 강공 기대 득점 | 번트 성공 시 | 기대 득점 변화(성공) | 기대 득점 변화(실제 분포) | 강공 득점 확률 | 득점 확률 변화(성공) | 득점 확률 변화(실제 분포) |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |')
    for _, r in g.iterrows():
        print(f'| {r.k:g} | {r.ops:.3f} | {r.avg:.3f} / {r.obp:.3f} / {r.slg:.3f} | {r.swing_re:.3f} | {r.success_re:.3f} | {r.success_d_re:+.3f} | {r.actual_d_re:+.3f} '
              f'| {r.swing_score:.3f} | {r.success_d_score * 100:+.1f}%p | {r.actual_d_score * 100:+.1f}%p |')
