"""[타순 실험: 선수별 주루] KBO 2025 10개 구단 타자 9명(lineup/scripts/extremes.py와 같은 선수)의 최선·최악 타순을
KBO 2025 리그 공통 주루와 선수별 주루로 다시 찾는다.
사용: SITVAL_CORE=<sit-val ccc1384 이후 sit-val-core 번들> python lineup/scripts/runner.py  (먼저 python lineup/scripts/runner-profiles.py)
- 주루값: lineup/runner/data/kbo-2025-runner-league.json(리그 공통), lineup/runner/data/kbo-2025-runner-players.csv(선수별, 리그 값으로 축소 추정).
  선수 번호(player_id)로 잇고, 주루 기록이 없는 선수는 리그 값을 쓴다. 폭투와 병살 가능 땅볼은 모두 리그 값이다.
- 탐색: 선수별 주루를 넣은 정확 탐색은 sit-val ccc1384의 optimizeLineup이다(아직 릴리스 전이라 SITVAL_CORE로 번들을 넘긴다).
  찾은 타순에서 두 타자를 맞바꾼 36가지로 더 나은(나쁜) 타순이 없는지도 확인한다. 이전 탐색(v0.1.1)의 결과도 함께 낸다.
- 결과: lineup/runner/data/kbo-2025-lineup-runner.csv. 시즌 환산은 144경기다."""
import json
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, RUNNER
import sitval_engine as sv

KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo']
league = json.loads((RUNNER / 'kbo-2025-runner-league.json').read_text())
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv')
R = pd.read_csv(RUNNER / 'kbo-2025-runner-players.csv').dropna(subset=['player_id'])
R['player_id'] = R.player_id.astype(int)
R = R.set_index('player_id')
RKEYS = [k for k in league if k in R.columns]


# 합이 1이어야 하는 묶음. 저장할 때 반올림했으니 마지막 항목을 1 - 나머지로 맞춘다.
EXACT = [['1B_r2_home_safe', '1B_r2_home_out', '1B_r2_r3_safe'], ['1B_r1_r3_safe', '1B_r1_r3_out', '1B_r1_r2_safe'],
         ['2B_r1_home_safe', '2B_r1_home_out', '2B_r1_r3_safe'], ['fo_r3_home_safe', 'fo_r3_home_out', 'fo_r3_r3_safe']]


def exact(r):
    for *head, last in EXACT:
        r[last] = 1 - sum(r[k] for k in head)
    return r


def runner(pid):
    r = dict(league)
    if pid in R.index:
        r.update({k: float(R.loc[pid, k]) for k in RKEYS})
    return exact(r)


league = exact(league)


missing = [n for n, pid in zip(P.name, P.player_id) if pid not in R.index]
print('주루 기록 없는 선수:', missing or '없음')
teams = [{'team': t, 'players': [{'name': r['name'], 'ability': {k: r[k] / r.pa_model for k in KEYS}, 'runner': runner(int(r.player_id))}
                                 for _, r in g.iterrows()]}
         for t, g in P.groupby('team', sort=True)]
res = pd.DataFrame(sv.node('lineup-runner.mjs', {'runner': league, 'teams': teams}))
res['common_diff'] = res.common_best - res.common_worst
res['player_diff'] = res.player_best - res.player_worst
res['player_diff_season'] = res.player_diff * 144
res['old_best_gap'] = res.player_best - res.old_best
res['old_worst_gap'] = res.old_worst - res.player_worst
res['common_best_loss'] = res.player_best - res.common_best_under_player
for c in [c for c in res.columns if c.endswith('_order')]:
    res[c] = res[c].map(lambda o: ' / '.join(o))
res.round(5).to_csv(RUNNER / 'kbo-2025-lineup-runner.csv', index=False)

print('| 구단 | 리그 공통 차이 | 선수별 최선 | 선수별 최악 | 선수별 차이 | 시즌 환산 | 공통 최선 타순의 손해 | 이전 탐색 최선 차 | 이전 탐색 최악 차 | 맞바꾸기 확인 |')
print('| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |')
for _, r in res.iterrows():
    ok = '통과' if max(r.player_best_swap_gain, r.player_worst_swap_gain) <= 1e-9 else '실패'
    print(f'| {r.team} | {r.common_diff:.3f} | {r.player_best:.3f} | {r.player_worst:.3f} | {r.player_diff:.3f} | {r.player_diff_season:.1f} | '
          f'{r.common_best_loss:.4f} | {r.old_best_gap:.4f} | {r.old_worst_gap:.4f} | {ok} |')
for _, r in res.iterrows():
    print(f'\n{r.team}\n  선수별 최선: {r.player_best_order}\n  선수별 최악: {r.player_worst_order}\n  공통 최선: {r.common_best_order}')
