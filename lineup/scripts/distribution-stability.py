"""[타순 실험: 득점 분포] 선수 기록의 표본오차에 최선·타석수순·경기수순·OPS순의 우열이 얼마나 흔들리는지 본다.
사용: python lineup/scripts/distribution-stability.py  (먼저 lineup/scripts/distribution.py. 1분 안팎)
- 구단마다 원래 최선, 타석수순, OPS순, 경기수순을 고정하고, 선수마다 모델 타석 수만큼 타석 결과를 다항 분포로 다시 뽑아(1,000번) 같은 표본으로 네 타순을 계산한다.
  다시 뽑은 능력으로 최선 타순을 새로 찾지는 않는다.
- 우열이 뒤집힌 비율: 차이의 부호가 원래 기록에서의 부호와 반대인 표본의 비율.
- 비공개 입력: 선수별 타석 수가 있어야 해서 KBO 기록실 원본(work/kbo/)을 읽는다. 저장소만으로는 다시 돌릴 수 없다.
- 난수 시드 20261227. 결과: lineup/players/2025/data/lineup-stability.csv"""
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP
from kbo import KEYS, players_raw
import sitval_engine as sv
import stats

SEED, N_BOOT = 20261227, 1000
PAIRS = [('best', 'pa'), ('best', 'ops'), ('ops', 'pa'), ('best', 'games'), ('games', 'pa')]
P = players_raw()
B = pd.read_csv(LINEUP / 'lineup-benchmarks.csv').drop_duplicates(['team', 'rule']).set_index(['team', 'rule'])
g = stats.rng(SEED)
rows = []
for t, gg in P.groupby('team', sort=True):
    orders = [B.loc[(t, r), 'order'].split(' / ') for r in ['best', 'pa', 'ops', 'games']]
    probs = [(r['name'], np.array([r[k] for k in KEYS]) / r.pa_model, r.pa_model) for _, r in gg.iterrows()]
    jobs = [{'team': t, 'orders': orders, 'players': [
        {'name': n, 'ability': dict(zip(KEYS, (p if b == 0 else stats.resample_counts(p / p.sum(), pa, g)).tolist()))} for n, p, pa in probs]}
        for b in range(N_BOOT + 1)]                      # 0번은 원래 기록
    vals = np.array([v['values'] for v in sv.node('lineup-eval.mjs', {'runner': sv.DEFAULT_RUNNER, 'teams': jobs})])
    col = dict(zip(['best', 'pa', 'ops', 'games'], vals.T))
    for a, b in PAIRS:
        d = col[a] - col[b]
        point, boot = d[0], d[1:]
        lo, hi = stats.percentile_ci(boot)
        rows.append(dict(team=t, a=a, b=b, diff=point, median=np.median(boot), lo=lo, hi=hi,
                         share_flipped=float((np.sign(boot) == -np.sign(point)).mean()), n_boot=N_BOOT))
R = pd.DataFrame(rows)
R.round(6).to_csv(LINEUP / 'lineup-stability.csv', index=False)
print(R.round(4).to_string(index=False))
