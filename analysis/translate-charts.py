"""한국어 그래프(.vl.json)에서 일본어판(.ja.vl.json)과 영어판(.en.vl.json)을 만든다. 표(CSV)는 그대로 읽고, 그래프 안에서 이름을 바꾼다.
사용: python analysis/translate-charts.py  (그래프를 고쳤으면 다시 돌린 뒤 team-pages.py를 돌린다)
- 구단별 그래프(lineup/players/2025/<구단>/charts/)는 여기서 만들지 않는다. team-pages.py가 lineup/scripts/team-charts/의 틀에서 만든다.
- 그래프에 새 한글 문구를 더하면 아래 PHRASES에도 더한다. 빠진 문구가 있으면 실패한다."""
import json
import re
import sys
from pathlib import Path
from names import LANGS, TEAMS, PLAYERS

ROOT = Path(__file__).resolve().parents[1]

PHRASES = {lang: {} for lang in LANGS}  # 한글=일본어=영어
for line in '''
0.002점 구간별 타순 비율(%)=0.002点区間ごとの打順の割合（%）=Lineups per 0.002-run bin (%)
9이닝 기대 득점=9イニング期待得点=Expected runs per 9 innings
9이닝 기대 득점 변화=9イニング期待得点の変化=Change in expected runs per 9 innings
장타형 - 출루형(점)=長打型 − 出塁型（点）=Power − on-base (runs)
출루형 자리=出塁型の位置=On-base hitter slot
장타형 자리=長打型の位置=Power hitter slot
OPS만 다른 타자=OPS だけが異なる打者=Hitters differing only in OPS
구성도 다른 타자=構成も異なる打者=Hitters also differing in OBP/SLG mix
실제 선수=実在の選手=Real players
올린 것=上げた指標=Raised stat
출루율 +.030=出塁率 +.030=OBP +.030
장타율 +.030=長打率 +.030=SLG +.030
표본=標本=Sample
바꾼 타자 OPS=入れ替えた打者の OPS=Replacement batter OPS
평균에서 표준편차의 몇 배=平均から標準偏差の何倍=Standard deviations from mean
실제 비율(%)=実際の割合（%）=Actual share (%)
정규분포(%)=正規分布（%）=Normal (%)
타석수순=打席数順=By PA
경기수순=試合数順=By games
OPS순=OPS順=By OPS
백분위=百分位=Percentile
최선에서 0.010점 이내: 자리 비율(%)=最善から0.010点以内：位置の割合（%）=Within 0.010 of best: slot share (%)
상위 1%: 자리 비율(%)=上位1%：位置の割合（%）=Top 1%: slot share (%)
하위 1%: 자리 비율(%)=下位1%：位置の割合（%）=Bottom 1%: slot share (%)
상위 - 하위(%p)=上位 − 下位（%p）=Top − bottom (pp)
차이(%p)=差（%p）=Difference (pp)
타석수 순위=打席数順位=PA rank
이 자리에 고정하면 피할 수 없는 손실(0.001점, 9이닝당)=この位置に固定すると避けられない損失（0.001点、9イニングあたり）=Unavoidable loss if fixed here (0.001 runs per 9)
손실(0.001점)=損失（0.001点）=Loss (0.001 runs)
강조할 구단 =強調する球団 =Highlight team 
이 구간의 타순 수=この区間の打順の数=Lineups in this bin
타순(%)=打順（%）=Lineups (%)
허용 손실 안에 드는 타순(%, 로그 눈금)=許容する損失に収まる打順（%、対数目盛）=Lineups within allowed loss (%, log scale)
허용 손실(점, 9이닝당)=許容する損失（点、9イニングあたり）=Allowed loss (runs per 9)
허용 손실=許容する損失=Allowed loss
기본값 주루=標準の走塁=Default baserunning
리그 공통 주루=リーグ共通の走塁=League baserunning
선수별 주루=選手別の走塁=Player baserunning
구단(실력 표준편차 큰 순)=球団（実力の標準偏差が大きい順）=Team (by skill SD, largest first)
최선 - 최악(점, 리그 공통 주루)=最善 − 最悪（点、リーグ共通の走塁）=Best − worst (runs, league baserunning)
최선 - 최악(점, 경기당)=最善 − 最悪（点、1試合あたり）=Best − worst (runs per game)
최선 - 최악(점)=最善 − 最悪（点）=Best − worst (runs)
최선 - 최악=最善 − 最悪=Best − worst
선수 실력 표준편차(9이닝 기대 득점)=選手の実力の標準偏差（9イニング期待得点）=SD of player skill (expected runs per 9)
실력 표준편차=実力の標準偏差=Skill SD
95% 구간 아래=95%区間の下端=95% interval low
95% 구간 위=95%区間の上端=95% interval high
추정값=推定値=Estimate
항목=項目=Item
최선 대비 손실(점, 9이닝당)=最善との差（点、9イニングあたり）=Loss vs. best (runs per 9)
손실 이하=損失以下=Loss up to
손실 초과=損失超過=Loss above
타순 비율(%)=打順の割合（%）=Share of lineups (%)
누적(%)=累積（%）=Cumulative (%)
비율(%)=割合（%）=Share (%)
전체 평균=全体の平均=Overall mean
손실=損失=Loss
기준=基準=Rule
팀 내 생산성 순위(10개 구단 평균)=チーム内生産性順位（10球団平均）=Team productivity rank (10-team mean)
팀 내 생산성 순위(선: 평균, 띠: 10개 구단 범위)=チーム内生産性順位（線：平均、帯：10球団の範囲）=Team productivity rank (line: mean, band: range of 10 teams)
팀 내 생산성 순위=チーム内生産性順位=Team productivity rank
생산성 배율=生産性倍率=Productivity multiplier
평균 순위=平均順位=Mean rank
최선 타순=最善打順=Best lineup
최악 타순=最悪打順=Worst lineup
번트 손익이 갈리는 OPS(기대 득점)=バント損益分岐 OPS（期待得点）=Bunt break-even OPS (expected runs)
번트 손익이 갈리는 OPS(득점 확률)=バント損益分岐 OPS（得点確率）=Bunt break-even OPS (scoring probability)
번트가 손해로 바뀌는 OPS(기대 득점)=バントが損に変わる OPS（期待得点）=OPS where bunting starts to lose (expected runs)
번트가 손해로 바뀌는 OPS(득점 확률)=バントが損に変わる OPS（得点確率）=OPS where bunting starts to lose (scoring probability)
환경의 9이닝 기대 득점=環境の9イニング期待得点=Environment runs per 9
환경 평균 타자 OPS=環境の平均打者 OPS=Average batter OPS
평균 타자 OPS=平均打者の OPS=Average batter OPS
현재 타자 OPS=打者の OPS=Current batter OPS
볼넷·안타 배수 =四球・安打の倍数 =Walk/hit multiplier 
강공 기대 득점=強攻の期待得点=Expected runs, swing away
강공 득점 확률=強攻の得点確率=Scoring probability, swing away
기대 득점 변화=期待得点の変化=Change in expected runs
득점 확률 변화=得点確率の変化=Change in scoring probability
번트 - 강공(점)=バント − 強攻（点）=Bunt − swing (runs)
번트 - 강공(%p)=バント − 強攻（%p）=Bunt − swing (pp)
번트 결과 =バントの結果 =Bunt outcomes 
실제 분포=実際の分布=Actual
실패 제외=失敗を除外=Failures removed
전원 생존=全員生存=All safe
배수=倍数=Multiplier
배율=倍率=Multiplier
환경=環境=Environment
구단=球団=Team
선수=選手=Player
자리=打順の位置=Slot
타순=打順=Batting order
순위=順位=Rank
주루=走塁=Baserunning
최선=最善=Best
최악=最悪=Worst
최고=最高=Highest
최저=最低=Lowest
값=値=Value
열=列=Column
'''.strip().split('\n'):
    ko, *names = line.split('=')
    for lang, name in zip(LANGS, names):
        PHRASES[lang][ko] = name


# 값 뒤에 붙는 자리 번호의 단위와 9이닝 득점 환경의 이름
SLOT = {'ja': "'番'", 'en': "''"}
ENV = {'ja': '9イニング{}点', 'en': '{} R/9'}


def text(s, lang):
    s = re.sub(r'9이닝 (\d+)점', lambda m: ENV[lang].format(m[1]), s)
    phrases, teams = PHRASES[lang], TEAMS[lang]
    for ko in sorted(phrases, key=len, reverse=True):
        s = s.replace(ko, phrases[ko])
    s = re.sub(r"'번'", SLOT[lang], s)
    # 따옴표로 감싼 구단 이름(강조할 구단의 선택지 등)
    return re.sub('|'.join(k for k in teams if teams[k] != k), lambda m: teams[m[0]], s)


def lookup(field, table):
    """표에서 읽은 값을 그래프 안에서 일본어 이름으로 바꾸는 transform"""
    pairs = ','.join(f"'{k}':'{v}'" for k, v in table.items())
    return {'calculate': f'{{{pairs}}}[datum.{field}] || datum.{field}', 'as': field}


def columns(path, url):
    base = ROOT / 'lineup/players/2025/KIA/charts' if path.parent.name == 'team-charts' else path.parent
    return (base / url).read_text(encoding='utf-8').split('\n', 1)[0].split(',')




def walk(node, path, lang):
    if isinstance(node, list):
        return [walk(x, path, lang) for x in node]
    if isinstance(node, str):
        return text(node, lang)
    if not isinstance(node, dict):
        return node
    out = {text(k, lang): walk(v, path, lang) for k, v in node.items()}
    url = node.get('data', {}).get('url') if isinstance(node.get('data'), dict) else None
    if url and 'key' not in node:  # lookup의 from에는 transform을 둘 수 없다
        head = columns(path, url)
        envs = {f'9이닝 {n}점': ENV[lang].format(n) for n in range(1, 11)}
        added = [lookup(f, t) for f, t in (('team', {k: v for k, v in TEAMS[lang].items() if k != v}), ('name', PLAYERS[lang]), ('env', envs))
                 if f in head and (f != 'env' or '9이닝' in (path.parent / url).read_text(encoding='utf-8'))]
        if added:
            # lookup은 표의 원래 이름으로 맞추므로, 이름은 그 뒤에 바꾼다
            steps = out.get('transform', [])
            joins = [x for x in steps if 'lookup' in x]
            out['transform'] = joins + added + [x for x in steps if 'lookup' not in x]
    return out


charts = [p for d in ('bunt/*/charts', 'lineup/players/2025/charts', 'lineup/scripts/team-charts',
                              'lineup/synthetic/charts')
          for p in sorted(ROOT.glob(f'{d}/*.vl.json')) if not p.name.endswith(tuple(f'.{x}.vl.json' for x in LANGS))]
for path in charts:
    for lang in LANGS:
        spec = walk(json.loads(path.read_text(encoding='utf-8')), path, lang)
        out = json.dumps(spec, ensure_ascii=False, indent=2) + '\n'
        # 이름 바꾸기 표의 열쇠는 한글이어야 하므로 빼고 살핀다
        left = sorted(set(re.findall(r'[가-힣]+', re.sub(r"'[^']*':'[^']*'", '', out))))
        if left:
            sys.exit(f'{path.relative_to(ROOT)} ({lang}): 번역이 빠진 한글 {left}')
        path.with_name(f'{path.name[:-len(".vl.json")]}.{lang}.vl.json').write_text(out, encoding='utf-8')
    print(path.relative_to(ROOT))
