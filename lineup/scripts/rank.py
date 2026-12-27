"""[타순 실험] 최선·최악 타순의 각 자리에 선수의 팀 내 생산성 순위를 붙이고, 10개 구단의 타순 자리별 평균 순위를 낸다.
사용: python lineup/scripts/rank.py (먼저 lineup/scripts/extremes.py)
- 생산성: 그 선수 9명으로만 짠 타선의 9이닝 기대 득점(선수 실력). 주루는 타순 실험과 같은 sit-val 기본값이다.
  순위는 팀 9명 안에서 높은 순서로 1~9위다.
- 결과: lineup/extremes/data/kbo-2025-lineup-rank.csv(구단·타순 자리별 선수와 순위), lineup/extremes/data/kbo-2025-player-solo-default.csv(선수 실력)"""
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, DISPERSION, EXTREMES
import sitval_engine as sv

KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo']
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv')
solo = pd.DataFrame(sv.node('player-solo.mjs', {'runner': sv.DEFAULT_RUNNER, 'players': [
    {'team': r.team, 'name': r['name'], 'ability': {k: r[k] / r.pa_model for k in KEYS}} for _, r in P.iterrows()]}))
solo['rank'] = solo.groupby('team').solo.rank(ascending=False, method='min').astype(int)
solo.round(4).to_csv(EXTREMES / 'kbo-2025-player-solo-default.csv', index=False)

old = pd.read_csv(DISPERSION / 'kbo-2025-player-solo-re.csv')  # 리그 공통 주루로 계산한 선수 실력
old['rank_common'] = old.groupby('team').solo.rank(ascending=False, method='min').astype(int)
m = solo.merge(old[['team', 'name', 'rank_common']], on=['team', 'name'])
print('리그 공통 주루와 순위가 다른 선수:', len(m[m['rank'] != m.rank_common]))

rank = {(r.team, r['name']): r['rank'] for _, r in solo.iterrows()}
E = pd.read_csv(EXTREMES / 'kbo-2025-lineup-extremes.csv')
rows = []
for _, e in E.iterrows():
    for kind in ['best', 'worst']:
        for slot, name in enumerate(e[f'{kind}_order'].split(' / '), 1):
            rows.append(dict(team=e.team, kind=kind, slot=slot, name=name, rank=rank[(e.team, name)]))
R = pd.DataFrame(rows)
R.to_csv(EXTREMES / 'kbo-2025-lineup-rank.csv', index=False)

for t, g in R.groupby('team', sort=False):
    print(f'- {t}')
    for kind, label in [('best', '최선'), ('worst', '최악')]:
        print(f'  - {label}: ' + ' / '.join(f'{r["name"]}({r["rank"]})' for _, r in g[g.kind == kind].iterrows()))

A = R.pivot_table(index='slot', columns='kind', values='rank', aggfunc=['mean', 'min', 'max'])
print('\n| 타순 | 최선: 평균 순위 | 최선: 범위 | 최악: 평균 순위 | 최악: 범위 |')
print('| --- | --- | --- | --- | --- |')
for s, r in A.iterrows():
    print(f"| {s}번 | {r[('mean', 'best')]:.1f} | {r[('min', 'best')]:.0f}\\~{r[('max', 'best')]:.0f} "
          f"| {r[('mean', 'worst')]:.1f} | {r[('min', 'worst')]:.0f}\\~{r[('max', 'worst')]:.0f} |")
