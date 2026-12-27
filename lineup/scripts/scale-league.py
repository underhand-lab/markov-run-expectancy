"""[타순 실험: 리그 환경 기준 생산성 배율, 10개 구단] lineup/scripts/scale.py league를 KBO 2025 10개 구단 모두에 적용하고 평균을 낸다.
사용: python lineup/scripts/scale-league.py  (계산 50번을 5개씩 동시에 돌린다. 20분 안팎)
- 기준(×1): 구단마다 9명 모두의 출루 odds에 같은 값 c를 곱해, 타석 순 타순의 9이닝 기대 득점을
  KBO 2025 리그 평균 타자 9명 타선과 같게 맞춘다. ×k는 그 위에 출루 odds를 다시 k배 한다.
- 배율, 주루(sit-val 기본값), 생산성 순위의 정의는 lineup/scripts/scale.py와 같다. 탐색은 362,880가지 전수 계산이다.
- 결과: lineup/2025/data/kbo-2025-lineup-scale-league.csv(구단·배율별 최선·최악 타순과 ×1 타순의 값),
  lineup/2025/data/kbo-2025-lineup-scale-league-rank.csv(구단·배율·타순 자리별 선수와 순위)"""
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, KBO_TEAM_BATTING_2025, LINEUP
import sitval_engine as sv

SCALES = [0.25, 0.5, 1, 2, 4]
ON, OUT = ['bb', '1B', '2B', '3B', 'hr'], ['so', 'go', 'fo']
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv')


def ability(r, k):
    a = {c: r[c] / r.pa_model for c in ON + OUT}
    ob = sum(a[c] for c in ON)
    odds = k * ob / (1 - ob)
    ob2 = odds / (1 + odds)
    return {c: a[c] * (ob2 / ob if c in ON else (1 - ob2) / (1 - ob)) for c in ON + OUT}


def evaluate(abilities, orders):
    """같은 9명(이름은 0~8)의 여러 타순 값"""
    return sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': [{'team': 't', 'players': [
        {'name': str(i), 'ability': a} for i, a in enumerate(abilities)], 'orders': orders}]})[0]['values']


BASE = [[str(i) for i in range(9)]]
d = pd.read_csv(KBO_TEAM_BATTING_2025).sum(numeric_only=True)   # bunt/scripts/by-ops.py와 같은 리그 평균 타자
bb, hits, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
bip = pa - bb - hits - d['SO']
lg = {'bb': bb, '1B': hits - d['2B'] - d['3B'] - d['HR'], '2B': d['2B'], '3B': d['3B'], 'hr': d['HR'], 'so': d['SO'], 'go': bip / 2, 'fo': bip / 2}
TARGET = evaluate([{k: v / pa for k, v in lg.items()}] * 9, BASE)[0]


def calibrate(g):
    lo, hi = 0.2, 5.0
    for _ in range(30):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if evaluate([ability(r, c) for _, r in g.iterrows()], BASE)[0] < TARGET else (lo, c)
    return (lo + hi) / 2


teams = {t: g for t, g in P.groupby('team', sort=True)}
with ThreadPoolExecutor(5) as ex:
    C = dict(zip(teams, ex.map(calibrate, teams.values())))
print(f'리그 평균 타자 9명 타선 {TARGET:.4f}점. 구단별 c: ' + ', '.join(f'{t} {c:.3f}' for t, c in C.items()))

jobs, ranks = [], []
for t, g in teams.items():
    for k in SCALES:
        abil = [(r['name'], ability(r, k * C[t])) for _, r in g.iterrows()]
        jobs.append((t, k, abil))
solo = sv.node('player-solo.mjs', {'runner': sv.DEFAULT_RUNNER, 'players': [
    {'team': f'{t}|{k}', 'name': n, 'ability': a} for t, k, abil in jobs for n, a in abil]})
S = pd.DataFrame(solo)
S[['team', 'k']] = S.team.str.split('|', expand=True)
S['k'] = S.k.astype(float)
S['rank'] = S.groupby(['team', 'k']).solo.rank(ascending=False, method='min').astype(int)
rank = {(r.team, r.k, r['name']): r['rank'] for _, r in S.iterrows()}


def search(job):
    t, k, abil = job
    out = sv.node('lineup-exhaust.mjs', {'runner': sv.DEFAULT_RUNNER, 'skip_app': True, 'teams': [
        {'team': t, 'players': [{'name': n, 'ability': a} for n, a in abil]}]})[0]
    print(f'{t} ×{k:g} 완료', flush=True)
    return dict(team=t, k=k, c=C[t], base=out['base'], best=out['best'], worst=out['worst'], median=out['median'],
                best_order=out['best_order'], worst_order=out['worst_order'])


with ThreadPoolExecutor(5) as ex:
    R = pd.DataFrame(list(ex.map(search, jobs)))

# 그 구단 ×1의 최선·최악 타순을 다른 배율에 그대로 썼을 때
one = R[R.k == 1].set_index('team')
names = {t: [n for n, _ in abil] for t, k, abil in jobs if k == 1}
vals = []
for t, k, abil in jobs:
    idx = {n: str(i) for i, n in enumerate(names[t])}
    vals.append(evaluate([a for _, a in abil], [[idx[n] for n in one.loc[t, 'best_order']], [idx[n] for n in one.loc[t, 'worst_order']]]))
R['x1_best_loss'] = R.best - [v[0] for v in vals]
R['x1_worst_gap'] = [v[1] for v in vals] - R.worst
R['diff'] = R.best - R.worst
R['best_same'] = [o == one.loc[t, 'best_order'] for t, o in zip(R.team, R.best_order)]
R['worst_same'] = [o == one.loc[t, 'worst_order'] for t, o in zip(R.team, R.worst_order)]

rows = []
for _, r in R.iterrows():
    for kind in ['best', 'worst']:
        for slot, n in enumerate(r[f'{kind}_order'], 1):
            rows.append(dict(team=r.team, k=r.k, kind=kind, slot=slot, name=n, rank=rank[(r.team, r.k, n)]))
K = pd.DataFrame(rows)
K.to_csv(LINEUP / 'kbo-2025-lineup-scale-league-rank.csv', index=False)
for kind in ['best', 'worst']:
    R[f'{kind}_ranks'] = [' / '.join(str(rank[(t, k, n)]) for n in o) for t, k, o in zip(R.team, R.k, R[f'{kind}_order'])]
    R[f'{kind}_order'] = R[f'{kind}_order'].map(' / '.join)
cols = ['team', 'k', 'c', 'base', 'best', 'worst', 'diff', 'median', 'best_same', 'x1_best_loss', 'worst_same', 'x1_worst_gap',
        'best_order', 'best_ranks', 'worst_order', 'worst_ranks']
R[cols].round(4).to_csv(LINEUP / 'kbo-2025-lineup-scale-league.csv', index=False)

print('\n| 배율 | 최선 - 최악(평균) | 최선 타순이 ×1과 같은 구단 | ×1 최선 타순의 손해(평균 / 최대) | 손해 / 차이(평균) | 최악 타순이 ×1과 같은 구단 |')
print('| --- | --- | --- | --- | --- | --- |')
for k, g in R.groupby('k'):
    print(f'| ×{k:g} | {g["diff"].mean():.3f} | {g.best_same.sum()} / 10 | {g.x1_best_loss.mean():.4f} / {g.x1_best_loss.max():.4f} '
          f'| {(g.x1_best_loss / g["diff"]).mean() * 100:.1f}% | {g.worst_same.sum()} / 10 |')
for kind, label in [('best', '최선'), ('worst', '최악')]:
    A = K[K.kind == kind].pivot_table(index='slot', columns='k', values='rank', aggfunc='mean')
    print(f'\n{label} 타순 자리별 평균 순위\n' + A.round(1).to_string())
    one_slot = K[(K.kind == kind) & (K['rank'] == 1)].groupby(['k', 'slot']).size().unstack(fill_value=0)
    print(f'{label} 타순에서 1위가 선 자리(구단 수)\n' + one_slot.to_string())
