"""[흡수 마르코프 모델] MLB 실제 RE24(Retrosheet)와 같은 시즌 리그 타격을 넣은 sit-val RE24 비교, 주루 비율, 주루값 보정 효과.
결과 표를 appendix/data/에, 모델 입력을 data/에 저장한다. 사용: python appendix/scripts/re24-vs-sitval.py 2024 2025 (먼저 analysis/build-retrosheet-pa.py)"""
import sys, json, numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import RETRO, DATA, MLB_RE24
import sitval_engine as sv

years = [int(y) for y in sys.argv[1:]] or [2024, 2025]
D = pd.read_pickle(RETRO / 'pa.pkl')
LAB = ['무주자', '1루', '2루', '1·2루', '3루', '1·3루', '2·3루', '만루']   # 3루*4 + 2루*2 + 1루 순서
tables = []
for yr in years:
    d = D[(D.year == yr) & (D.gametype == 'regular')].copy()
    d['half'] = d.gid + '_' + d.inning.astype(str) + '_' + d.top_bot.astype(str)
    d['cum'] = d.groupby('half').runs.transform(lambda s: s[::-1].cumsum()[::-1])   # 이 이벤트부터 이닝 끝까지 득점
    end = d.groupby('half').outs_post.last()
    P = d[(d.pa == 1) & ((d.inning <= 8) | ((d.inning == 9) & (d.top_bot == 0)))]
    P = P[P.half.map(end) == 3]
    P = P.assign(b1=P.br1_pre.notna().astype(int), b2=P.br2_pre.notna().astype(int), b3=P.br3_pre.notna().astype(int))
    P['st'] = P.outs_pre * 8 + P.b3 * 4 + P.b2 * 2 + P.b1
    act = P.groupby('st').cum.mean().reindex(range(24)); n = P.groupby('st').size().reindex(range(24))
    # 모델 입력: 몸에 맞는 공→볼넷, 실책 출루→아웃(타구 종류대로), 희생번트 제외
    Q = d[(d.pa == 1) & (d.sh != 1)]
    hit = Q.single + Q.double + Q.triple + Q.hr
    bip_out = (hit == 0) & (Q.walk == 0) & (Q.hbp == 0) & (Q.k == 0)
    batter = {'bb': int((Q.walk + Q.hbp).clip(upper=1).sum()), '1B': int(Q.single.sum()), '2B': int(Q.double.sum()), '3B': int(Q.triple.sum()),
              'hr': int(Q.hr.sum()), 'so': int(((Q.k == 1) & (hit == 0)).sum()), 'go': int((bip_out & (Q.ground == 1)).sum()), 'fo': int((bip_out & (Q.ground != 1)).sum())}
    json.dump({'batter': batter, 'runner': sv.DEFAULT_RUNNER}, open(DATA / f'sitval-input-mlb-{yr}.json', 'w'), indent=1)
    r = sv.run(batter); m = np.array(r['re24'])
    print(f'\n== {yr} == 타석당 득점 모델 {r["runs_per_pa"]:.4f} / 실제 {d.runs.sum() / len(Q):.4f}')
    print('아웃 | ' + ' | '.join(LAB) + '  (모델 - 실제)')
    for o in range(3):
        print(o, ' | '.join(f'{m[o*8+k]-act[o*8+k]:+.3f}' for k in range(8)))
    print('무사 1루 - 1사 2루: 실제 %.3f, 모델 %.3f' % (act[1] - act[10], m[1] - m[10]))
    # 실제 주루 비율
    E = d[d.pa == 1]; nn = lambda c: E[c].notna()
    nohit = (E.single + E.double + E.triple + E.hr == 0) & (E.walk == 0) & (E.hbp == 0) & (E.k == 0) & (E.roe == 0)
    rates = {
        '단타 때 2루 주자 득점': nn('run2')[(E.single == 1) & nn('br2_pre') & ~nn('br3_pre')].mean(),
        '단타 때 1루 주자 3루 이상': (E.br3_post.notna() | nn('run1'))[(E.single == 1) & nn('br1_pre') & ~nn('br2_pre')].mean(),
        '2루타 때 1루 주자 득점': nn('run1')[(E.double == 1) & nn('br1_pre')].mean(),
        '2사 전 아웃 타구(땅볼 제외) 때 3루 주자 득점': nn('run3')[nohit & (E.ground != 1) & (E.outs_pre < 2) & nn('br3_pre')].mean(),
        '2사 전 땅볼 아웃 때 3루 주자 득점': nn('run3')[(E.ground == 1) & (E.single + E.double + E.triple + E.hr == 0) & (E.outs_pre < 2) & nn('br3_pre') & (E.roe == 0)].mean(),
    }
    for k, v in rates.items(): print(f'{k}: {v:.3f}')
    cal = dict(sv.DEFAULT_RUNNER, **{'1B_r2_home_safe': 0.61, '1B_r2_home_out': 0.02, '1B_r2_r3_safe': 0.37})
    print('단타 때 2루 주자 득점 0.61로 보정 시 타석당 득점 %.4f' % sv.run(batter, cal)['runs_per_pa'])
    cal.update({'2B_r1_home_safe': 0.39, '2B_r1_home_out': 0.02, '2B_r1_r3_safe': 0.59})
    print('+ 2루타 때 1루 주자 득점 0.39로 보정 시 %.4f' % sv.run(batter, cal)['runs_per_pa'])
    for o in range(3):
        for b3 in (0, 1):
            for b2 in (0, 1):
                for b1 in (0, 1):
                    s = o * 8 + b3 * 4 + b2 * 2 + b1
                    tables.append(dict(season=yr, outs=o, runner_1b=b1, runner_2b=b2, runner_3b=b3, actual_re=round(act[s], 4), sitval_default=round(m[s], 4), pa=int(n[s])))
pd.DataFrame(tables).sort_values(['season', 'outs', 'runner_3b', 'runner_2b', 'runner_1b']).to_csv(MLB_RE24, index=False)
