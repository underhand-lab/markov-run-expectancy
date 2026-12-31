"""[타순 실험] KBO 2025 10개 구단마다 타석이 가장 많은 타자 9명으로 타순 362,880가지를 모두 계산해
최선·최악 타순의 9이닝 기대 득점과 그 차이를 구한다. sit-val 앱의 타순 찾기 결과도 함께 비교한다.
사용: python lineup/scripts/extremes.py
- 입력: data/kbo-2025-lineup-players.csv(고른 9명의 타석 결과 확률과 순위). KBO 기록실 원본에서 analysis/build-kbo-inputs.py로 만들며, 원본은 공개하지 않는다.
- 능력: 몸에 맞는 공은 볼넷에 합치고 희생번트는 타석에서 뺀다. 인플레이 아웃은 땅볼·뜬공 반씩(KBO 기록에 구분이 없다).
- 주루: 모두 sit-val 기본값(선수별 주루 없음). 기준 타순은 타석이 많은 순서다(실제 타순이 아니다).
- 결과: lineup/players/2025/data/kbo-2025-lineup-extremes.csv. 시즌 환산은 144경기 × 9이닝 기대 득점 차이다. 구단마다 약 1분 걸린다."""
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP
from kbo import ability, players
import sitval_engine as sv

P = players()
teams = [{'team': t, 'players': [{'name': r['name'], 'ability': ability(r)} for _, r in g.iterrows()]}
         for t, g in P.groupby('team', sort=True)]
res = pd.DataFrame(sv.node('lineup-exhaust.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': teams}))
res['diff'] = res.best - res.worst
res['diff_season'] = res['diff'] * 144
res['app_best_gap'] = res.best - res.app_best
res['app_worst_gap'] = res.app_worst - res.worst
for c in ['best_order', 'worst_order', 'app_best_order', 'app_worst_order']:
    res[c] = res[c].map(lambda o: ' / '.join(o))
res.round(4).to_csv(LINEUP / 'kbo-2025-lineup-extremes.csv', index=False)

print('| 구단 | 최선 | 최악 | 차이(경기당) | 시즌 환산(144경기) | 중앙값 | 앱 최선과의 차 | 앱 최악과의 차 |')
print('| --- | --- | --- | --- | --- | --- | --- | --- |')
for _, r in res.iterrows():
    print(f'| {r.team} | {r.best:.3f} | {r.worst:.3f} | {r["diff"]:.3f} | {r.diff_season:.1f} | {r["median"]:.3f} | {r.app_best_gap:.4f} | {r.app_worst_gap:.4f} |')
for _, r in res.iterrows():
    print(f'\n{r.team}\n  최선: {r.best_order}\n  최악: {r.worst_order}')
