"""[타순 실험] 연도별 표(lineup/2025/data/)에서 구단별 문서와 그래프를 만든다. 계산은 하지 않는다.
사용: python lineup/scripts/team-pages.py  (타순 실험 표를 다시 만들었으면 이어서 돌린다)
- 결과: lineup/2025/<구단>/README.md, lineup/2025/<구단>/charts/*.vl.json. 덮어쓰므로 손으로 고치지 않는다.
  그래프 틀은 lineup/scripts/team-charts/에 있고 {{team}}이 구단 이름으로 바뀐다.
- 구단 비교와 해석은 lineup/일반-환경.md와 lineup/생산성-배율.md에 손으로 쓴다."""
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, LINEUP, ensure

YEAR = LINEUP.parent
TEMPLATES = Path(__file__).resolve().parent / 'team-charts'
read = lambda f: pd.read_csv(LINEUP / f)
P = pd.read_csv(DATA / 'kbo-2025-lineup-players.csv')
SOLO, E = read('kbo-2025-player-solo-default.csv'), read('kbo-2025-lineup-extremes.csv').set_index('team')
B, D = read('lineup-benchmarks.csv').set_index(['team', 'rule']), read('lineup-distribution.csv').set_index('team')
RUN, PR = read('kbo-2025-lineup-runner.csv').set_index('team'), read('kbo-2025-runner-players.csv').set_index('player_id')
GAP, ST = read('uncertainty-lineup-gap.csv').set_index('team'), read('lineup-stability.csv')
SC, DI = read('kbo-2025-lineup-scale-league.csv'), read('kbo-2025-lineup-dispersion.csv').set_index('team')
SL = read('lineup-slots.csv')
RULES = [('best', '최선'), ('pa', '타석수순'), ('games', '경기수순'), ('ops', 'OPS순'), ('obp', '출루율순'), ('slg', '장타율순'), ('mean', '전체 평균'), ('worst', '최악')]


def table(head, rows):
    return '\n'.join('| ' + ' | '.join(map(str, r)) + ' |' for r in [head, ['---'] * len(head), *rows])


def signed(x):
    return f'{x:+.3f}'.replace('-', '−')


def nth(series, team):
    """10개 구단 가운데 큰 순서"""
    return int(series.rank(ascending=False, method='min')[team])


def page(t):
    p = P[P.team == t]
    rank = SOLO[SOLO.team == t].set_index('name')
    ranked = lambda o: ' / '.join(f'{n}({rank["rank"][n]})' for n in o.split(' / '))
    b, d, r, g = B.loc[t], D.loc[t], RUN.loc[t], GAP.loc[t]
    loss, gloss = B.xs('pa', level='rule').loss, B.xs('games', level='rule').loss
    slots = SL[SL.team == t]
    top = lambda name: ', '.join(f'{x["name"]} {x.slot}번 {100 * x.share:.0f}%' for _, x in
                                 slots[slots.group == name].sort_values(['share', 'pa_rank'], ascending=[False, True]).head(3).iterrows())
    s = SC[SC.team == t]
    extra = ('- 실제 기록을 ×1로 둔 실험과 배율별 자세한 결과는 따로 있다: [실제 기록 기준](생산성-배율-실제-기준.md), [리그 환경 기준](생산성-배율-리그-기준.md).\n'
             if (YEAR / t / '생산성-배율-실제-기준.md').exists() else '')
    return f'''# {t} 2025: 타순 실험

- KBO 2025 {t}에서 타석이 가장 많은 9명으로 타순만 바꿔 9이닝 기대 득점을 계산한 결과다(모델 기준).
  - 구단 비교는 [일반 환경](../../일반-환경.md)과 [생산성 배율](../../생산성-배율.md)에, 설정과 용어는 [방법](../../방법.md)에 있다.
- 이 문서의 수치와 그래프는 `lineup/scripts/team-pages.py`가 결과 표(`lineup/2025/data/`)에서 만든다.

## 요약

{table(['항목', '값', '10개 구단 중 큰 순서'], [
    ['최선 - 최악(9이닝당)', f'{E["diff"][t]:.3f}점(144경기 환산 {E.diff_season[t]:.1f}점)', nth(E['diff'], t)],
    ['타석수순의 최선 대비 손실', f'{loss[t]:.3f}점(144경기 환산 {b.loss_season["pa"]:.1f}점)', nth(loss, t)],
    ['타석수순의 백분위', f'{b.percentile["pa"]:.1f}', nth(B.xs('pa', level='rule').percentile, t)],
    ['경기수순의 최선 대비 손실', f'{gloss[t]:.3f}점(144경기 환산 {b.loss_season["games"]:.1f}점)', nth(gloss, t)],
    ['경기수순의 백분위', f'{b.percentile["games"]:.1f}', nth(B.xs('games', level='rule').percentile, t)],
    ['최선에서 0.010점 이내인 타순', f'{d.near_010:,.0f}개({100 * d.near_010 / d.n:.3f}%)', nth(D.near_010, t)],
    ['선수 실력 표준편차', f'{DI.solo_sd[t]:.3f}점', nth(DI.solo_sd, t)]])}

## 선수

{table(['타석수 순위', '선수', '경기', '타석', '타율', '출루율', '장타율', '생산성', '생산성 순위'], [
    [i, x['name'], x.G, x.PA, f'{x.avg:.3f}', f'{x.obp:.3f}', f'{x.slg:.3f}', f'{rank.solo[x["name"]]:.2f}', rank['rank'][x['name']]] for i, (_, x) in enumerate(p.iterrows(), 1)])}

- 생산성은 그 선수 9명으로만 짠 타선의 9이닝 기대 득점이다(기본 주루).

## 최선·최악 타순

- 이름 뒤 괄호는 위 표의 생산성 순위다.

{table(['주루', '구분', '9이닝 기대 득점', '타순(1번 → 9번)'], [
    ['기본', '최선', f'{E.best[t]:.3f}', ranked(E.best_order[t])], ['기본', '최악', f'{E.worst[t]:.3f}', ranked(E.worst_order[t])],
    ['선수별', '최선', f'{r.player_best:.3f}', ranked(r.player_best_order)], ['선수별', '최악', f'{r.player_worst:.3f}', ranked(r.player_worst_order)]])}

- 선수별 주루를 넣은 최선 - 최악은 {r.player_diff:.3f}점이다.
- 리그 공통 주루로 찾은 최선 타순을 선수별 주루에서 그대로 쓰면 {r.common_best_loss:.3f}점 손해다.

## 득점 분포

- 타순 362,880개의 값이다(기본 주루).
  - 평균 {d["mean"]:.3f}점, 표준편차 {d.sd:.4f}점, 왜도 {signed(d["skew"])}, 초과 첨도 {signed(d.kurtosis_excess)}이다.

[{t} 타순의 9이닝 기대 득점 분포(회색: 실제 분포, 파란 선: 평균과 표준편차가 같은 정규분포)](charts/lineup-density.vl.json)

{table(['타순', '9이닝 기대 득점', '최선 대비 손실', '백분위', '1번 → 9번'], [
    [label, f'{b.re9[k]:.4f}', f'{b.loss[k]:.4f}', f'{b.percentile[k]:.1f}' if k != 'mean' else '', b['order'][k] if k != 'mean' else ''] for k, label in RULES])}

## 선수별 자리

- 상위 1% 타순에서 잦은 배치: {top('top1')}
- 최선에서 0.010점 이내인 타순에서 잦은 배치: {top('within010')}
- 하위 1% 타순에서 잦은 배치: {top('bottom1')}

[상위·하위 1%와 0.010점 이내 타순의 선수별 자리(테두리: 타석수순의 자리)](charts/lineup-slot-heatmap.vl.json)

[자리 고정 손실(테두리: 타석수순의 자리)](charts/lineup-fixed-slot-loss.vl.json)

- 자리 고정 손실은 그 선수를 그 자리에 두고 나머지 8명을 가장 좋게 짜도 남는 손실이다.

## 선수별 주루값

{table(['선수', '2루 도루 성공', '단타 때 2루 주자 득점', '단타 때 1루 주자 3루', '2루타 때 1루 주자 득점', '뜬공 때 3루 주자 득점'], [
    [x['name'], *([f'{PR.loc[x.player_id, k]:.3f}' for k in ['s_r1_r2_safe', '1B_r2_home_safe', '1B_r1_r3_safe', '2B_r1_home_safe', 'fo_r3_home_safe']]
                  if x.player_id in PR.index else ['리그 값'] * 5)] for _, x in p.iterrows()])}

- 기회당 비율이고, 리그 값으로 당긴 축소 추정이다.

## 표본오차

- 선수의 타석 결과를 다시 뽑아 같은 타순들을 다시 계산한 차이다(9이닝당 점).

{table(['차이', '원래 기록', '95% 구간', '부호가 뒤집힌 비율'], [
    ['최선 - 최악', signed(g['diff']), f'[{signed(g.lo)}, {signed(g.hi)}]', f'{100 * (1 - g.share_positive):.1f}%'],
    *[[label, signed(x['diff']), f'[{signed(x.lo)}, {signed(x.hi)}]', f'{100 * x.share_flipped:.1f}%'] for a, c, label in
      [('best', 'pa', '최선 - 타석수순'), ('best', 'ops', '최선 - OPS순'), ('ops', 'pa', 'OPS순 - 타석수순'), ('best', 'games', '최선 - 경기수순'), ('games', 'pa', '경기수순 - 타석수순')]
      for _, x in ST[(ST.team == t) & (ST.a == a) & (ST.b == c)].iterrows()]])}

- 최선 - 최악은 500번, 나머지는 1,000번 다시 뽑았다.

## 생산성 배율

- 팀 타선을 KBO 2025 리그 평균 수준(×1)에 맞춘 뒤 출루 odds를 k배 한 결과다.
  - 실제 {t} 타선은 이 기준의 ×{1 / s.c.iloc[0]:.2f}이다.
{extra}
{table(['배율', '최선', '최악', '차이', '×1 최선 타순의 손해', '최선 타순(괄호: 그 배율의 생산성 순위)', '최악 타순'], [
    [f'×{x.k:g}', f'{x.best:.3f}', f'{x.worst:.3f}', f'{x["diff"]:.3f}', f'{x.x1_best_loss:.4f}',
     *[' / '.join(f'{n}({k})' for n, k in zip(x[f'{w}_order'].split(' / '), x[f'{w}_ranks'].split(' / '))) for w in ['best', 'worst']]] for _, x in s.iterrows()])}
'''


for t in sorted(P.team.unique()):
    charts = ensure(YEAR / t / 'charts')
    (YEAR / t / 'README.md').write_text(page(t), encoding='utf-8')
    for f in sorted(TEMPLATES.glob('*.vl.json')):
        (charts / f.name).write_text(f.read_text(encoding='utf-8').replace('{{team}}', t), encoding='utf-8')
    print(f'{t} 문서')
