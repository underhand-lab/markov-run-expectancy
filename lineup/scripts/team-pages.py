"""[타순 실험] 연도별 표(lineup/players/2025/data/)에서 구단별 문서와 그래프를 만든다. 계산은 하지 않는다.
사용: python lineup/scripts/team-pages.py  (타순 실험 표를 다시 만들었으면 이어서 돌린다)
- 결과: lineup/players/2025/<구단>/README.md와 번역본 README.ja.md·README.en.md, lineup/players/2025/<구단>/charts/*.vl.json(번역본은 *.ja.vl.json·*.en.vl.json). 덮어쓰므로 손으로 고치지 않는다.
  그래프 틀은 lineup/scripts/team-charts/에 있고 {{team}}이 구단 이름으로 바뀐다.
  번역한 틀(*.ja.vl.json, *.en.vl.json)은 analysis/translate-charts.py가 만든다.
- 구단 비교와 해석은 lineup/players/실제-기록-기준.md와 lineup/players/생산성-배율/README.md에 손으로 쓴다."""
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP, ensure
from kbo import players
from names import LANGS, TEAMS, PLAYERS

YEAR = LINEUP.parent
TEMPLATES = Path(__file__).resolve().parent / 'team-charts'
read = lambda f: pd.read_csv(LINEUP / f)
P = players()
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
    extra = ('- 실제 기록을 ×1로 둔 실험과 배율별 자세한 결과는 따로 있다: [실제 기록 기준](../../생산성-배율/삼성-실제-기록-기준.md), [리그 환경 기준](../../생산성-배율/삼성-리그-환경-기준.md).\n'
             if (YEAR.parent / '생산성-배율' / f'{t}-실제-기록-기준.md').exists() else '')
    return f'''# {t} 2025: 타순 실험

- KBO 2025 {t}에서 타석이 가장 많은 9명으로 타순만 바꿔 9이닝 기대 득점을 계산한 결과다(모델 기준).
  - 구단 비교는 [실제 기록 기준](../../실제-기록-기준.md)과 [생산성 배율](../../생산성-배율/README.md)에, 설정과 용어는 [데이터·주루 추정·검증](../../방법.md)에 있다.
- 이 문서의 수치와 그래프는 `lineup/scripts/team-pages.py`가 결과 표(`lineup/players/2025/data/`)에서 만든다.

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

{table(['타석수 순위', '경기수 순위', '선수', '생산성', '생산성 순위'], [
    [x.pa_rank, x.g_rank, x['name'], f'{rank.solo[x["name"]]:.2f}', rank['rank'][x['name']]] for _, x in p.iterrows()])}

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


def page_tr(t, lang):
    S, teams, players = STRINGS[lang], TEAMS[lang], PLAYERS[lang]
    p = P[P.team == t]
    rank = SOLO[SOLO.team == t].set_index('name')
    tr = players.__getitem__
    ranked = lambda o: ' / '.join(f'{tr(n)}{S["paren"].format(rank["rank"][n])}' for n in o.split(' / '))
    names = lambda o: ' / '.join(map(tr, o.split(' / ')))
    b, d, r, g = B.loc[t], D.loc[t], RUN.loc[t], GAP.loc[t]
    loss, gloss = B.xs('pa', level='rule').loss, B.xs('games', level='rule').loss
    slots = SL[SL.team == t]
    top = lambda name: S['comma'].join(S['slot'].format(name=tr(x['name']), slot=x.slot, pct=100 * x.share) for _, x in
                                       slots[slots.group == name].sort_values(['share', 'pa_rank'], ascending=[False, True]).head(3).iterrows())
    s = SC[SC.team == t]
    extra = S['extra'] + '\n' if (YEAR.parent / '생산성-배율' / f'{t}-실제-기록-기준.md').exists() else ''
    T = teams[t]
    season = lambda runs, total: S['season'].format(runs=runs, total=total)
    rules = [(k, S['rules'][k]) for k, _ in RULES]
    lines = lambda key, **kw: '\n'.join(S[key]).format(**kw)
    return f'''# {S['title'].format(T=T)}

{lines('intro', T=T)}

## {S['h'][0]}

{table(S['summary_head'], [
    [S['summary'][0], season(E['diff'][t], E.diff_season[t]), nth(E['diff'], t)],
    [S['summary'][1], season(loss[t], b.loss_season['pa']), nth(loss, t)],
    [S['summary'][2], f'{b.percentile["pa"]:.1f}', nth(B.xs('pa', level='rule').percentile, t)],
    [S['summary'][3], season(gloss[t], b.loss_season['games']), nth(gloss, t)],
    [S['summary'][4], f'{b.percentile["games"]:.1f}', nth(B.xs('games', level='rule').percentile, t)],
    [S['summary'][5], S['count'].format(n=d.near_010, pct=100 * d.near_010 / d.n), nth(D.near_010, t)],
    [S['summary'][6], S['points'].format(DI.solo_sd[t]), nth(DI.solo_sd, t)]])}

## {S['h'][1]}

{table(S['player_head'], [
    [x.pa_rank, x.g_rank, S['with_korean'].format(tr(x['name']), x['name']), f'{rank.solo[x["name"]]:.2f}', rank['rank'][x['name']]] for _, x in p.iterrows()])}

{lines('player_note')}

## {S['h'][2]}

{lines('order_note')}

{table(S['order_head'], [
    [S['default'], S['rules']['best'], f'{E.best[t]:.3f}', ranked(E.best_order[t])], [S['default'], S['rules']['worst'], f'{E.worst[t]:.3f}', ranked(E.worst_order[t])],
    [S['by_player'], S['rules']['best'], f'{r.player_best:.3f}', ranked(r.player_best_order)], [S['by_player'], S['rules']['worst'], f'{r.player_worst:.3f}', ranked(r.player_worst_order)]])}

{lines('runner_note', diff=r.player_diff, loss=r.common_best_loss)}

## {S['h'][3]}

{lines('dist_note', mean=d['mean'], sd=d.sd, skew=signed(d['skew']), kurt=signed(d.kurtosis_excess))}

[{S['density'].format(T=T)}](charts/lineup-density.{lang}.vl.json)

{table(S['dist_head'], [
    [label, f'{b.re9[k]:.4f}', f'{b.loss[k]:.4f}', f'{b.percentile[k]:.1f}' if k != 'mean' else '', names(b['order'][k]) if k != 'mean' else ''] for k, label in rules])}

## {S['h'][4]}

{lines('slot_note', top1=top('top1'), within=top('within010'), bottom=top('bottom1'))}

[{S['heatmap']}](charts/lineup-slot-heatmap.{lang}.vl.json)

[{S['fixed']}](charts/lineup-fixed-slot-loss.{lang}.vl.json)

{lines('fixed_note')}

## {S['h'][5]}

{table(S['runner_head'], [
    [tr(x['name']), *([f'{PR.loc[x.player_id, k]:.3f}' for k in ['s_r1_r2_safe', '1B_r2_home_safe', '1B_r1_r3_safe', '2B_r1_home_safe', 'fo_r3_home_safe']]
                      if x.player_id in PR.index else [S['league']] * 5)] for _, x in p.iterrows()])}

{lines('rate_note')}

## {S['h'][6]}

{lines('error_note')}

{table(S['error_head'], [
    [S['gaps']['best', 'worst'], signed(g['diff']), f'[{signed(g.lo)}, {signed(g.hi)}]', f'{100 * (1 - g.share_positive):.1f}%'],
    *[[S['gaps'][a, c], signed(x['diff']), f'[{signed(x.lo)}, {signed(x.hi)}]', f'{100 * x.share_flipped:.1f}%']
      for a, c in [('best', 'pa'), ('best', 'ops'), ('ops', 'pa'), ('best', 'games'), ('games', 'pa')]
      for _, x in ST[(ST.team == t) & (ST.a == a) & (ST.b == c)].iterrows()]])}

{lines('draws')}

## {S['h'][7]}

{lines('scale_note', T=T, mult=1 / s.c.iloc[0])}
{extra}
{table(S['scale_head'], [
    [f'×{x.k:g}', f'{x.best:.3f}', f'{x.worst:.3f}', f'{x["diff"]:.3f}', f'{x.x1_best_loss:.4f}',
     *[' / '.join(f'{tr(n)}{S["paren"].format(k)}' for n, k in zip(x[f'{w}_order'].split(' / '), x[f'{w}_ranks'].split(' / '))) for w in ['best', 'worst']]] for _, x in s.iterrows()])}
'''


STRINGS = {'ja': {
    'title': '{T} 2025：打順実験', 'paren': '({})', 'comma': '、', 'slot': '{name} {slot}番 {pct:.0f}%', 'with_korean': '{}（{}）',
    'season': '{runs:.3f}点（144試合換算 {total:.1f}点）', 'count': '{n:,.0f}通り（{pct:.3f}%）', 'points': '{:.3f}点',
    'intro': ['- KBO 2025 の{T}で打席数上位9人の打順だけを変えて、9イニングの期待得点を計算した結果である（モデル上の値）。',
              '  - 球団間の比較は[実際の記録基準](../../실제-기록-기준.md)と[生産性倍率](../../생산성-배율/README.md)に、設定と用語は[データ・走塁推定・検証](../../방법.md)にある。',
              '- この文書の数値とグラフは、`lineup/scripts/team-pages.py` が結果の表（`lineup/players/2025/data/`）から作る。'],
    'h': ['要約', '選手', '最善・最悪打順', '得点分布', '選手ごとの位置', '選手別の走塁値', '標本誤差', '生産性倍率'],
    'summary_head': ['項目', '値', '10球団中の順位（大きい順）'],
    'summary': ['最善 − 最悪（9イニングあたり）', '打席数順の最善との差', '打席数順の百分位', '試合数順の最善との差', '試合数順の百分位', '最善との差が0.010点以内の打順', '選手の実力の標準偏差'],
    'player_head': ['打席数順位', '試合数順位', '選手', '生産性', '生産性順位'],
    'player_note': ['- 生産性は、その選手9人だけで組んだ打線の9イニング期待得点である（標準走塁）。'],
    'order_note': ['- 名前の後の括弧は、上の表の生産性順位である。'],
    'order_head': ['走塁', '区分', '9イニング期待得点', '打順（1番 → 9番）'], 'default': '標準', 'by_player': '選手別',
    'runner_note': ['- 選手別の走塁を入れた最善 − 最悪は{diff:.3f}点である。',
                    '- リーグ共通の走塁で見つけた最善打順を選手別の走塁でそのまま使うと、{loss:.3f}点の損失になる。'],
    'dist_note': ['- 362,880通りの打順の値である（標準走塁）。', '  - 平均{mean:.3f}点、標準偏差{sd:.4f}点、歪度{skew}、超過尖度{kurt}である。'],
    'density': '{T}の打順の9イニング期待得点の分布（灰色：実際の分布、青い線：平均と標準偏差が同じ正規分布）',
    'dist_head': ['打順', '9イニング期待得点', '最善との差', '百分位', '1番 → 9番'],
    'rules': {'best': '最善', 'pa': '打席数順', 'games': '試合数順', 'ops': 'OPS順', 'obp': '出塁率順', 'slg': '長打率順', 'mean': '全体の平均', 'worst': '最悪'},
    'slot_note': ['- 上位1%の打順で多い配置：{top1}', '- 最善との差が0.010点以内の打順で多い配置：{within}', '- 下位1%の打順で多い配置：{bottom}'],
    'heatmap': '上位・下位1%と0.010点以内の打順における選手ごとの位置（枠線：打席数順の位置）', 'fixed': '位置固定の損失（枠線：打席数順の位置）',
    'fixed_note': ['- 位置固定の損失は、その選手をその位置に置いて残りの8人を最も良く組んでも残る損失である。'],
    'runner_head': ['選手', '二塁への盗塁成功', '単打で二塁走者が生還', '単打で一塁走者が三塁へ', '二塁打で一塁走者が生還', 'フライで三塁走者が生還'], 'league': 'リーグ値',
    'rate_note': ['- 機会あたりの割合で、リーグ値に引き寄せた縮小推定である。'],
    'error_note': ['- 選手の打席結果を再抽出して、同じ打順を再計算した差である（9イニングあたりの点）。'],
    'error_head': ['差', '元の記録', '95%区間', '符号が逆転した割合'],
    'gaps': {('best', 'worst'): '最善 − 最悪', ('best', 'pa'): '最善 − 打席数順', ('best', 'ops'): '最善 − OPS順', ('ops', 'pa'): 'OPS順 − 打席数順', ('best', 'games'): '最善 − 試合数順', ('games', 'pa'): '試合数順 − 打席数順'},
    'draws': ['- 最善 − 最悪は500回、残りは1,000回再抽出した。'],
    'scale_note': ['- チーム打線を KBO 2025 のリーグ平均の水準（×1）に合わせた後、出塁 odds を k 倍した結果である。',
                   '  - 実際の{T}の打線は、この基準の×{mult:.2f}である。'],
    'extra': '- 実際の記録を×1とした実験と、倍率ごとの詳しい結果は別にある：[実際の記録基準](../../생산성-배율/삼성-실제-기록-기준.md)、[リーグ環境基準](../../생산성-배율/삼성-리그-환경-기준.md)。',
    'scale_head': ['倍率', '最善', '最悪', '差', '×1の最善打順の損失', '最善打順（括弧：その倍率の生産性順位）', '最悪打順'],
}, 'en': {
    'title': '{T} 2025: lineup experiment', 'paren': ' ({})', 'comma': ', ', 'slot': '{name} #{slot} {pct:.0f}%', 'with_korean': '{} ({})',
    'season': '{runs:.3f} runs ({total:.1f} over 144 games)', 'count': '{n:,.0f} ({pct:.3f}%)', 'points': '{:.3f} runs',
    'intro': ['- Expected runs per 9 innings when only the batting order of the nine {T} hitters with the most plate appearances in KBO 2025 is changed (model values).',
              '  - For comparisons between teams see [Actual-record baseline](../../실제-기록-기준.md) and [Productivity multipliers](../../생산성-배율/README.md); for settings and terms see [Data, baserunning estimates and verification](../../방법.md).',
              '- `lineup/scripts/team-pages.py` builds the numbers and charts on this page from the result tables (`lineup/players/2025/data/`).'],
    'h': ['Summary', 'Players', 'Best and worst lineups', 'Run distribution', 'Slots by player', 'Baserunning values by player', 'Sampling error', 'Productivity multipliers'],
    'summary_head': ['Item', 'Value', 'Rank among 10 teams (largest first)'],
    'summary': ['Best − worst (per 9 innings)', 'Loss of the PA order vs. best', 'Percentile of the PA order', 'Loss of the games order vs. best', 'Percentile of the games order', 'Lineups within 0.010 runs of best', 'SD of player skill'],
    'player_head': ['PA rank', 'Games rank', 'Player', 'Productivity', 'Productivity rank'],
    'player_note': ['- Productivity is the expected runs per 9 innings of a lineup made of nine copies of that player (default baserunning).'],
    'order_note': ['- The number in parentheses after a name is the productivity rank from the table above.'],
    'order_head': ['Baserunning', 'Type', 'Expected runs per 9', 'Order (1st → 9th)'], 'default': 'Default', 'by_player': 'By player',
    'runner_note': ['- With player-specific baserunning, best − worst is {diff:.3f} runs.',
                    '- Using the best lineup found with league baserunning under player-specific baserunning costs {loss:.3f} runs.'],
    'dist_note': ['- Values of all 362,880 lineups (default baserunning).', '  - Mean {mean:.3f} runs, SD {sd:.4f} runs, skewness {skew}, excess kurtosis {kurt}.'],
    'density': 'Distribution of expected runs per 9 innings over {T} lineups (gray: actual, blue line: normal with the same mean and SD)',
    'dist_head': ['Lineup', 'Expected runs per 9', 'Loss vs. best', 'Percentile', '1st → 9th'],
    'rules': {'best': 'Best', 'pa': 'By PA', 'games': 'By games', 'ops': 'By OPS', 'obp': 'By OBP', 'slg': 'By SLG', 'mean': 'Overall mean', 'worst': 'Worst'},
    'slot_note': ['- Most frequent placements in the top 1% of lineups: {top1}', '- Most frequent placements in lineups within 0.010 runs of best: {within}', '- Most frequent placements in the bottom 1% of lineups: {bottom}'],
    'heatmap': 'Slots by player in the top and bottom 1% and in lineups within 0.010 runs of best (outline: slot in the PA order)', 'fixed': 'Fixed-slot loss (outline: slot in the PA order)',
    'fixed_note': ['- The fixed-slot loss is the loss that remains when the player is fixed in that slot and the other eight are arranged as well as possible.'],
    'runner_head': ['Player', 'Steal of 2nd succeeds', 'Scores from 2nd on a single', '1st to 3rd on a single', 'Scores from 1st on a double', 'Scores from 3rd on a fly ball'], 'league': 'League value',
    'rate_note': ['- Rates per opportunity, shrunk toward the league value.'],
    'error_note': ['- Differences from recomputing the same lineups after resampling the players\' plate appearance results (runs per 9 innings).'],
    'error_head': ['Difference', 'Original record', '95% interval', 'Share with flipped sign'],
    'gaps': {('best', 'worst'): 'Best − worst', ('best', 'pa'): 'Best − PA order', ('best', 'ops'): 'Best − OPS order', ('ops', 'pa'): 'OPS order − PA order', ('best', 'games'): 'Best − games order', ('games', 'pa'): 'Games order − PA order'},
    'draws': ['- Best − worst was resampled 500 times, the others 1,000 times.'],
    'scale_note': ['- The team lineup was first set to the KBO 2025 league-average level (×1), then the on-base odds were multiplied by k.',
                   '  - The actual {T} lineup is ×{mult:.2f} on this scale.'],
    'extra': '- An experiment with the actual record as ×1 and detailed results by multiplier are on separate pages: [Actual-record baseline](../../생산성-배율/삼성-실제-기록-기준.md), [League-environment baseline](../../생산성-배율/삼성-리그-환경-기준.md).',
    'scale_head': ['Multiplier', 'Best', 'Worst', 'Difference', 'Loss of the ×1 best lineup', 'Best lineup (parentheses: productivity rank at that multiplier)', 'Worst lineup'],
}}


for t in sorted(P.team.unique()):
    charts = ensure(YEAR / t / 'charts')
    (YEAR / t / 'README.md').write_text(page(t), encoding='utf-8')
    for lang in LANGS:
        (YEAR / t / f'README.{lang}.md').write_text(page_tr(t, lang), encoding='utf-8')
    for f in sorted(TEMPLATES.glob('*.vl.json')):
        lang = f.name.split('.')[-3]
        team = TEAMS[lang][t] if lang in LANGS else t  # 번역한 그래프는 표의 구단 이름도 바꿔 읽는다
        (charts / f.name).write_text(f.read_text(encoding='utf-8').replace('{{team}}', team), encoding='utf-8')
    print(f'{t} 문서')
