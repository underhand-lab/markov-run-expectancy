"""[번트 실험] MLB 2015~2026 정규시즌 1~8회 무사 1루(고의사구 제외)에서 번트 타구가 나온 타석의 결과 상태 분포를
data/mlb-bunt-outcomes-2015-2026.csv로 저장한다. 열: 번트 뒤 아웃(3 이상은 3), 주자(1·2·3루), 그 플레이의 득점, 비율, 타석 수.
번트 타구가 나온 타석만 센다(파울·헛스윙으로 끝난 번트 시도는 Retrosheet bunt 표시에 잡히지 않는다).
먼저 analysis/fetch/fetch-retrosheet.py 2015 2026, analysis/build-retrosheet-pa.py 2015 2026 실행."""
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import RETRO, DATA

D = pd.read_pickle(RETRO / 'pa.pkl')
D = D[(D.gametype == 'regular') & (D.pa == 1) & (D.inning <= 8) & (D.year >= 2015)]
S = D[(D.outs_pre == 0) & D.br1_pre.notna() & D.br2_pre.isna() & D.br3_pre.isna() & (D.iw != 1)]
B = S[S.bunt == 1]
out = pd.DataFrame({
    'outs': B.outs_post.clip(upper=3).astype(int),
    'runner_1b': B.br1_post.notna().astype(int),
    'runner_2b': B.br2_post.notna().astype(int),
    'runner_3b': B.br3_post.notna().astype(int),
    'runs': B.runs.fillna(0).astype(int),
})
out.loc[out.outs >= 3, ['runner_1b', 'runner_2b', 'runner_3b']] = 0
T = out.value_counts().rename('n').reset_index()
T['share'] = (T.n / T.n.sum()).round(6)
T = T.sort_values('n', ascending=False)[['outs', 'runner_1b', 'runner_2b', 'runner_3b', 'runs', 'share', 'n']]
T.to_csv(DATA / 'mlb-bunt-outcomes-2015-2026.csv', index=False)
print(f'번트 타구 {len(B)}개'); print(T.to_string(index=False))
