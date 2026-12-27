"""[타순 실험: 생산성 배율] KBO 2025 삼성 9명의 생산성을 모두 같은 배율(×0.25, ×0.5, ×1, ×2, ×4)로 바꿨을 때
최선·최악 타순(362,880가지 전수 계산)이 바뀌는지 본다. 사용: python lineup/scripts/scale.py [league]
- 기준(×1): 인자 없이는 실제 기록. league를 주면 KBO 2025 리그 환경 기준으로, 삼성 9명 모두의 출루 odds에 같은 값 c를 곱해
  타석 순 타순의 9이닝 기대 득점을 리그 평균 타자 9명 타선(data/kbo-team-batting-2025.csv의 리그 합계)과 같게 맞춘 것을 ×1로 둔다.
  선수 사이의 차이는 그대로이고 팀 수준만 리그 평균이 된다. ×k는 그 위에 다시 k를 곱한다.
- 배율: 출루 대 아웃의 비(출루 odds = 출루 / 아웃)에 곱한다. 볼넷·안타를 그대로 곱하면 ×4에서 출루율이 1을 넘기 때문이다.
  출루 안의 볼넷·1루타·2루타·3루타·홈런 비율과 아웃 안의 삼진·땅볼·뜬공 비율은 그대로 둔다. ×1은 실제 기록이다.
- 주루는 타순 실험과 같은 sit-val 기본값. 생산성 순위는 그 배율에서 '그 선수 9명으로만 짠 타선'의 9이닝 기대 득점 순위다.
- 결과: lineup/2025/data/samsung-2025-lineup-scale.csv(배율별 최선·최악 타순), lineup/2025/data/samsung-2025-lineup-scale-players.csv(배율별 선수 능력과 순위).
  league 기준은 파일 이름 끝에 -league가 붙는다."""
import sys
import pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, KBO_TEAM_BATTING_2025, LINEUP
import sitval_engine as sv

TEAM, SCALES = '삼성', [0.25, 0.5, 1, 2, 4]
ON, OUT = ['bb', '1B', '2B', '3B', 'hr'], ['so', 'go', 'fo']
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv').query('team == @TEAM')


def ability(r, k):
    a = {c: r[c] / r.pa_model for c in ON + OUT}
    ob = sum(a[c] for c in ON)
    odds = k * ob / (1 - ob)
    ob2 = odds / (1 + odds)
    return {c: a[c] * (ob2 / ob if c in ON else (1 - ob2) / (1 - ob)) for c in ON + OUT}


def base_re(abilities):
    """타석 순 타순(표의 순서)의 9이닝 기대 득점"""
    return sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': [{'team': 't', 'players': [
        {'name': str(i), 'ability': a} for i, a in enumerate(abilities)], 'orders': [[str(i) for i in range(9)]]}]})[0]['values'][0]


LEAGUE = len(sys.argv) > 1 and sys.argv[1] == 'league'
SUFFIX, c = ('-league', None) if LEAGUE else ('', 1.0)
if LEAGUE:
    d = pd.read_csv(KBO_TEAM_BATTING_2025).sum(numeric_only=True)   # bunt/scripts/by-ops.py와 같은 리그 평균 타자
    bb, hits, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
    bip = pa - bb - hits - d['SO']
    lg = {'bb': bb, '1B': hits - d['2B'] - d['3B'] - d['HR'], '2B': d['2B'], '3B': d['3B'], 'hr': d['HR'],
          'so': d['SO'], 'go': bip / 2, 'fo': bip / 2}
    lg = {k: v / pa for k, v in lg.items()}
    target = base_re([lg] * 9)
    lo, hi = 0.2, 5.0                                                 # 이분법으로 c를 찾는다
    for _ in range(40):
        c = (lo + hi) / 2
        if base_re([ability(r, c) for _, r in P.iterrows()]) < target: lo = c
        else: hi = c
    print(f'리그 평균 타자 9명 타선 {target:.4f}점, 삼성 실제 {base_re([ability(r, 1) for _, r in P.iterrows()]):.4f}점 → c = {c:.4f}')


players, teams = [], []
for k in SCALES:
    abil = [(r['name'], ability(r, k * c)) for _, r in P.iterrows()]
    teams.append({'team': f'x{k:g}', 'players': [{'name': n, 'ability': a} for n, a in abil]})
    for n, a in abil:
        ob = sum(a[c] for c in ON)
        tb = a['1B'] + 2 * a['2B'] + 3 * a['3B'] + 4 * a['hr']
        players.append({'k': k, 'name': n, 'obp': ob, 'slg': tb / (1 - a['bb']), 'ability': a})

solo = sv.node('player-solo.mjs', {'runner': sv.DEFAULT_RUNNER, 'players': [
    {'team': f'x{p["k"]:g}', 'name': p['name'], 'ability': p['ability']} for p in players]})
S = pd.DataFrame([{k: v for k, v in p.items() if k != 'ability'} for p in players])
S['solo'] = [s['solo'] for s in solo]
S['rank'] = S.groupby('k').solo.rank(ascending=False, method='min').astype(int)
S['ops'] = S.obp + S.slg
S.round(4).to_csv(LINEUP / f'samsung-2025-lineup-scale-players{SUFFIX}.csv', index=False)

res = pd.DataFrame(sv.node('lineup-exhaust.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': teams}))
res.insert(0, 'k', SCALES)
rank = {(r.k, r['name']): r['rank'] for _, r in S.iterrows()}
for kind in ['best', 'worst']:
    res[f'{kind}_ranks'] = [' / '.join(str(rank[(k, n)]) for n in o) for k, o in zip(res.k, res[f'{kind}_order'])]
    res[f'{kind}_order'] = res[f'{kind}_order'].map(' / '.join)
res['diff'] = res.best - res.worst
# ×1의 최선·최악 타순을 그 배율에 그대로 썼을 때의 값과, 그 배율의 최선·최악과의 차
one = res[res.k == 1].iloc[0]
ev = sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': [
    dict(t, orders=[one.best_order.split(' / '), one.worst_order.split(' / ')]) for t in teams]})
res['x1_best_value'] = [e['values'][0] for e in ev]
res['x1_worst_value'] = [e['values'][1] for e in ev]
res['x1_best_loss'] = res.best - res.x1_best_value
res['x1_worst_gap'] = res.x1_worst_value - res.worst
cols = ['k', 'base', 'best', 'worst', 'diff', 'median', 'x1_best_value', 'x1_best_loss', 'x1_worst_value', 'x1_worst_gap',
        'best_order', 'best_ranks', 'worst_order', 'worst_ranks']
res[cols].round(4).to_csv(LINEUP / f'samsung-2025-lineup-scale{SUFFIX}.csv', index=False)

print('| 배율 | 팀 평균 OPS | 최선 | 최악 | 차이 | 최선 타순이 ×1과 같은가 | ×1 최선 타순의 손해 | 최악 타순이 ×1과 같은가 | ×1 최악 타순과 최악의 차 |')
print('| --- | --- | --- | --- | --- | --- | --- | --- | --- |')
for _, r in res.iterrows():
    ops = S[S.k == r.k].ops.mean()
    print(f'| ×{r.k:g} | {ops:.3f} | {r.best:.3f} | {r.worst:.3f} | {r["diff"]:.3f} | '
          f'{"같음" if r.best_order == one.best_order else "다름"} | {r.x1_best_loss:.4f} | '
          f'{"같음" if r.worst_order == one.worst_order else "다름"} | {r.x1_worst_gap:.4f} |')
for _, r in res.iterrows():
    print(f'\n×{r.k:g}')
    for kind, label in [('best', '최선'), ('worst', '최악')]:
        print(f'  - {label}: ' + ' / '.join(f'{n}({k})' for n, k in zip(r[f"{kind}_order"].split(" / "), r[f"{kind}_ranks"].split(" / "))))
print('\n선수 순위(배율별)')
print(S.pivot(index='name', columns='k', values='rank').sort_values(1).to_string())
