"""KBO 기록실 원본(비공개)에서 공개 입력 표 둘을 만든다. 사용: python analysis/build-kbo-inputs.py
- 원본(work/kbo/, git 제외): kbo-2025-lineup-players.csv(구단별 타석 상위 9명의 기록), kbo-team-batting-2025.csv(팀 타격 기록).
  work/kbo-hitters/2025.csv(선수 타격 기록 전체)가 있으면 거기서 9명을 다시 골라 앞의 표를 새로 쓴다.
- 결과
  - data/kbo-2025-lineup-players.csv: 선수별 타석 결과 확률과 팀 내 순위(타석수, 경기수, OPS, 출루율, 장타율). 경기·타석·안타 수와 타율 등은 넣지 않는다.
  - data/kbo-2025-league-average.csv: 리그 평균 타자의 타석 결과 확률. 구단별 기록은 넣지 않는다.
- 확률: 몸에 맞는 공은 볼넷에 합치고 희생번트는 타석에서 뺀다. 인플레이 아웃은 땅볼·뜬공 반씩이다. 소수 일곱째 자리까지 쓴다
  (여섯째 자리까지 쓰면 생산성 배율 ×4의 타순 값이 1e-4 넘게 달라진다).
- 순위: 동률은 선수 ID 오름차순. 출루율·장타율은 셋째 자리 반올림 값이 아니라 타석 결과 수로 다시 계산해 정렬한다.
  타수는 반올림한 타율·장타율과 모두 맞는 희생플라이 수를 찾아 구하고, 후보에 따라 정렬이 달라지면 멈춘다."""
import numpy as np
import pandas as pd
from kbo import KEYS
from paths import KBO_LEAGUE_2025, KBO_PLAYERS_2025, KBO_PLAYERS_RAW_2025, KBO_TEAM_RAW_2025, WORK

DIGITS = 7
SRC = WORK / 'kbo-hitters' / '2025.csv'
if SRC.exists():
    H = pd.read_csv(SRC)
    P = H.sort_values('PA', ascending=False).groupby('팀명').head(9).copy()
    pa, bb = P.PA - P.SAC, P.BB + P.HBP
    bip = pa - bb - P.H - P.SO
    P = P.assign(team=P.팀명, name=P.선수명, pa_model=pa, bb=bb, **{'1B': P.H - P['2B'] - P['3B'] - P.HR}, hr=P.HR, so=P.SO,
                 go=bip / 2, fo=bip / 2, avg=P.AVG, obp=P.OBP, slg=P.SLG)
    P.sort_values(['team', 'PA'], ascending=[True, False])[
        ['team', 'name', 'player_id', 'G', 'PA', 'avg', 'obp', 'slg', 'pa_model', *KEYS]].to_csv(KBO_PLAYERS_RAW_2025, index=False)

P = pd.read_csv(KBO_PLAYERS_RAW_2025)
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
for t, g in P.groupby('team'):
    assert len(g) == 9
    for lo, hi in [(g.slg_lo, g.slg_hi), (g.obp_x + g.slg_lo, g.obp_x + g.slg_hi)]:
        lo, hi = lo.to_numpy(), hi.to_numpy()
        o = np.argsort(-lo, kind='stable')
        assert all(lo[a] > hi[b] for a, b in zip(o, o[1:])), f'{t}: 희생플라이 추정에 따라 정렬이 달라진다'

RANKS = {'pa_rank': 'PA', 'g_rank': 'G', 'ops_rank': 'ops_x', 'obp_rank': 'obp_x', 'slg_rank': 'slg_x'}
for name, col in RANKS.items():
    P[name] = P.sort_values([col, 'player_id'], ascending=[False, True]).groupby('team').cumcount() + 1
P[KEYS] = P[KEYS].div(P.pa_model, axis=0).round(DIGITS)
P.sort_values(['team', 'pa_rank'])[['team', 'name', 'player_id', *RANKS, *KEYS]].to_csv(KBO_PLAYERS_2025, index=False)

d = pd.read_csv(KBO_TEAM_RAW_2025).query("team != '합계'").sum(numeric_only=True)
bb, h, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
bip = pa - bb - h - d['SO']
lg = dict(zip(KEYS, [bb, h - d['2B'] - d['3B'] - d['HR'], d['2B'], d['3B'], d['HR'], d['SO'], bip / 2, bip / 2]))
pd.DataFrame([{k: round(v / pa, DIGITS) for k, v in lg.items()}]).to_csv(KBO_LEAGUE_2025, index=False)
print(f'{KBO_PLAYERS_2025.name}, {KBO_LEAGUE_2025.name}')
