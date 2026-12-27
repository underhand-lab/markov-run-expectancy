"""[타순 실험: 득점 분포] KBO 2025 10개 구단마다 타순 362,880가지의 9이닝 기대 득점을 모두 남겨,
타석수순이 전체 분포의 어디에 있는지와 상·하위 타순에서 선수가 서는 자리를 구한다.
사용: python lineup/scripts/distribution.py  (다른 작업이 없는 6코어에서 5~10분, 바쁘면 20분 안팎. --reuse를 주면 저장해 둔 전수 계산 값을 다시 쓴다)
- 선수·능력·주루: lineup/scripts/extremes.py와 같다(타석 상위 9명, sit-val 기본 주루).
- 비교 타순: 타석수순(pa), 출장 경기가 많은 순서인 경기수순(games), OPS·OBP·SLG 내림차순(ops, obp, slg), 최선·최악(best, worst), 전체 평균(mean). 동률은 선수 ID 오름차순이다.
  - 선수 표의 obp·slg는 셋째 자리에서 반올림한 값이라 정렬에는 타석 결과 수로 다시 계산한 값을 쓴다.
  - 타수는 표에 없어서 반올림한 타율·장타율과 모두 맞는 희생플라이 수를 찾아 구한다. 후보가 여럿이면 가운데 값을 쓰되,
    어느 후보를 써도 정렬이 같은지 확인하고 다르면 멈춘다.
- 분위수는 오름차순 ceil(pN)번째 값이고, 값의 차이가 1e-9점 이하이면 동률로 본다.
- 결과(lineup/2025/data/)
  - lineup-benchmarks.csv, lineup-distribution.csv, lineup-slots.csv, lineup-histogram.csv(손실), lineup-density.csv(기대 득점과 정규분포), run-manifest.json
  - 순열별 값 전체는 커서 저장소에 넣지 않고 work/lineup-distribution/lineup-runs.parquet에 둔다(해시는 run-manifest.json)."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from itertools import permutations
from math import ceil, erf, floor, sqrt
import hashlib
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, ensure, LINEUP, REPO, WORK
import sitval_engine as sv

KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo']
SCENARIO = 'default-runner'
TOL = 1e-9
DELTAS = [0.005, 0.010, 0.020, 0.050]
QUANTILES = [1, 5, 10, 50, 90, 95, 99]
BIN = 0.002
PLAYERS = DATA / 'kbo-2025-lineup-players.csv'
RAW = ensure(WORK / 'lineup-distribution')
PARQUET = RAW / 'lineup-runs.parquet'
PERMS = np.array(list(permutations(range(9))), dtype=np.int8)   # 행 = 타순, 열 = 1~9번, 값 = 타석수순 번호
N = len(PERMS)
TOP = ceil(0.01 * N)

# ---------------------------------------------------------------- 선수와 정렬 기준
P = pd.read_csv(PLAYERS).sort_values(['team', 'PA', 'player_id'], ascending=[True, False, True]).reset_index(drop=True)
hits = P['1B'] + P['2B'] + P['3B'] + P.hr
bases = P['1B'] + 2 * P['2B'] + 3 * P['3B'] + 4 * P.hr
P['obp_x'] = (P.bb + hits) / P.pa_model
ranges = []
for i, r in P.iterrows():
    ab = [r.pa_model - r.bb - sf for sf in range(30)]
    ok = [bases[i] / a for a in ab if abs(hits[i] / a - r.avg) <= 5.01e-4 and abs(bases[i] / a - r.slg) <= 5.01e-4]
    assert ok, f'{r["name"]}: 타율·장타율과 맞는 타수가 없다'
    ranges.append((min(ok), max(ok)))
P['slg_lo'], P['slg_hi'] = zip(*ranges)
P['slg_x'] = (P.slg_lo + P.slg_hi) / 2
P['ops_x'] = P.obp_x + P.slg_x
teams = {t: g.reset_index(drop=True) for t, g in P.groupby('team', sort=True)}
for t, g in teams.items():
    assert len(g) == 9
    for lo, hi in [(g.slg_lo, g.slg_hi), (g.obp_x + g.slg_lo, g.obp_x + g.slg_hi)]:
        o = np.argsort(-lo.to_numpy(), kind='stable')
        assert all(lo[a] > hi[b] for a, b in zip(o, o[1:])), f'{t}: 희생플라이 추정에 따라 정렬이 달라진다'


def players(g):
    return [{'name': r['name'], 'ability': {k: r[k] / r.pa_model for k in KEYS}} for _, r in g.iterrows()]


# ---------------------------------------------------------------- 전수 계산
def compute(job):
    name, pl = job
    f = RAW / f'{name}.f64'
    if not ('--reuse' in sys.argv and f.exists()):
        sv.node('lineup-all.mjs', {'runner': sv.DEFAULT_RUNNER, 'players': pl, 'out': str(f)})
        print(f'{name} 완료', flush=True)
    v = np.fromfile(f, dtype='<f8')
    assert len(v) == N and np.isfinite(v).all()
    return v


sv.install()
clone = {k: float(P[k].sum() / P.pa_model.sum()) for k in KEYS}     # 대조: 90명 평균 타자 아홉 명
jobs = [(t, players(g)) for t, g in teams.items()] + [('control', [{'name': str(i), 'ability': clone} for i in range(9)])]
with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
    V = dict(zip([j[0] for j in jobs], ex.map(compute, jobs)))
control = V.pop('control')

# ---------------------------------------------------------------- 요약
rank_of = {tuple(p): i for i, p in enumerate(PERMS.tolist())}
bench, dist, slots, hist, dens, cross = [], [], [], [], [], []
checks = {}
for t, g in teams.items():
    v = V[t]
    s = np.sort(v)
    lo, hi, mean = s[0], s[-1], v.mean()
    ids, names = g.player_id.to_numpy(), g['name'].to_numpy()

    def place(x):
        below, tied = int((v < x - TOL).sum()), int((np.abs(v - x) <= TOL).sum())
        return dict(re9=x, loss=hi - x, loss_season=(hi - x) * 144, gain_vs_mean=x - mean,
                    percentile=100 * (below + 0.5 * tied) / N, range_position=100 * (x - lo) / (hi - lo) if hi - lo > TOL else np.nan)

    rules = {'pa': [list(range(9))], 'games': [g.sort_values(['G', 'player_id'], ascending=[False, True]).index.tolist()]}
    for c in ['ops', 'obp', 'slg']:
        rules[c] = [g.sort_values([f'{c}_x', 'player_id'], ascending=[False, True]).index.tolist()]
    best, worst = np.flatnonzero(v >= hi - TOL), np.flatnonzero(v <= lo + TOL)
    rules['best'], rules['worst'] = PERMS[best].tolist(), PERMS[worst].tolist()
    for rule, orders in rules.items():
        for o in orders:
            bench.append(dict(team=t, scenario=SCENARIO, rule=rule, **place(v[rank_of[tuple(o)]]),
                              order=' / '.join(names[o]), order_ids=' / '.join(map(str, ids[o]))))
    bench.append(dict(team=t, scenario=SCENARIO, rule='mean', **place(mean), order='', order_ids=''))
    cross.append({'team': t, 'players': players(g), 'orders': [o for os_ in rules.values() for o in os_]})

    # 상·하위 1%(경계 동률 포함)와 최선에서 0.010점 이내
    groups = {'top1': v >= s[N - TOP] - TOL, 'bottom1': v <= s[TOP - 1] + TOL, 'within010': hi - v <= 0.010 + TOL}
    q = {f'p{p}': s[ceil(p * N / 100) - 1] for p in QUANTILES}
    near = {f'near_{d:.3f}'.replace('0.', ''): int((hi - v <= d + TOL).sum()) for d in DELTAS}
    dist.append(dict(team=t, scenario=SCENARIO, n=N, mean=mean, sd=v.std(), skew=((v - mean) ** 3).mean() / v.std() ** 3, kurtosis_excess=((v - mean) ** 4).mean() / v.std() ** 4 - 3, min=lo, **q, max=hi, range=hi - lo, mid80=q['p90'] - q['p10'],
                     loss_pa=hi - v[0], loss_games=hi - v[rank_of[tuple(rules['games'][0])]], loss_ops=hi - v[rank_of[tuple(rules['ops'][0])]], loss_mean=hi - mean,
                     n_best=len(best), n_worst=len(worst), n_top1=int(groups['top1'].sum()), n_bottom1=int(groups['bottom1'].sum()),
                     n_overlap=int((groups['top1'] & groups['bottom1']).sum()), **near))
    assert list(near.values()) == sorted(near.values())

    fixed = np.array([[hi - v[PERMS[:, j] == i].max() for j in range(9)] for i in range(9)])
    assert (fixed >= 0).all()
    for name, m in groups.items():
        share = np.array([[(PERMS[m, j] == i).mean() for j in range(9)] for i in range(9)])
        assert np.allclose(share.sum(0), 1) and np.allclose(share.sum(1), 1)
        for i in range(9):
            for j in range(9):
                slots.append(dict(team=t, scenario=SCENARIO, group=name, n=int(m.sum()), player_id=ids[i], name=names[i], pa_rank=i + 1,
                                  slot=j + 1, share=share[i, j], fixed_slot_loss=fixed[i, j]))

    # 기대 득점 0.002점 구간별 비율과, 평균·표준편차가 같은 정규분포에서의 비율(정규분포는 양쪽 표준편차 4배까지)
    sd = v.std()
    k0, k1 = floor(min(lo, mean - 4 * sd) / BIN), floor(max(hi, mean + 4 * sd) / BIN)
    cnt = np.bincount(np.floor(v / BIN).astype(int) - k0, minlength=k1 - k0 + 1)
    cdf = lambda x: 0.5 * (1 + erf((x - mean) / sd / sqrt(2)))
    for k, c in zip(range(k0, k1 + 1), cnt):
        dens.append(dict(team=t, scenario=SCENARIO, re9=(k + 0.5) * BIN, z=((k + 0.5) * BIN - mean) / sd, share=100 * c / N,
                         normal=100 * (cdf((k + 1) * BIN) - cdf(k * BIN))))
    assert cnt.sum() == N

    # 0.002점 구간 [왼쪽 초과, 오른쪽 이하]. 최선(손실 0)은 첫 구간에 넣는다.
    b = np.maximum(np.ceil((hi - v - TOL) / BIN).astype(int) - 1, 0)
    cnt = np.bincount(b)
    cum = np.cumsum(cnt)
    for k, c in enumerate(cnt):
        hist.append(dict(team=t, scenario=SCENARIO, loss_lo=k * BIN, loss_hi=(k + 1) * BIN, count=int(c), share=100 * c / N, cum_share=100 * cum[k] / N))
    assert cum[4] == near['near_010'] and cum[-1] == N

B, D, S, H, G = map(pd.DataFrame, (bench, dist, slots, hist, dens))
B.round(6).to_csv(LINEUP / 'lineup-benchmarks.csv', index=False)
D.round(6).to_csv(LINEUP / 'lineup-distribution.csv', index=False)
S.round(6).to_csv(LINEUP / 'lineup-slots.csv', index=False)
H.round(6).to_csv(LINEUP / 'lineup-histogram.csv', index=False)
G.round(6).to_csv(LINEUP / 'lineup-density.csv', index=False)

# ---------------------------------------------------------------- 순열별 값
R = pd.concat([pd.DataFrame({'team': t, 'scenario': SCENARIO, **{f'batter_{j + 1}': g.player_id.to_numpy()[PERMS[:, j]] for j in range(9)},
                             're9': V[t]}) for t, g in teams.items()], ignore_index=True)
R[['team', 'scenario']] = R[['team', 'scenario']].astype('category')
R.to_parquet(PARQUET, index=False, compression='zstd')

# ---------------------------------------------------------------- 검증
R = pd.read_parquet(PARQUET)          # 저장한 파일을 다시 읽어 확인한다
cols = [f'batter_{j}' for j in range(1, 10)]
for t, r in R.groupby('team', observed=True):
    assert len(r) == N and not r.duplicated(cols).any()
    for c in cols:
        assert (r[c].value_counts() == 40320).all() and r[c].nunique() == 9
    assert (r[cols].nunique(axis=1) == 9).all()
checks['permutations'] = '구단마다 고유 순열 362,880개, 선수·자리마다 40,320번'
E0 = pd.read_csv(LINEUP / 'kbo-2025-lineup-extremes.csv').set_index('team')
for rule, col in [('best', 'best'), ('worst', 'worst'), ('pa', 'base')]:
    b = B[B.rule == rule]
    checks[f'extremes_{rule}_max_abs_diff'] = float(max(abs(r.re9 - E0.loc[r.team, col]) for r in b.itertuples()))
    assert checks[f'extremes_{rule}_max_abs_diff'] <= 5.1e-5
    if col != 'base':
        assert all(E0.loc[t, f'{col}_order'] in set(x.order) for t, x in b.groupby('team')), f'{rule}: 공개표의 타순과 다르다'
checks['control_spread'] = float(np.ptp(control))
x = sv.node('lineup-cross.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': cross})
checks['engine_max_abs_error'] = float(max(abs(a - b) for r in x for a, b in zip(r['sweep'], r['solve'])))
assert checks['control_spread'] <= TOL and checks['engine_max_abs_error'] <= TOL, checks

sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
lock = json.loads((sv.SITVAL / 'package-lock.json').read_text())['packages']['node_modules/@underhand-lab/sit-val-core']
(LINEUP / 'run-manifest.json').write_text(json.dumps({
    'created_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
    'command': ' '.join(['python', 'lineup/scripts/distribution.py', *sys.argv[1:]]),
    'engine': {'name': '@underhand-lab/sit-val-core', 'version': lock['version'], 'integrity': lock.get('integrity')},
    'environment': {'python': platform.python_version(), 'numpy': np.__version__, 'pandas': pd.__version__,
                    'node': subprocess.check_output(['node', '--version'], text=True).strip()},
    'inputs_sha256': {str(f.relative_to(REPO)): sha(f) for f in [PLAYERS, LINEUP / 'kbo-2025-lineup-extremes.csv']},
    'outputs_sha256': {**{f.name: sha(f) for f in sorted(LINEUP.glob('lineup-*.csv')) if f.name != 'lineup-stability.csv'}, PARQUET.name: sha(PARQUET)},
    'settings': {'scenario': SCENARIO, 'runner': sv.DEFAULT_RUNNER, 'innings': 9, 'permutations_per_team': N, 'tolerance': TOL, 'deltas': DELTAS,
                 'quantile_rule': '오름차순 ceil(pN)번째 값', 'histogram_bin': BIN, 'top_n': TOP},
    'ordering': {'pa': 'PA 내림차순', 'games': 'G(출장 경기) 내림차순', 'ops_obp_slg': '타석 결과 수로 다시 계산한 값 내림차순', 'ties': '선수 ID 오름차순'},
    'checks': checks}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# ---------------------------------------------------------------- 출력
pd.set_option('display.width', 250, 'display.max_columns', 40)
print(json.dumps(checks, ensure_ascii=False, indent=1))
print(D.round(4).to_string(index=False))
print(B.drop(columns=['order_ids', 'scenario']).round(4).to_string(index=False))
