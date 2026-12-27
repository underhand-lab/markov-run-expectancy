"""[흡수 마르코프 연쇄 기대 득점 모델] 2026-12-24: 번트가 항상 성공한다는 가정을 풀고,
MLB 실제 번트 타구의 결과 분포(성공, 선행 주자 아웃, 병살, 아웃 없이 삶)로 번트의 기대값을 다시 계산한다.
상태 가치는 appendix/data/의 RE24 표(2024·2025 평균, 실제와 sit-val 기본값 두 가지)를 쓴다.
번트 타구가 나온 타석만 센다(헛스윙·파울 삼진으로 끝난 번트 시도는 Retrosheet bunt 표시에 잡히지 않는다).
먼저 analysis/build-retrosheet-pa.py 1990 2026 실행."""
import pandas as pd, numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import RETRO, MLB_RE24

re = pd.read_csv(MLB_RE24).groupby(['outs', 'runner_1b', 'runner_2b', 'runner_3b'])[['actual_re', 'sitval_default']].mean()
def val(o, b1, b2, b3, col):
    return 0.0 if o >= 3 else re.loc[(o, b1, b2, b3), col]

D = pd.read_pickle(RETRO / 'pa.pkl')
D = D[(D.gametype == 'regular') & (D.pa == 1) & (D.inning <= 8) & (D.year >= 2015)].copy()
S = D[(D.outs_pre == 0) & D.br1_pre.notna() & D.br2_pre.isna() & D.br3_pre.isna() & (D.iw != 1)]
B = S[S.bunt == 1].copy()
B['o'] = B.outs_post.clip(upper=3).astype(int)
for k in ['1', '2', '3']:
    B['b' + k] = B[f'br{k}_post'].notna().astype(int)
B['r'] = B.runs.fillna(0)
lab = np.select([(B.o == 1) & (B.b2 == 1) & (B.b1 == 0), (B.o == 1) & (B.b1 == 1) & (B.b2 == 0), B.o >= 2, B.o == 0],
                ['성공: 1사 2루', '선행 주자 아웃: 1사 1루', '2아웃 이상(병살 등)', '아웃 없음'], '기타')
print(f'2015~2026 1~8회 무사 1루 번트 타구 {len(B)}개, 결과 분포')
print(pd.Series(lab).value_counts(normalize=True).round(3).to_string())
for col, name in [('actual_re', '실제 RE24'), ('sitval_default', 'sit-val 기본값 RE24')]:
    ev = (B.r + [val(o, a, b, c, col) for o, a, b, c in zip(B.o, B.b1, B.b2, B.b3)]).mean()
    base = val(0, 1, 0, 0, col); succ = val(1, 0, 1, 0, col)
    print(f'\n[{name}] 무사 1루 {base:.3f}, 항상 성공 가정(1사 2루) {succ:.3f} → 손익 {succ-base:+.3f}')
    print(f'  실제 결과 분포의 기대값 {ev:.3f} → 손익 {ev-base:+.3f} (상한과의 차 {ev-succ:+.3f})')
