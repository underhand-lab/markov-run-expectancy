"""[불확실성과 민감도] 번트 실험과 타순 실험의 신뢰구간, 민감도, 표본 수, 비교 횟수를 계산한다.
사용: python uncertainty.py  (몇 분 걸린다. 난수 시드가 고정되어 같은 입력이면 같은 결과)

1. 번트 손익의 신뢰구간: 번트 결과 분포(MLB 2015~2026 번트 3,671개)를 다항 분포로 다시 뽑는다(5,000번).
   '실제 분포' 손익은 결과 비율에 대해 선형이므로, 결과 10가지마다 엔진을 한 번씩 돌려 두고 비율만 바꿔 다시 계산한다.
   → bunt/uncertainty/data/uncertainty-bunt.csv(환경·단계별 기대 득점·득점 확률 변화의 95% 구간), bunt/uncertainty/data/uncertainty-bunt-breakeven.csv(손익이 바뀌는 OPS의 95% 구간)
2. 번트 민감도: 주루(sit-val 기본값 / KBO 2025 리그 공통), KBO 인플레이 아웃의 땅볼 비중(40·50·60%)을 바꿔 손익이 바뀌는 OPS를 다시 구한다.
   → bunt/uncertainty/data/sensitivity-bunt.csv
3. 타순 차이의 신뢰구간: 선수마다 2025 타석 수만큼 타석 결과를 다항 분포로 다시 뽑아(구단마다 500번), 타순 실험에서 찾은
   최선·최악 타순의 차이를 다시 계산한다. 다시 뽑은 능력으로 타순을 새로 찾지는 않으므로, 그 표본의 최선 - 최악보다 작거나 같은 값이다.
   → lineup/uncertainty/data/uncertainty-lineup-gap.csv
4. 선수 실력 분산과 타순 차이의 상관: 구단 10개를 복원추출한 부트스트랩 구간(5,000번)과 순열 검정 p값(20,000번).
   비교는 분산 지표 4개 × 차이 2개 × 상관 2종 = 16번이고, Holm 보정 p값을 함께 낸다.
   → lineup/uncertainty/data/uncertainty-dispersion-corr.csv"""
import json
import numpy as np
import pandas as pd
from paths import DATA, KBO_TEAM_BATTING_2025, BUNT_UNCERTAINTY, DISPERSION, EXTREMES, LINEUP_UNCERTAINTY, RUNNER
import sitval_engine as sv
import stats

# ---------------------------------------------------------------- 1·2. 번트
d = pd.read_csv(KBO_TEAM_BATTING_2025).sum(numeric_only=True)
bb, hits, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
bip = pa - bb - hits - d['SO']


def kbo_counts(go_share=0.5):
    return {'bb': float(bb), '1B': float(hits - d['2B'] - d['3B'] - d['HR']), '2B': float(d['2B']), '3B': float(d['3B']),
            'hr': float(d['HR']), 'so': float(d['SO']), 'go': float(bip * go_share), 'fo': float(bip * (1 - go_share))}


mlb = json.load(open(DATA / 'sitval-input-mlb-2025.json'))['batter']
OUT = pd.read_csv(DATA / 'mlb-bunt-outcomes-2015-2026.csv')
TIERS, FINE = [0, 0.5, 1, 1.5, 2], [round(i * 0.05, 2) for i in range(41)]
LEAGUE_RUNNER = json.load(open(RUNNER / 'kbo-2025-runner-league.json'))


def envs(go_share=0.5):
    return [{'name': 'KBO 2025', 'counts': kbo_counts(go_share)}, {'name': 'MLB 2025', 'counts': mlb},
            {'name': '고득점(9이닝 10점)', 'from': 'KBO 2025', 'target': 10.0}, {'name': '저득점(9이닝 2점)', 'from': 'KBO 2025', 'target': 2.0}]


def per_outcome(scales, runner=sv.DEFAULT_RUNNER, go_share=0.5):
    """번트 결과 i가 확실히 나올 때(비율 1)의 번트 값. 반환: (강공 표, 결과별 번트 기대 득점 [i, 행], 결과별 번트 득점 확률 [i, 행])"""
    re, sc, base = [], [], None
    for _, o in OUT.iterrows():
        one = [dict(o[['outs', 'runner_1b', 'runner_2b', 'runner_3b', 'runs']].astype(int).to_dict(), share=1.0)]
        r = pd.DataFrame(sv.node('bunt.mjs', {'runner': runner, 'envs': envs(go_share), 'scales': scales,
                                               'scale_base': 'KBO 2025', 'outcomes': one}))
        base = r if base is None else base
        re.append(r.actual_re.to_numpy()); sc.append(r.actual_score.to_numpy())
    return base, np.array(re), np.array(sc)


def breakeven(ops, delta):
    """delta가 양수에서 음수로 바뀌는 OPS(이웃한 두 점 사이 직선)"""
    for i in range(len(ops) - 1):
        if delta[i] >= 0 > delta[i + 1]:
            return ops[i] + (ops[i + 1] - ops[i]) * delta[i] / (delta[i] - delta[i + 1])
    return np.nan


share = OUT.share.to_numpy()
n_bunt = int(OUT.n.sum())
g = stats.rng()
boot_share = np.array([stats.resample_counts(share / share.sum(), n_bunt, g) for _ in range(5000)])

rows = []
base, re_i, sc_i = per_outcome(TIERS)
d_re = boot_share @ re_i - base.swing_re.to_numpy()          # [표본, 행]
d_sc = boot_share @ sc_i - base.swing_score.to_numpy()
point_re = share @ re_i - base.swing_re.to_numpy()
point_sc = share @ sc_i - base.swing_score.to_numpy()
for j, r in base.iterrows():
    lo, hi = stats.percentile_ci(d_re[:, j]); slo, shi = stats.percentile_ci(d_sc[:, j])
    rows.append(dict(env=r.env, k=r.k, ops=r.ops, d_re=point_re[j], d_re_lo=lo, d_re_hi=hi,
                     d_score=point_sc[j], d_score_lo=slo, d_score_hi=shi))
U = pd.DataFrame(rows)
U.round(4).to_csv(BUNT_UNCERTAINTY / 'uncertainty-bunt.csv', index=False)

fbase, fre_i, fsc_i = per_outcome(FINE)
rows = []
for env, idx in fbase.groupby('env', sort=False).groups.items():
    idx = list(idx)
    ops = fbase.loc[idx, 'ops'].to_numpy()
    for col, mat, sw in [('re', fre_i, 'swing_re'), ('score', fsc_i, 'swing_score')]:
        point = breakeven(ops, share @ mat[:, idx] - fbase.loc[idx, sw].to_numpy())
        bs = [breakeven(ops, s @ mat[:, idx] - fbase.loc[idx, sw].to_numpy()) for s in boot_share]
        lo, hi = stats.percentile_ci([b for b in bs if not np.isnan(b)])
        rows.append(dict(env=env, measure=col, breakeven_ops=point, lo=lo, hi=hi))
B = pd.DataFrame(rows)
B.round(4).to_csv(BUNT_UNCERTAINTY / 'uncertainty-bunt-breakeven.csv', index=False)

rows = []
for label, runner, go in [('기준(sit-val 기본 주루, 땅볼 50%)', sv.DEFAULT_RUNNER, 0.5), ('KBO 2025 리그 공통 주루', LEAGUE_RUNNER, 0.5),
                          ('땅볼 40%', sv.DEFAULT_RUNNER, 0.4), ('땅볼 60%', sv.DEFAULT_RUNNER, 0.6)]:
    r = pd.DataFrame(sv.node('bunt.mjs', {'runner': runner, 'envs': envs(go), 'scales': FINE, 'scale_base': 'KBO 2025',
                                          'outcomes': OUT.to_dict('records')}))
    for env, gg in r.groupby('env', sort=False):
        rows.append(dict(variant=label, env=env,
                         breakeven_re=breakeven(gg.ops.to_numpy(), (gg.actual_re - gg.swing_re).to_numpy()),
                         breakeven_score=breakeven(gg.ops.to_numpy(), (gg.actual_score - gg.swing_score).to_numpy())))
SB = pd.DataFrame(rows)
SB.round(4).to_csv(BUNT_UNCERTAINTY / 'sensitivity-bunt.csv', index=False)

# ---------------------------------------------------------------- 3. 타순 차이
KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo']
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv')
E = pd.read_csv(EXTREMES / 'kbo-2025-lineup-extremes.csv').set_index('team')
N_LINEUP = 500
g = stats.rng()
jobs = []
for t, gg in P.groupby('team', sort=True):
    names = list(gg['name'])
    orders = [E.loc[t, 'best_order'].split(' / '), E.loc[t, 'worst_order'].split(' / ')]
    probs = [np.array([r[k] for k in KEYS]) / r.pa_model for _, r in gg.iterrows()]
    for b in range(N_LINEUP):
        players = [{'name': n, 'ability': dict(zip(KEYS, stats.resample_counts(p / p.sum(), r.pa_model, g).tolist()))}
                   for n, p, (_, r) in zip(names, probs, gg.iterrows())]
        jobs.append({'team': t, 'players': players, 'orders': orders})
vals = sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': jobs})
G = pd.DataFrame({'team': [v['team'] for v in vals], 'gap': [v['values'][0] - v['values'][1] for v in vals]})
rows = []
for t, gg in G.groupby('team', sort=True):
    lo, hi = stats.percentile_ci(gg.gap)
    rows.append(dict(team=t, diff=E.loc[t, 'diff'], lo=lo, hi=hi, share_positive=(gg.gap > 0).mean(),
                     pa_min=int(P[P.team == t].pa_model.min()), pa_total=int(P[P.team == t].pa_model.sum()), n_boot=N_LINEUP))
L = pd.DataFrame(rows).sort_values('diff', ascending=False)
L.round(4).to_csv(LINEUP_UNCERTAINTY / 'uncertainty-lineup-gap.csv', index=False)

# ---------------------------------------------------------------- 4. 분산과 차이의 상관
# 분산 지표는 반올림 전 값으로 다시 계산한다(lineup-dispersion.py와 같은 정의). CSV의 넷째 자리 값은 동점이 생겨 순위 상관이 달라진다.
PS = pd.read_csv(DISPERSION / 'kbo-2025-player-solo-re.csv')
ent = lambda x: float(-((x / x.sum()) * np.log(x / x.sum())).sum())
D = PS.groupby('team').agg(solo_sd=('solo', lambda x: x.std(ddof=0)), obp_sd=('obp', lambda x: x.std(ddof=0)), slg_sd=('slg', lambda x: x.std(ddof=0)), entropy=('solo', ent))
D = D.join(pd.read_csv(DISPERSION / 'kbo-2025-lineup-dispersion.csv').set_index('team')[['diff_common', 'diff_player']])
rows = []
for xcol, xname in [('solo_sd', '실력 표준편차'), ('entropy', '엔트로피'), ('obp_sd', '출루율 표준편차'), ('slg_sd', '장타율 표준편차')]:
    for ycol, yname in [('diff_common', '차이(리그 공통)'), ('diff_player', '차이(선수별 주루)')]:
        for method in ['pearson', 'spearman']:
            r = stats.corr_test(D[xcol], D[ycol], method)
            rows.append(dict(x=xname, y=yname, method=method, **r))
C = pd.DataFrame(rows)
C['p_holm'] = stats.holm(C.p)
C.round(4).to_csv(LINEUP_UNCERTAINTY / 'uncertainty-dispersion-corr.csv', index=False)

pd.set_option('display.width', 200)
for name, df in [('번트 손익', U), ('손익이 바뀌는 OPS', B), ('번트 민감도', SB), ('타순 차이', L), ('상관', C)]:
    print(f'\n[{name}]\n' + df.round(4).to_string(index=False))
