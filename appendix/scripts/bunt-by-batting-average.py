"""[부록 번트 실험: 타율 기준] 네 환경(KBO 2025, MLB 2025, 극단적 고득점, 극단적 저득점)과 현재 타자의 타율(.000~.400)별로
무사 1루 강공과 번트(항상 성공, MLB 실제 번트 타구 결과 분포)의 기대 득점·득점 확률(1점 이상)을 계산한다.
결과는 appendix/data/bunt-by-batting-average.csv. 사용: python appendix/scripts/bunt-by-batting-average.py
- KBO 2025: data/kbo-team-batting-2025.csv의 리그 합계. 몸에 맞는 공은 볼넷에, 희생번트는 뺀다. 인플레이 아웃은 땅볼·뜬공 반씩.
- MLB 2025: data/sitval-input-mlb-2025.json(Retrosheet 타석 기록 합계)
- 극단적 고득점·저득점: KBO 2025 평균 타자의 볼넷·안타 비율을 같은 배수로 늘리거나 줄여 9이닝 기대 득점을 10점, 2점에 맞춘다.
- 타율별 타자: 그 환경 평균의 볼넷률·삼진률·안타 종류 비율·땅볼:뜬공을 지키고 타율(안타 / (타석 - 볼넷))만 바꾼다.
- 타순: 현재 타자만 타율별 타자, 나머지 8명은 그 환경의 평균 타자. 주루는 sit-val 기본값. 값은 그 이닝이 끝날 때까지다."""
import json
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, KBO_TEAM_BATTING_2025, APPENDIX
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
TIERS = [0.0, 0.1, 0.2, 0.3, 0.4]
res = sv.node('bunt.mjs', {'runner': sv.DEFAULT_RUNNER, 'envs': [{'name': n, **e} for n, e in ENVS], 'tiers': TIERS, 'outcomes': outcomes})
R = pd.DataFrame(res)
R['success_d_re'] = R.success_re - R.swing_re
R['success_d_score'] = R.success_score - R.swing_score
R['actual_d_re'] = R.actual_re - R.swing_re
R['actual_d_score'] = R.actual_score - R.swing_score
R.round(4).to_csv(APPENDIX / 'bunt-by-batting-average.csv', index=False)

for env, g in R.groupby('env', sort=False):
    f = g.iloc[0]
    print(f'\n## {env}: 9이닝 기대 득점 {f.env_runs9:.2f}, 평균 타자 타율 {f.env_avg:.3f}·출루율 {f.env_obp:.3f} (볼넷·안타 배수 {f.env_factor:.3f})')
    print('| 현재 타자 타율 | 출루율 | 강공 기대 득점 | 번트 성공 시 | 기대 득점 변화(성공) | 기대 득점 변화(실제 분포) | 강공 득점 확률 | 득점 확률 변화(성공) | 득점 확률 변화(실제 분포) |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- | --- |')
    for _, r in g.iterrows():
        print(f'| {r.avg:.3f} | {r.obp:.3f} | {r.swing_re:.3f} | {r.success_re:.3f} | {r.success_d_re:+.3f} | {r.actual_d_re:+.3f} '
              f'| {r.swing_score:.3f} | {r.success_d_score * 100:+.1f}%p | {r.actual_d_score * 100:+.1f}%p |')
