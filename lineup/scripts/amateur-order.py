"""[타순 실험: 가상 타선] 사회인형 타순. 9이닝 득점 5·10·15점과 타자 사이 OPS 흩어짐 1·2·3배를 조합한 환경에서 최선 타순을 본다.
사용: python lineup/scripts/amateur-order.py [--reuse]
- 무작위 타선(환경마다 N개): OPS를 로그정규분포에서 뽑는다. 로그의 표준편차는 KBO 2025 구단별 타석 상위 9명의
  변동계수(0.092 / 0.753)의 k배에 맞춘다. 타선마다 평균을 조정해, 뽑은 순서의 9이닝 기대 득점을 목표에 맞춘다.
  - balanced: 리그 평균 타자의 볼넷·안타를 같은 배수로 바꾼 타자다.
  - mix(1배만): 같은 OPS에서 출루율을 N(0, 0.027^2)만큼 옮긴다(slot-rank.py의 mix1).
  - 같은 난수를 모든 환경에 쓴다.
- 최선 타순과 팀 1위 타자를 자리마다 고정한 타순은 analysis/sitval/lineup-amateur.mjs의 언덕 오르기로 찾는다.
  환경마다 타선 1개는 9! 전수 계산(lineup-innings.mjs)과 대조한다.
- 에이스 타선: 나머지가 같은 타자일 때 에이스(z = +2) 1명·2명, 약한 타자(z = -2) 1명의 모든 자리를 계산한다(전수).
  ace_obp·ace_slg는 같은 OPS에서 에이스의 출루율을 +0.054·-0.054 옮긴 타자다.
- 6코어에서 2~3시간 걸린다. 탐색 결과는 work/lineup-amateur/에 남기고, --reuse는 그것을 다시 쓴다.
- 결과: lineup/synthetic/data/amateur-{env,slot,ace,check}.csv"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP_SYNTHETIC, WORK, ensure
from kbo import league
import sitval_engine as sv

N = 1000
CHUNK = 50               # 한 파일의 타선 수. 바꾸면 탐색의 출발점이 달라진다
SEED = 20261231
CV = 0.092 / 0.753
RATIO_SD = 0.027
TARGETS = [5, 10, 15]
ENVS = [(t, k, 'balanced') for t in TARGETS for k in [1, 2, 3]] + [(t, 1, 'mix') for t in TARGETS]
REUSE = '--reuse' in sys.argv
DIR = ensure(WORK / 'lineup-amateur')
KEYS = ['target', 'spread', 'composition']


def sigma(k):
    return float(np.sqrt(np.log(1 + (k * CV) ** 2)))


def node(name, lineups):
    fi, fo = DIR / f'{name}.json', DIR / f'{name}.out'
    if not (REUSE and fo.exists()):
        fi.write_text(json.dumps({'runner': sv.DEFAULT_RUNNER, 'league': league(), 'seed': SEED, 'lineups': lineups}))
        subprocess.check_call(['node', str(sv.SITVAL / 'lineup-amateur.mjs'), str(fi), str(fo)])
    return json.loads(fo.read_text())


rng = np.random.default_rng(SEED)
Z, ZZ = rng.standard_normal((N, 9)), rng.standard_normal((N, 9))
sv.install()

# 1) 에이스 타선
specs, meta = [], []
for t in TARGETS:
    for k in [1, 2, 3]:
        for kind, who, z, shift in [('ace', [4], 2, 0), ('ace_obp', [4], 2, 0.054), ('ace_slg', [4], 2, -0.054),
                                    ('two_aces', [3, 4], 2, 0), ('weak', [4], -2, 0)]:
            others = [i for i in range(9) if i not in who]
            places = list(combinations(range(9), len(who)))
            orders = []
            for place in places:
                a, b = iter(who), iter(others)
                orders.append([next(a) if s in place else next(b) for s in range(9)])
            specs.append({'id': len(specs), 'target': t, 's': sigma(k), 'z': [z if i in who else 0 for i in range(9)],
                          'shift': [shift if i in who else 0 for i in range(9)], 'orders': orders})
            meta.append((t, k, kind, who[0], places))
rows = []
for r, (t, k, kind, who, places) in zip(node('ace', specs), meta):
    best = max(r['values'])
    rows += [{'target': t, 'spread': k, 'kind': kind, 'slot': p[0] + 1, 'slot2': p[1] + 1 if len(p) > 1 else np.nan,
              'player_ops': r['ops'][who], 'player_obp': r['obp'][who], 'other_ops': r['ops'][0], 'runs': v, 'loss': best - v}
             for p, v in zip(places, r['values'])]
ACE = pd.DataFrame(rows)
ACE.round(4).to_csv(ensure(LINEUP_SYNTHETIC) / 'amateur-ace.csv', index=False)
print('에이스 타선 완료', flush=True)

# 2) 무작위 타선
jobs = []
for t, k, comp in ENVS:
    for c in range(0, N, CHUNK):
        jobs.append(((t, k, comp), f'{comp}-{t}-{k}-{c}', [
            {'id': i, 'target': t, 's': sigma(k), 'z': Z[i].tolist(),
             'shift': (RATIO_SD * ZZ[i]).tolist() if comp == 'mix' else None} for i in range(c, c + CHUNK)]))
done = 0


def run(job):
    global done
    out = node(job[1], job[2])
    done += 1
    print(f'{done}/{len(jobs)}', flush=True)
    return job[0], out


res = {e: [] for e in ENVS}
with ThreadPoolExecutor(6) as ex:
    for env, out in ex.map(run, jobs):
        res[env] += out

envrows, slots = [], []
for env, R in res.items():
    R.sort(key=lambda r: r['id'])
    top_at, last_at, rank, loss = np.zeros((N, 9)), np.zeros((N, 9)), np.zeros((N, 9)), np.zeros((N, 9))
    for i, r in enumerate(R):
        order = r['best']['order']
        rk = (-np.asarray(r['solo'])).argsort().argsort() + 1
        rank[i] = rk[order]
        top_at[i], last_at[i] = rank[i] == 1, rank[i] == 9
        loss[i] = [r['best']['value'] - f['value'] for f in r['fixed']]
    key = dict(zip(KEYS, env))
    ops = np.array([r['ops'] for r in R])
    envrows.append({**key, 'n': N, 'best_runs': np.mean([r['best']['value'] for r in R]), 'team_ops': ops.mean(),
                    'top_ops': np.mean([r['ops'][r['top']] for r in R]), 'top_obp': np.mean([r['obp'][r['top']] for r in R]),
                    'weak_ops': ops.min(axis=1).mean(), 'max_obp': max(max(r['obp']) for r in R)})
    slots += [{**key, 'slot': s + 1, 'mean_rank': rank[:, s].mean(), 'p_top': top_at[:, s].mean(), 'p_last': last_at[:, s].mean(),
               'top_loss': loss[:, s].mean(), 'top_loss_p90': np.quantile(loss[:, s], 0.9)} for s in range(9)]
pd.DataFrame(envrows).round(4).to_csv(LINEUP_SYNTHETIC / 'amateur-env.csv', index=False)
S = pd.DataFrame(slots)
S.round(4).to_csv(LINEUP_SYNTHETIC / 'amateur-slot.csv', index=False)

# 3) 전수 대조: 환경마다 첫 타선
def exact(env):
    r = res[env][0]
    x = sv.node('lineup-innings.mjs', {'runner': sv.DEFAULT_RUNNER, 'players': [{'ability': a} for a in r['abilities']]})
    value, fixed = x['best'][-1]['value'], x['fixed'][-1][r['top']]
    return {**dict(zip(KEYS, env)), 'search': r['best']['value'], 'exhaustive': value, 'diff': value - r['best']['value'],
            'fixed_diff_max': max(fixed[s] - r['fixed'][s]['value'] for s in range(9))}


with ThreadPoolExecutor(6) as ex:
    C = pd.DataFrame(list(ex.map(exact, ENVS)))
C.round(5).to_csv(LINEUP_SYNTHETIC / 'amateur-check.csv', index=False)

pd.set_option('display.width', 200)
print(pd.DataFrame(envrows).round(3).to_string(index=False))
for c in ['p_top', 'top_loss', 'mean_rank', 'p_last']:
    print(c, S.pivot_table(index=KEYS, columns='slot', values=c).round(3).to_string())
print(C.round(5).to_string(index=False))
