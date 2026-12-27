"""[타순 실험: 불확실성] 최선 - 최악 차이의 신뢰구간, 선수 실력 분산과의 상관과 비교 횟수 보정을 계산한다.
사용: python lineup/scripts/uncertainty.py  (먼저 lineup/scripts/extremes.py, lineup/scripts/dispersion.py. 난수 시드가 고정되어 같은 입력이면 같은 결과)

1. 타순 차이의 신뢰구간: 선수마다 2025 타석 수만큼 타석 결과를 다항 분포로 다시 뽑아(구단마다 500번), 타순 실험에서 찾은
   최선·최악 타순의 차이를 다시 계산한다. 다시 뽑은 능력으로 타순을 새로 찾지는 않으므로, 그 표본의 최선 - 최악보다 작거나 같은 값이다.
   → lineup/uncertainty/data/uncertainty-lineup-gap.csv
2. 선수 실력 분산과 타순 차이의 상관: 구단 10개를 복원추출한 부트스트랩 구간(5,000번)과 순열 검정 p값(20,000번).
   비교는 분산 지표 4개 × 차이 2개 × 상관 2종 = 16번이고, Holm 보정 p값을 함께 낸다.
   → lineup/uncertainty/data/uncertainty-dispersion-corr.csv"""
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, DISPERSION, EXTREMES, LINEUP_UNCERTAINTY
import sitval_engine as sv
import stats

# ---------------------------------------------------------------- 1. 타순 차이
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

# ---------------------------------------------------------------- 2. 분산과 차이의 상관
# 분산 지표는 반올림 전 값으로 다시 계산한다(lineup/scripts/dispersion.py와 같은 정의). CSV의 넷째 자리 값은 동점이 생겨 순위 상관이 달라진다.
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
for name, df in [('타순 차이', L), ('상관', C)]:
    print(f'\n[{name}]\n' + df.round(4).to_string(index=False))
