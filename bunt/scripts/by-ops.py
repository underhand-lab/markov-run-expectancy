"""[번트 실험] 환경과 현재 타자의 생산성(OPS)별로 무사 1루 강공과 번트(항상 성공, MLB 실제 번트 타구 결과 분포)의
기대 득점·득점 확률(1점 이상)을 계산한다.
번트 결과에서 실패만 뺀 경우(실패 제외)와 타자까지 항상 사는 경우(전원 생존)도 함께 계산한다. 정의는 analysis/sitval/bunt.mjs에 있다. 사용: python bunt/scripts/by-ops.py
실험은 둘이고 계산은 같다. 환경의 정의는 bunt/scripts/envs.py에 있다.
- 실제 리그(KBO 2025, MLB 2025) → bunt/league/data/bunt-league*.csv
- 득점 환경(9이닝 1점~10점, 1점 간격) → bunt/runs/data/bunt-runs*.csv
실험마다 표가 넷이다.
- (이름).csv: 현재 타자의 배수 0, 0.5, 1, 1.5, 2
- (이름)-fine.csv: 배수 0~2, 0.05 간격(그래프와 OPS 슬라이더가 읽는다)
- (이름)-env-average.csv: 각 환경의 평균 타자 OPS에서의 값(그래프의 ◆, 0.05 간격 사이는 직선으로 이은 값)
- (이름)-breakeven.csv: 번트가 손해로 바뀌는 OPS(0.05 간격 사이는 직선으로 이은 값)
- 생산성별 타자: KBO 2025 평균 타자의 볼넷·안타 비율에 배수를 곱한 타자. 안타 종류 비율은 지키고,
  나머지 타석은 아웃(삼진·땅볼·뜬공 비율 유지)으로 채운다. 모든 환경에서 같은 타자라 단계마다 OPS가 하나다.
  OPS = 출루율 + 장타율. 출루율 = (볼넷 + 몸에 맞는 공 + 안타) / 타석, 장타율 = 루타 / (타석 - 볼넷 - 몸에 맞는 공). 희생번트는 뺐다.
- 타순: 현재 타자만 생산성별 타자, 나머지 8명은 그 환경의 평균 타자. 주루는 sit-val 기본값. 값은 그 이닝이 끝날 때까지다."""
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from envs import FINE, LEAGUES, OUTCOMES, RUNS, SCALES, breakeven, envs
from paths import BUNT_LEAGUE, BUNT_RUNS, ensure
import sitval_engine as sv

VALUES = ['swing_re', 'swing_score', 'actual_d_re', 'actual_d_score', 'success_d_re', 'success_d_score', 'nofail_d_re', 'nofail_d_score', 'safe_d_re', 'safe_d_score']


def run(scales):
    R = pd.DataFrame(sv.node('bunt.mjs', {'runner': sv.DEFAULT_RUNNER, 'envs': envs(), 'scales': scales,
                                          'scale_base': 'KBO 2025', 'outcomes': OUTCOMES.to_dict('records')}))
    R['success_d_re'] = R.success_re - R.swing_re
    R['success_d_score'] = R.success_score - R.swing_score
    R['safe_d_re'] = R.safe_re - R.swing_re
    R['safe_d_score'] = R.safe_score - R.swing_score
    R['nofail_d_re'] = R.nofail_re - R.swing_re
    R['nofail_d_score'] = R.nofail_score - R.swing_score
    R['actual_d_re'] = R.actual_re - R.swing_re
    R['actual_d_score'] = R.actual_score - R.swing_score
    return R


ALL, ALL_FINE = run(SCALES), run(FINE)
for name, names, out in [('bunt-league', LEAGUES, ensure(BUNT_LEAGUE)), ('bunt-runs', RUNS, ensure(BUNT_RUNS))]:
    R, F = ALL[ALL.env.isin(names)].round(4), ALL_FINE[ALL_FINE.env.isin(names)]
    R.to_csv(out / f'{name}.csv', index=False)
    F[['env', 'env_ops', 'k', 'ops', *VALUES]].round(4).to_csv(out / f'{name}-fine.csv', index=False)
    avg, even = [], []
    for env, g in F.groupby('env', sort=False):
        f = g.iloc[0]
        avg.append({'env': env, 'ops': f.env_ops, **{c: np.interp(f.env_ops, g.ops, g[c]) for c in VALUES}})
        even.append({'env': env, 'env_runs9': f.env_runs9, 'env_ops': f.env_ops,
                     **{c.replace('_d_', '_'): breakeven(g.ops, g[c]) for c in VALUES[2:]}})
    A, B = pd.DataFrame(avg), pd.DataFrame(even)
    A.round(4).to_csv(out / f'{name}-env-average.csv', index=False)
    B.round(4).to_csv(out / f'{name}-breakeven.csv', index=False)

    for env, g in R.groupby('env', sort=False):
        f = g.iloc[0]
        print(f'\n## {env}\n\n- 9이닝 기대 득점 {f.env_runs9:.2f}점.\n- 평균 타자 타율 {f.env_avg:.3f}, 출루율 {f.env_obp:.3f}, OPS {f.env_ops:.3f} (볼넷·안타 배수 {f.env_factor:.3f})\n')
        print('| 현재 타자 OPS | 강공 기대 득점 | 기대 득점 변화: 항상 성공 | 기대 득점 변화: 실패 제외 | 기대 득점 변화: 전원 생존 | 기대 득점 변화: 실제 분포 | 강공 득점 확률 | 득점 확률 변화: 항상 성공 | 득점 확률 변화: 실패 제외 | 득점 확률 변화: 전원 생존 | 득점 확률 변화: 실제 분포 |')
        print('| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |')
        for _, r in g.iterrows():
            print(f'| {r.ops:.3f} | {r.swing_re:.3f} | {r.success_d_re:+.3f} | {r.nofail_d_re:+.3f} | {r.safe_d_re:+.3f} | {r.actual_d_re:+.3f} '
                  f'| {r.swing_score * 100:.1f}% | {r.success_d_score * 100:+.1f}%p | {r.nofail_d_score * 100:+.1f}%p | {r.safe_d_score * 100:+.1f}%p | {r.actual_d_score * 100:+.1f}%p |')
    print(f'\n[{name}: 환경 평균 타자 OPS에서의 값]\n{A.round(4).to_string(index=False)}')
    print(f'\n[{name}: 번트가 손해로 바뀌는 OPS]\n{B.round(4).to_string(index=False)}')
