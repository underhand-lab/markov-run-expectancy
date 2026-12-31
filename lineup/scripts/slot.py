"""[타순 실험: 가상 타선] 타순 자리마다의 중요도. 9명이 모두 KBO 2025 리그 평균 타자인 타선에서 한 자리의 타자만
생산성(OPS)이 다른 타자로 바꿨을 때 9이닝 기대 득점이 얼마나 변하는지 잰다. 사용: python lineup/scripts/slot.py
- 바꾸는 타자: 리그 평균 타자의 볼넷·안타 비율에 같은 배수를 곱해 목표 OPS를 맞춘다. 안타 종류 비율은 지키고,
  나머지 타석은 아웃(삼진·땅볼·뜬공 비율 유지)으로 채운다. 번트 실험(analysis/sitval/bunt.mjs)의 타자 단계와 같은 방식이다.
- OPS = 출루율 + 장타율. 출루율 = (볼넷 + 안타) / 타석, 장타율 = 루타 / (타석 - 볼넷).
- 주루는 sit-val 기본값.
- 유형 실험: 같은 OPS에서 출루율과 장타율의 비중만 바꾼다. 균형형(위의 타자)에서 출루형은 출루율 +.030·장타율 -.030,
  장타형은 출루율 -.030·장타율 +.030이다. 볼넷·1루타에 곱하는 배수와 2루타·3루타·홈런에 곱하는 배수를 따로 정해 맞춘다.
  리그 평균 OPS(약 0.724)도 함께 계산한다. solo는 그 타자 9명으로만 짠 타선의 9이닝 기대 득점이다.
- 두 유형 함께: 7명은 리그 평균 타자이고, 같은 OPS의 출루형 1명과 장타형 1명을 서로 다른 두 자리에 넣는 72가지를 모두 계산한다.
  synergy는 두 명을 함께 넣은 변화에서 한 명씩 넣은 변화의 합을 뺀 값이다. gap은 (장타형 자리 - 출루형 자리)를 9로 나눈 나머지로,
  1이면 장타형이 출루형 바로 뒤, 8이면 바로 앞이다.
- 출루율·장타율 중요도: 리그 평균 타자에서 출루율과 장타율 중 하나만 올린 타자를 한 자리에 넣는다. 올리는 양은
  .030(point)과, data/의 90명에서 잰 표준편차(sd) 두 가지다.
- 결과: lineup/synthetic/data/slot-importance.csv(균형형), lineup/synthetic/data/slot-type.csv(출루형·균형형·장타형),
  lineup/synthetic/data/slot-pair.csv(두 유형 함께), lineup/synthetic/data/slot-obp-slg.csv(출루율·장타율)"""
import sys
import pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP_SYNTHETIC, ensure
from kbo import ability, league, players
import sitval_engine as sv

TARGETS = [0.630, 0.820, 0.920]          # 리그 평균(약 0.724)에서 대략 -1, +1, +2 표준편차
ON, OUT, HITS = ['bb', '1B', '2B', '3B', 'hr'], ['so', 'go', 'fo'], ['1B', '2B', '3B', 'hr']
ORDER = [str(i) for i in range(9)]
LG = league()


def scale(f):
    on, out = f * sum(LG[c] for c in ON), sum(LG[c] for c in OUT)
    return {c: LG[c] * f if c in ON else LG[c] / out * (1 - on) for c in ON + OUT}


def ops(a):
    tb = a['1B'] + 2 * a['2B'] + 3 * a['3B'] + 4 * a['hr']
    return a['bb'] + sum(a[c] for c in HITS) + tb / (1 - a['bb'])


def fit(target):
    """OPS가 target인 타자의 배수를 이분법으로 찾는다"""
    lo, hi = 0.01, 1 / sum(LG[c] for c in ON) - 1e-6
    for _ in range(60):
        mid = (lo + hi) / 2
        if ops(scale(mid)) < target: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def team(name, slot, batter):
    return {'team': name, 'orders': [ORDER],
            'players': [{'name': n, 'ability': batter if i == slot else LG} for i, n in enumerate(ORDER)]}


factors = [fit(t) for t in TARGETS]
teams = [team('base', 0, LG)] + [team(f'{t}-{s}', s, scale(f)) for t, f in zip(TARGETS, factors) for s in range(9)]
values = [r['values'][0] for r in sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': teams})]
base = values[0]

rows = []
for i, (t, f) in enumerate(zip(TARGETS, factors)):
    v = pd.Series(values[1 + 9 * i:10 + 9 * i])
    delta = v - base
    rank = delta.abs().rank(ascending=False, method='min').astype(int)     # 1 = 가장 많이 변하는 자리
    a = scale(f)
    rows += [{'ops': ops(a), 'factor': f, 'obp': sum(a[c] for c in ON), 'slot': s + 1, 'base': base, 'runs': v[s],
              'delta': delta[s], 'delta_144': 144 * delta[s], 'rank': rank[s]} for s in range(9)]

R = pd.DataFrame(rows).round(4)
R.to_csv(ensure(LINEUP_SYNTHETIC) / 'slot-importance.csv', index=False)
print(f'리그 평균 타자 OPS {ops(LG):.4f}, 9이닝 기대 득점 {base:.4f}')
print(R.to_string(index=False))


# 출루형·장타형
SHIFT = {'onbase': 0.030, 'balanced': 0.0, 'power': -0.030}      # 균형형에서 출루율에 더하고 장타율에서 빼는 값
SHORT, LONG = ['bb', '1B'], ['2B', '3B', 'hr']


def obp(a):
    return sum(a[c] for c in ON)


def shaped(ops_target, on_target):
    """출루율 on_target, OPS ops_target인 타자. 볼넷·1루타는 x배, 장타는 y배(y는 출루율로 정해진다)"""
    def make(x):
        y = (on_target - x * sum(LG[c] for c in SHORT)) / sum(LG[c] for c in LONG)
        on = {c: LG[c] * (x if c in SHORT else y) for c in ON}
        return {**on, **{c: LG[c] / sum(LG[k] for k in OUT) * (1 - on_target) for c in OUT}}
    lo, hi = 0.0, on_target / sum(LG[c] for c in SHORT)        # x가 클수록 장타가 줄어 OPS가 낮아진다
    for _ in range(60):
        mid = (lo + hi) / 2
        if ops(make(mid)) > ops_target: lo = mid
        else: hi = mid
    a = make((lo + hi) / 2)
    assert min(a.values()) >= 0 and abs(ops(a) - ops_target) < 1e-9, (ops_target, on_target)
    return a


kinds = []
for t in sorted([ops(LG), *TARGETS]):
    mid = obp(scale(fit(t)))
    kinds += [(t, kind, shaped(t, mid + d)) for kind, d in SHIFT.items()]
teams = []
for i, (t, kind, a) in enumerate(kinds):
    teams += [team(f'{i}-{s}', s, a) for s in range(9)]
    teams.append({'team': f'{i}-solo', 'orders': [ORDER], 'players': [{'name': n, 'ability': a} for n in ORDER]})
values = [r['values'][0] for r in sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': teams})]

rows = []
for i, (t, kind, a) in enumerate(kinds):
    v = values[10 * i:10 * i + 10]
    delta = pd.Series(v[:9]) - base
    rank = delta.round(10).rank(ascending=False, method='min').astype(int)     # 1 = 기대 득점이 가장 높은 자리
    on = obp(a)
    rows += [{'ops': t, 'type': kind, 'obp': on, 'slg': t - on, **{c: a[c] for c in ON}, 'solo': v[9], 'slot': s + 1,
              'runs': v[s], 'delta': delta[s], 'rank': rank[s]} for s in range(9)]
T = pd.DataFrame(rows).round(4)
T.to_csv(LINEUP_SYNTHETIC / 'slot-type.csv', index=False)
print(T.drop_duplicates(['ops', 'type'])[['ops', 'type', 'obp', 'slg', 'bb', '1B', '2B', '3B', 'hr', 'solo']].to_string(index=False))
W = T.pivot_table(index=['ops', 'slot'], columns='type', values='delta')
W['power-onbase'] = W.power - W.onbase
print(W.round(4).to_string())
print(T.pivot_table(index=['ops', 'type'], columns='slot', values='rank').astype(int).to_string())


# 출루형 1명과 장타형 1명
PAIRS = [(i, j) for i in range(9) for j in range(9) if i != j]          # (출루형 자리, 장타형 자리)
shape = {(t, kind): a for t, kind, a in kinds}
levels = sorted({t for t, _, _ in kinds})
teams = [{'team': f'{t}-{i}-{j}', 'orders': [ORDER],
          'players': [{'name': n, 'ability': shape[t, 'onbase'] if k == i else shape[t, 'power'] if k == j else LG}
                      for k, n in enumerate(ORDER)]} for t in levels for i, j in PAIRS]
values = iter(r['values'][0] for r in sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': teams}))

single = {(round(r['ops'], 4), r['type'], r['slot']): r['runs'] for r in T.to_dict('records')}
rows = []
for t in levels:
    for i, j in PAIRS:
        v = next(values)
        alone = single[round(t, 4), 'onbase', i + 1] + single[round(t, 4), 'power', j + 1] - 2 * base
        rows.append({'ops': t, 'onbase_slot': i + 1, 'power_slot': j + 1, 'gap': (j - i) % 9,
                     'runs': v, 'delta': v - base, 'synergy': v - base - alone})
Q = pd.DataFrame(rows)
Q['rank'] = Q.groupby('ops').runs.rank(ascending=False, method='min').astype(int)
Q.round(4).to_csv(LINEUP_SYNTHETIC / 'slot-pair.csv', index=False)
for t, g in Q.groupby('ops'):
    g = g.sort_values('rank')
    print(f'\n=== OPS {t:.3f}: 최고 {g.delta.max():+.4f} 최저 {g.delta.min():+.4f}')
    print(g.head(8).round(4).to_string(index=False)); print(g.tail(3).round(4).to_string(index=False))
    print('power=4 best:', g[g.power_slot == 4].head(2).round(4).values.tolist())
    print('by gap  synergy', g.groupby('gap').synergy.mean().round(4).to_dict())
    print('by gap  delta', g.groupby('gap').delta.mean().round(4).to_dict())
    print('power slot best delta', g.groupby('power_slot').delta.max().round(4).to_dict())
    print('onbase slot best delta', g.groupby('onbase_slot').delta.max().round(4).to_dict())
    w = g.set_index(['onbase_slot','power_slot']).delta
    print('pairs where onbase earlier wins (i<j):', sum(w[i,j] > w[j,i] for i in range(1,10) for j in range(i+1,10)), '/36')


# 출루율만, 장타율만 올리기
def slg(a):
    return ops(a) - obp(a)


regulars = [ability(r) for _, r in players().iterrows()]
STEPS = {'point': {'obp': 0.030, 'slg': 0.030},
         'sd': {s: float(pd.Series([f(a) for a in regulars]).std(ddof=0)) for s, f in [('obp', obp), ('slg', slg)]}}
kinds = [(step, stat, d, shaped(ops(LG) + d, obp(LG) + (d if stat == 'obp' else 0)))     # OPS = 출루율 + 장타율
         for step, amounts in STEPS.items() for stat, d in amounts.items()]
teams = [team(f'{step}-{stat}-{s}', s, a) for step, stat, _, a in kinds for s in range(9)]
values = [r['values'][0] for r in sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': teams})]

rows = []
for i, (step, stat, d, a) in enumerate(kinds):
    v = pd.Series(values[9 * i:9 * i + 9])
    delta = v - base
    rank = delta.round(10).rank(ascending=False, method='min').astype(int)     # 1 = 가장 많이 느는 자리
    rows += [{'step': step, 'stat': stat, 'amount': d, 'obp': obp(a), 'slg': slg(a), 'slot': s + 1,
              'runs': v[s], 'delta': delta[s], 'rank': rank[s]} for s in range(9)]
B = pd.DataFrame(rows).round(4)
B.to_csv(LINEUP_SYNTHETIC / 'slot-obp-slg.csv', index=False)
print(B.pivot_table(index=['step', 'stat'], columns='slot', values='delta').to_string())
