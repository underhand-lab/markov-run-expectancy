"""[흡수 마르코프 모델] KBO 2025 리그 타격 합계를 넣은 sit-val 모델 RE24와 타석당 득점.
몸에 맞는 공은 볼넷에 합치고 희생번트는 빼며, 희생플라이를 포함한 인플레이 아웃은 땅볼·뜬공으로 반씩 나눈다.
사용: python appendix/scripts/markov-kbo-re24.py [땅볼 비율, 기본 0.5]"""
import sys, numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import KBO_TEAM_BATTING_2025
import sitval_engine as sv

go_share = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
d = pd.read_csv(KBO_TEAM_BATTING_2025).sum(numeric_only=True)
bb, hits, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
bip_out = pa - bb - hits - d['SO']
go = int(bip_out * go_share)
batter = {'bb': int(bb), '1B': int(hits - d['2B'] - d['3B'] - d['HR']), '2B': int(d['2B']), '3B': int(d['3B']), 'hr': int(d['HR']),
          'so': int(d['SO']), 'go': go, 'fo': int(bip_out - go)}
r = sv.run(batter)
LAB = ['무주자', '1루', '2루', '1·2루', '3루', '1·3루', '2·3루', '만루']   # 3루*4 + 2루*2 + 1루 순서
print(f'땅볼 비율 {go_share:.2f}, 타석당 득점 {r["runs_per_pa"]:.4f}')
print('아웃 | ' + ' | '.join(LAB))
for o, row in enumerate(np.array(r['re24']).reshape(3, 8)):
    print(o, ' | '.join(f'{v:.3f}' for v in row))
