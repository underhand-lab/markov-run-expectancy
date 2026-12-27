"""[번트 실험: 불확실성과 민감도] 번트 손익의 신뢰구간과 민감도를 계산한다.
사용: python bunt/scripts/uncertainty.py  (난수 시드가 고정되어 같은 입력이면 같은 결과)
환경은 실제 리그 2개와 9이닝 1점~10점의 12개다(bunt/scripts/envs.py).

1. 번트 손익의 신뢰구간: 번트 결과 분포(MLB 2015~2026 번트 3,671개)를 다항 분포로 다시 뽑는다(5,000번).
   '실제 분포' 손익은 결과 비율에 대해 선형이므로, 결과 10가지마다 엔진을 한 번씩 돌려 두고 비율만 바꿔 다시 계산한다.
   → bunt/uncertainty/data/uncertainty-bunt.csv(환경·단계별 기대 득점·득점 확률 변화의 95% 구간), bunt/uncertainty/data/uncertainty-bunt-breakeven.csv(손익이 바뀌는 OPS의 95% 구간)
2. 번트 민감도: 주루(sit-val 기본값 / KBO 2025 리그 공통), KBO 인플레이 아웃의 땅볼 비중(40·50·60%)을 바꿔 손익이 바뀌는 OPS를 다시 구한다.
   → bunt/uncertainty/data/sensitivity-bunt.csv"""
import json
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from envs import FINE, OUTCOMES, SCALES, breakeven, envs
from paths import BUNT_UNCERTAINTY, RUNNER
import sitval_engine as sv
import stats

LEAGUE_RUNNER = json.load(open(RUNNER / 'kbo-2025-runner-league.json'))


def per_outcome(scales, runner=sv.DEFAULT_RUNNER, go_share=0.5):
    """번트 결과 i가 확실히 나올 때(비율 1)의 번트 값. 반환: (강공 표, 결과별 번트 기대 득점 [i, 행], 결과별 번트 득점 확률 [i, 행])"""
    def one(o):
        outcome = dict(o[['outs', 'runner_1b', 'runner_2b', 'runner_3b', 'runs']].astype(int).to_dict(), share=1.0)
        return pd.DataFrame(sv.node('bunt.mjs', {'runner': runner, 'envs': envs(go_share), 'scales': scales,
                                                 'scale_base': 'KBO 2025', 'outcomes': [outcome]}))
    sv.install()
    with ThreadPoolExecutor(4) as pool:   # 결과마다 따로 도는 node라 순서와 값에 영향이 없다
        rs = list(pool.map(one, [o for _, o in OUTCOMES.iterrows()]))
    return rs[0], np.array([r.actual_re for r in rs]), np.array([r.actual_score for r in rs])


share = OUTCOMES.share.to_numpy()
n_bunt = int(OUTCOMES.n.sum())
g = stats.rng()
boot_share = np.array([stats.resample_counts(share / share.sum(), n_bunt, g) for _ in range(5000)])

rows = []
base, re_i, sc_i = per_outcome(SCALES)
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
        bs = breakeven(ops, boot_share @ mat[:, idx] - fbase.loc[idx, sw].to_numpy())
        lo, hi = stats.percentile_ci(bs[~np.isnan(bs)])
        rows.append(dict(env=env, measure=col, breakeven_ops=point, lo=lo, hi=hi))
B = pd.DataFrame(rows)
B.round(4).to_csv(BUNT_UNCERTAINTY / 'uncertainty-bunt-breakeven.csv', index=False)

rows = []
for label, runner, go in [('기준(sit-val 기본 주루, 땅볼 50%)', sv.DEFAULT_RUNNER, 0.5), ('KBO 2025 리그 공통 주루', LEAGUE_RUNNER, 0.5),
                          ('땅볼 40%', sv.DEFAULT_RUNNER, 0.4), ('땅볼 60%', sv.DEFAULT_RUNNER, 0.6)]:
    r = pd.DataFrame(sv.node('bunt.mjs', {'runner': runner, 'envs': envs(go), 'scales': FINE, 'scale_base': 'KBO 2025',
                                          'outcomes': OUTCOMES.to_dict('records')}))
    for env, gg in r.groupby('env', sort=False):
        rows.append(dict(variant=label, env=env,
                         breakeven_re=breakeven(gg.ops.to_numpy(), (gg.actual_re - gg.swing_re).to_numpy()),
                         breakeven_score=breakeven(gg.ops.to_numpy(), (gg.actual_score - gg.swing_score).to_numpy())))
SB = pd.DataFrame(rows)
SB.round(4).to_csv(BUNT_UNCERTAINTY / 'sensitivity-bunt.csv', index=False)

pd.set_option('display.width', 200)
for name, df in [('번트 손익', U), ('손익이 바뀌는 OPS', B), ('번트 민감도', SB)]:
    print(f'\n[{name}]\n' + df.round(4).to_string(index=False))
