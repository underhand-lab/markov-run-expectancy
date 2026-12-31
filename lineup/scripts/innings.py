"""[타순 실험] 경기가 짧으면 최선 타순이 달라지는가. 같은 타선을 1·3·5·7·9이닝으로 계산한다. 사용: python lineup/scripts/innings.py
(먼저 lineup/scripts/extremes.py와 lineup/scripts/rank.py)
- 실제 타선: KBO 2025 구단별 타석 상위 9명의 타순 362,880가지를 모두 계산한다(6코어에서 몇 분). 생산성 순위는 rank.py의 9이닝 선수 실력이다.
- 가상 타선: 8명은 리그 평균 타자이고 한 명만 OPS가 다른 타자일 때, 그 한 명의 자리 9가지를 계산한다(slot.py와 같은 타자).
- 모든 경기는 정한 이닝을 다 하고, 시간 제한, 콜드게임, 끝내기는 없다. 주루는 sit-val 기본값.
- 결과: lineup/players/2025/data/의 kbo-2025-lineup-innings.csv(최선·최악), -rank.csv(자리별 선수), -ace.csv(팀 1위 타자를 한 자리에 고정한 손실),
  lineup/synthetic/data/slot-innings.csv"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP, LINEUP_SYNTHETIC
from kbo import ability, league, players
import sitval_engine as sv

INNINGS = [1, 3, 5, 7, 9]
TARGETS = [0.630, 0.820, 0.920]
ON, OUT = ['bb', '1B', '2B', '3B', 'hr'], ['so', 'go', 'fo']
LG = league()


def scale(f):
    on, out = f * sum(LG[c] for c in ON), sum(LG[c] for c in OUT)
    return {c: LG[c] * f if c in ON else LG[c] / out * (1 - on) for c in ON + OUT}


def ops(a):
    tb = a['1B'] + 2 * a['2B'] + 3 * a['3B'] + 4 * a['hr']
    return sum(a[c] for c in ON) + tb / (1 - a['bb'])


def fit(target):
    lo, hi = 0.01, 1 / sum(LG[c] for c in ON) - 1e-6
    for _ in range(60):
        mid = (lo + hi) / 2
        if ops(scale(mid)) < target: lo = mid
        else: hi = mid
    return scale((lo + hi) / 2)


def call(abilities, orders=None):
    payload = {'runner': sv.DEFAULT_RUNNER, 'players': [{'ability': a} for a in abilities]}
    if orders:
        payload['orders'] = orders
    return sv.node('lineup-innings.mjs', payload)


P = players()
teams = [(t, list(g['name']), [ability(r) for _, r in g.iterrows()]) for t, g in P.groupby('team', sort=True)]
solo = pd.read_csv(LINEUP / 'kbo-2025-player-solo-default.csv').set_index(['team', 'name'])['rank']
sv.install()
with ThreadPoolExecutor(6) as ex:
    results = list(ex.map(lambda t: call(t[2]), teams))

E = pd.read_csv(LINEUP / 'kbo-2025-lineup-extremes.csv').set_index('team')
main, ranks, ace = [], [], []
for (team, names, _), r in zip(teams, results):
    assert r['n'] == 362880 and r['innings'] == INNINGS
    for kind in ['best', 'worst']:                            # 9이닝 값은 extremes.py와 같아야 한다
        assert abs(r[kind][-1]['value'] - E.loc[team, kind]) < 1e-4, (team, kind)
    top = next(i for i, n in enumerate(names) if solo[team, n] == 1)
    for h, inn in enumerate(INNINGS):
        b, w = r['best'][h], r['worst'][h]
        main.append({'team': team, 'innings': inn, 'best': b['value'], 'worst': w['value'], 'diff': b['value'] - w['value'],
                     'best_order': ' / '.join(names[i] for i in b['order']), 'worst_order': ' / '.join(names[i] for i in w['order']),
                     'full_best': r['fullBest'][h], 'full_best_loss': b['value'] - r['fullBest'][h]})
        for kind, o in [('best', b['order']), ('worst', w['order'])]:
            ranks += [{'team': team, 'innings': inn, 'kind': kind, 'slot': s + 1, 'name': names[i], 'rank': solo[team, names[i]]}
                      for s, i in enumerate(o)]
        ace += [{'team': team, 'innings': inn, 'name': names[top], 'slot': s + 1, 'loss': b['value'] - r['fixed'][h][top][s]} for s in range(9)]

M, R, A = pd.DataFrame(main), pd.DataFrame(ranks), pd.DataFrame(ace)
M.round(4).to_csv(LINEUP / 'kbo-2025-lineup-innings.csv', index=False)
R.to_csv(LINEUP / 'kbo-2025-lineup-innings-rank.csv', index=False)
A.round(4).to_csv(LINEUP / 'kbo-2025-lineup-innings-ace.csv', index=False)

# 가상 타선
rows = []
base = call([LG] * 9, [list(range(9))])['values'][0]
for target in TARGETS:
    values = call([fit(target)] + [LG] * 8, [[0 if s == slot else s + (s < slot) for s in range(9)] for slot in range(9)])['values']
    rows += [{'ops': target, 'innings': inn, 'slot': slot + 1, 'runs': v[h], 'change': v[h] - base[h]}
             for slot, v in enumerate(values) for h, inn in enumerate(INNINGS)]
S = pd.DataFrame(rows)
S.round(5).to_csv(LINEUP_SYNTHETIC / 'slot-innings.csv', index=False)

pd.set_option('display.width', 200)
print(M.groupby('innings')[['best', 'diff', 'full_best_loss']].mean().round(4))
print(M.groupby('innings')[['diff', 'full_best_loss']].max().round(4))
for kind in ['best', 'worst']:
    print(kind, R[R.kind == kind].pivot_table(index='innings', columns='slot', values='rank').round(2).to_string())
top = R[(R.kind == 'best') & (R['rank'] == 1)]
print('1위 타자 자리 수', pd.crosstab(top.innings, top.slot).to_string())
print('1위 고정 손실', A.pivot_table(index='innings', columns='slot', values='loss').round(4).to_string())
print('가상', S.pivot_table(index=['ops', 'innings'], columns='slot', values='change').round(4).to_string())
