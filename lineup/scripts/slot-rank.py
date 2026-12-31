"""[타순 실험: 가상 타선] 타순 자리의 평균 순위. 타자 9명을 뽑아 최선·최악 타순을 찾는 일을 N번 되풀이해,
자리마다 선 타자의 타선 내 순위(1 = 가장 잘 치는 타자)를 평균한다. 사용: python lineup/scripts/slot-rank.py [--reuse]
- 표본 ops(OPS만 다른 타자): OPS를 로그정규분포(평균 0.753, 표준편차 0.092, KBO 2025 구단별 타석 상위 9명의 값)에서 뽑는다.
  타석 결과 구성은 리그 평균 타자의 볼넷·안타를 같은 배수로 늘리거나 줄인 것이다(균형형).
- 표본 mix0.5, mix1, mix2(출루율·장타율 비율이 다른 타자): 표본 ops와 같은 OPS를 쓰고, 타자마다 OPS는 그대로 둔 채
  출루율을 균형형에서 정규분포 N(0, (k × 0.027)^2)만큼 옮긴다(장타율은 그만큼 반대로). k는 0.5, 1, 2이고
  0.027은 data/의 90명이 같은 OPS의 균형형에서 벗어난 출루율의 표준편차다. OPS와는 독립으로 뽑는다.
- 표본 players(실제 선수): data/의 90명에서 겹치지 않게 9명을 뽑는다.
- 순위(rank_by)는 두 가지다. ops는 OPS 순, solo는 그 타자 9명 타선의 9이닝 기대 득점 순이다.
- 최선·최악 타순은 전수 계산이 아니라 analysis/sitval/lineup-search.mjs의 언덕 오르기로 찾는다.
  먼저 10개 구단에 적용해 전수 결과(lineup/scripts/extremes.py)와 대조한다.
- 6코어에서 3시간쯤 걸린다. 순열 탐색 결과는 work/lineup-synthetic/에 남기고, --reuse는 그것을 다시 쓴다.
- 결과: lineup/synthetic/data/slot-rank.csv(자리별 평균 순위), lineup/synthetic/data/slot-rank-check.csv(전수 결과와의 대조)"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP, LINEUP_SYNTHETIC, WORK, ensure
from kbo import ability, league, players
import sitval_engine as sv

N = 5000                 # 표본마다 뽑는 타선 수
CHUNKS = 6               # 나눠 돌리는 파일 수. 바꾸면 탐색의 출발점이 달라진다
SEED = 20261231
MEAN, SD = 0.753, 0.092
RATIO_SD = 0.027          # 같은 OPS의 균형형에서 벗어난 출루율의 표준편차(KBO 2025 90명)
MIX = {'mix0.5': 0.5, 'mix1': 1.0, 'mix2': 2.0}
SHORT, LONG = ['bb', '1B'], ['2B', '3B', 'hr']
ON, OUT, HITS = ['bb', '1B', '2B', '3B', 'hr'], ['so', 'go', 'fo'], ['1B', '2B', '3B', 'hr']
LG = league()
REUSE = '--reuse' in sys.argv
DIR = ensure(WORK / 'lineup-synthetic')


def scale(f):
    on, out = f * sum(LG[c] for c in ON), sum(LG[c] for c in OUT)
    return {c: LG[c] * f if c in ON else LG[c] / out * (1 - on) for c in ON + OUT}


def obp(a):
    return sum(a[c] for c in ON)


def slg(a):
    return (a['1B'] + 2 * a['2B'] + 3 * a['3B'] + 4 * a['hr']) / (1 - a['bb'])


def ops(a):
    return a['bb'] + sum(a[c] for c in HITS) + slg(a)          # 더하는 순서가 바뀌면 이분법의 끝자리가 달라진다


def fit(target):
    """OPS가 target인 균형형 타자"""
    lo, hi = 0.01, 1 / sum(LG[c] for c in ON) - 1e-6
    for _ in range(50):
        mid = (lo + hi) / 2
        if ops(scale(mid)) < target: lo = mid
        else: hi = mid
    return scale(lo)


def shaped(ops_target, on_target):
    """출루율 on_target, OPS ops_target인 타자. 볼넷·1루타는 x배, 2루타·3루타·홈런은 y배. 만들 수 없으면 None"""
    def make(x):
        y = (on_target - x * sum(LG[c] for c in SHORT)) / sum(LG[c] for c in LONG)
        on = {c: LG[c] * (x if c in SHORT else y) for c in ON}
        return {**on, **{c: LG[c] / sum(LG[k] for k in OUT) * (1 - on_target) for c in OUT}}
    lo, hi = 0.0, on_target / sum(LG[c] for c in SHORT)        # x가 클수록 장타가 줄어 OPS가 낮아진다
    if not ops(make(hi)) <= ops_target <= ops(make(lo)):
        return None
    for _ in range(50):
        mid = (lo + hi) / 2
        if ops(make(mid)) > ops_target: lo = mid
        else: hi = mid
    return make(lo)


def mixed(target, k, z):
    """z(표준정규)만큼 비율을 옮긴 타자. 그 OPS에서 만들 수 없는 비율이면 z를 다시 뽑는다"""
    base_on = obp(fit(target))
    while True:
        a = shaped(target, base_on + k * RATIO_SD * z)
        if a is not None:
            return a
        z = redraw.standard_normal()


def solos(abilities):
    """타자마다 그 타자 9명 타선의 9이닝 기대 득점"""
    out = sv.node('player-solo.mjs', {'runner': sv.DEFAULT_RUNNER, 'players': [
        {'team': 't', 'name': str(i), 'ability': a} for i, a in enumerate(abilities)]})
    return np.array([s['solo'] for s in out])


def search(name, teams):
    """teams를 CHUNKS개 파일로 나눠 언덕 오르기를 돌리고, 타선 번호 순의 결과를 돌려준다"""
    files = [(DIR / f'{name}{c}.json', DIR / f'{name}{c}.out') for c in range(CHUNKS)]
    for c, (fi, fo) in enumerate(files):
        fi.write_text(json.dumps({'runner': sv.DEFAULT_RUNNER, 'teams': teams[c::CHUNKS]}))
    sv.install()
    with ThreadPoolExecutor(CHUNKS) as ex:
        list(ex.map(lambda f: None if REUSE and f[1].exists() else
                    subprocess.check_call(['node', str(sv.SITVAL / 'lineup-search.mjs'), *map(str, f)]), files))
    out = [None] * len(teams)
    for c, (_, fo) in enumerate(files):
        out[c::CHUNKS] = json.loads(fo.read_text())
    return out


def team(i, abilities):
    return {'team': i, 'players': [{'name': str(k), 'ability': a} for k, a in enumerate(abilities)]}


P = players()

# 1) 10개 구단 전수 결과와 대조
real = [(t, list(g['name']), [ability(r) for _, r in g.iterrows()]) for t, g in P.groupby('team', sort=False)]
E = pd.read_csv(LINEUP / 'kbo-2025-lineup-extremes.csv').set_index('team')
check = []
for (t, names, _), r in zip(real, search('real', [team(t, a) for t, _, a in real])):
    for kind in ['best', 'worst']:
        order = ' / '.join(names[i] for i in r[kind]['order'])
        check.append({'team': t, 'kind': kind, 'search': r[kind]['value'], 'exhaustive': E.loc[t, kind],
                      'diff': r[kind]['value'] - E.loc[t, kind], 'same_order': order == E.loc[t, f'{kind}_order'],
                      'evals': r[kind]['evals']})
C = pd.DataFrame(check).round(4)
C.to_csv(ensure(LINEUP_SYNTHETIC) / 'slot-rank-check.csv', index=False)
print(f'전수 결과와 같은 타순 {C.same_order.sum()} / {len(C)}, 값 차이 최대 {C["diff"].abs().max():.4f}')

# 2) 표본 타선
abil = [ability(r) for _, r in P.iterrows()]
solo = solos(abil)
real_ops = np.array([ops(a) for a in abil])
rng = np.random.default_rng(SEED)
s2 = np.log(1 + (SD / MEAN) ** 2)
drawn = [rng.lognormal(np.log(MEAN) - s2 / 2, np.sqrt(s2), 9) for _ in range(N)]
picked = [rng.choice(len(abil), 9, replace=False) for _ in range(N)]
ratio = np.random.default_rng(SEED + 1).standard_normal((N, 9))     # mix 표본끼리 같은 값을 배수만 바꿔 쓴다
redraw = np.random.default_rng(SEED + 2)

# 표본: 타선마다 (타자 9명, {순위 기준: 실력값})
samples = {'ops': [([fit(v) for v in x], {'ops': x}) for x in drawn]}
for name, k in MIX.items():
    samples[name] = [([mixed(v, k, z) for v, z in zip(x, zz)], {'ops': x}) for x, zz in zip(drawn, ratio)]
samples['players'] = [([abil[i] for i in idx], {'ops': real_ops[idx], 'solo': solo[idx]}) for idx in picked]
for name, S in samples.items():
    if name == 'players':
        continue
    sv_all = solos([a for lineup, _ in S for a in lineup]).reshape(N, 9)
    for (_, skill), v in zip(S, sv_all):
        skill['solo'] = v

FILES = {'ops': 'A', 'players': 'B', 'mix0.5': 'C', 'mix1': 'D', 'mix2': 'E'}
rows = []
for name, S in samples.items():
    res = search(FILES[name], [team(i, a) for i, (a, _) in enumerate(S)])
    print(f'{name} 완료', flush=True)
    gap = np.mean([r['best']['value'] - r['worst']['value'] for r in res])
    for rank_by in ['ops', 'solo']:
        for kind in ['best', 'worst']:
            rank, on, sl = np.zeros((N, 9)), np.zeros((N, 9)), np.zeros((N, 9))
            for i, r in enumerate(res):
                a, skill = S[i]
                order = r[kind]['order']
                rank[i] = ((-np.asarray(skill[rank_by])).argsort().argsort() + 1)[order]
                on[i] = [obp(a[k]) for k in order]
                sl[i] = [slg(a[k]) for k in order]
            rows += [{'sample': name, 'rank_by': rank_by, 'kind': kind, 'slot': s + 1, 'mean_rank': rank[:, s].mean(),
                      'ci95': 1.96 * rank[:, s].std() / np.sqrt(N), 'p_first': (rank[:, s] == 1).mean(),
                      'p_last': (rank[:, s] == 9).mean(), 'obp': on[:, s].mean(), 'slg': sl[:, s].mean(),
                      'n': N, 'best_worst': gap} for s in range(9)]
R = pd.DataFrame(rows).round(4)
R.to_csv(LINEUP_SYNTHETIC / 'slot-rank.csv', index=False)
print(R[R.kind == 'best'].pivot_table(index=['rank_by', 'sample'], columns='slot', values='mean_rank').round(2).to_string())
