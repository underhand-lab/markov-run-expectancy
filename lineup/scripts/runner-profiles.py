"""[타순 실험: 선수별 주루] KBO 2025 정규시즌 문자중계에서 sit-val 주루값(RunnerStats)을 리그 공통값과 선수별 값으로 뽑는다.
사용: python lineup/scripts/runner-profiles.py  (work/kbo-relay/에 네이버 스포츠 2025 정규시즌 문자중계 경기별 JSON 720개가 있어야 한다.
     문자중계 원본과 받는 스크립트는 공개하지 않는다. 결과 주루값은 lineup/players/2025/data/에 있다)
- 주자는 문자중계 상황의 루 값(타순 번호)과 'N번타자 이름' 소개, '대주자 … 교체' 문구로 누구인지 찾는다.
- 기회와 결과(sit-val 항목과 같은 조건):
  도루  : 타석 시작에 1루(2루)에 주자가 있고 다음 루가 빈 타석. 그 타석 안의 '도루로 …진루'는 성공, '도루실패아웃'은 실패.
  단타  : 2루 주자 → 홈인 / 홈 아웃(아웃) / 그 밖(3루 진루·잔류). 1루 주자(2루가 빈 경우) → 3루(홈 포함) / 아웃 / 2루.
  2루타 : 1루 주자 → 홈인 / 아웃 / 그 밖.
  뜬공  : 2사 전 3루 주자, 타구가 플라이·라인드라이브 아웃(희생플라이 포함) → 홈인 / 아웃 / 잔류.
  땅볼  : 2사 전 1루 주자, 땅볼 아웃·병살·땅볼 출루 → 주자만 아웃 / 타자만 아웃 / 병살. 리그 공통값으로만 쓴다
         (sit-val에서 주자만 아웃은 1루 주자의, 타자만 아웃은 타자의 값이라 한 사람의 능력으로 나누기 어렵다).
  폭투  : 주자가 있는 타석 중 폭투·포일로 진루한 타석의 비율. 리그 공통값이다(sit-val도 선수별 값이 없다).
- 선수별 값은 리그 값을 사전으로 둔 축소 추정이다: (선수 횟수 + K × 리그 비율) / (선수 기회 + K).
  K는 도루 50타석, 나머지 20번이다. 기회가 적은 선수는 리그 값에 가깝다.
- 결과: lineup/players/2025/data/kbo-2025-runner-league.json(리그 공통 주루), lineup/players/2025/data/kbo-2025-runner-players.csv(선수별 기회·횟수·주루값)."""
import collections
import json
import re
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import LINEUP as RESULT_DIR, WORK

TEAMS = {'HT': 'KIA', 'KT': 'KT', 'LG': 'LG', 'NC': 'NC', 'SK': 'SSG', 'OB': '두산', 'LT': '롯데', 'SS': '삼성', 'WO': '키움', 'HH': '한화'}
K = {'steal': 50, 'other': 20}
# 기회 묶음: 이름 → (sit-val 항목들, 축소 강도). 항목 순서는 결과 분류 순서와 같다.
GROUPS = {
    's1': (['s_r1_r2_safe', 's_r1_r2_out'], 'steal'),
    's2': (['s_r2_r3_safe', 's_r2_r3_out'], 'steal'),
    '1B_r2': (['1B_r2_home_safe', '1B_r2_home_out', '1B_r2_r3_safe'], 'other'),
    '1B_r1': (['1B_r1_r3_safe', '1B_r1_r3_out', '1B_r1_r2_safe'], 'other'),
    '2B_r1': (['2B_r1_home_safe', '2B_r1_home_out', '2B_r1_r3_safe'], 'other'),
    'fo_r3': (['fo_r3_home_safe', 'fo_r3_home_out', 'fo_r3_r3_safe'], 'other'),
}
RUNNER = re.compile(r'([123])루주자 (\S+) : (.*)')


def batted(text):
    t = text.split(' : ', 1)[-1]
    if '홈런' in t: return 'hr'
    if '3루타' in t: return '3B'
    if '2루타' in t: return '2B'
    if '1루타' in t or '내야안타' in t or '번트안타' in t: return '1B'
    if '번트' in t: return 'bunt'
    if '병살' in t: return 'gdp'
    if '땅볼' in t: return 'go'
    if '플라이' in t or '라인드라이브' in t: return 'fo'
    return 'other'


def outcome(texts, name):
    """결과 문구 뒤 주자 문구에서 그 주자의 최종 결과: home, 2, 3, out, stay.
    문구는 단계마다 나뉜다(예: '1루주자 A : 2루까지 진루' 다음 '2루주자 A : 태그아웃')."""
    best = 'stay'
    for t in texts:
        m = RUNNER.match(t)
        if not m or m.group(2) != name:
            continue
        rest = m.group(3)
        if '홈인' in rest: return 'home'
        if '아웃' in rest: return 'out'
        k = re.search(r'([23])루까지', rest)
        if k and (best == 'stay' or k.group(1) > best): best = k.group(1)
    return best


counts = collections.defaultdict(lambda: collections.Counter())   # (팀, 이름) → Counter
league = collections.Counter()
pcode = {}
names = {}
files = sorted((WORK / 'kbo-relay').glob('2025*.json'))
for f in files:
    d = json.loads(f.read_text())
    gid = d['game_id']
    side_team = {'0': gid[8:10], '1': gid[10:12]}
    for side, key in (('0', 'awayLineup'), ('1', 'homeLineup')):
        for p in (d.get(key) or {}).get('batter', []):
            pcode[(side_team[side], p['name'])] = p['pcode']
            names[p['pcode']] = (TEAMS.get(side_team[side]), p['name'])   # 마지막으로 뛴 팀
    pas = sorted((pa for inn in d['innings'].values() for pa in inn), key=lambda pa: pa['no'])
    slots = {'0': {}, '1': {}}
    for pa in pas:
        side = str(pa.get('homeOrAway', '0'))
        team = side_team[side]
        slot_of = slots[side]
        m = re.match(r'(\d)번타자 (\S+)', pa.get('title', ''))
        if m:
            slot_of[m.group(1)] = m.group(2)
        opts = pa.get('textOptions', [])
        states = [o['currentGameState'] for o in opts if o.get('currentGameState')]
        if not states or not m:
            continue
        start = states[0]
        on = lambda st, b: slot_of.get(st.get(f'base{b}', '0')) if st.get(f'base{b}', '0') != '0' else None
        who = lambda name: pcode.get((team, name), (team, name))   # 이적 선수도 한 사람으로 센다
        add = lambda name, grp, i: (counts[who(name)].update([f'{grp}:n', f'{grp}:{i}']), league.update([f'{grp}:n', f'{grp}:{i}']))
        texts = [o['text'] for o in opts]
        # 도루 기회: 타석 시작 상황 기준
        for b, grp in ((1, 's1'), (2, 's2')):
            r = on(start, b)
            if r and not on(start, b + 1) and int(start.get('out', 0)) < 3:
                res = [RUNNER.match(t) for t in texts]
                res = [x.group(3) for x in res if x and x.group(1) == str(b) and x.group(2) == r]
                i = 0 if any(f'도루로 {b + 1}루' in x for x in res) else 1 if any('도루실패' in x for x in res) else None
                counts[who(r)][f'{grp}:n'] += 1; league[f'{grp}:n'] += 1
                if i is not None:
                    counts[who(r)][f'{grp}:{i}'] += 1; league[f'{grp}:{i}'] += 1
        # 폭투(리그): 주자가 있는 타석
        if any(on(start, b) for b in (1, 2, 3)):
            league['wp:n'] += 1
            if any(re.search(r'(폭투|포일)(로|사이)', t) for t in texts if RUNNER.match(t)):
                league['wp:1'] += 1
        # 대주자 교체는 순서대로 반영하고, 타격 결과 직전 상황을 찾는다
        pre, ri = start, None
        for i, o in enumerate(opts):
            mm = RUNNER.match(o['text'])
            if mm and '대주자' in mm.group(3):
                new = re.search(r'대주자 (\S+?) ?\(', mm.group(3)) or re.search(r'대주자 (\S+)', mm.group(3))
                for s, nm in list(slot_of.items()):
                    if nm == mm.group(2) and new:
                        slot_of[s] = new.group(1)
            if o.get('type') in (13, 23) and ' : ' in o['text'] and not RUNNER.match(o['text']):
                ri = i
                break
            if o.get('currentGameState'):
                pre = o['currentGameState']
        if ri is None:
            continue
        kind = batted(opts[ri]['text'])
        after = [o['text'] for o in opts[ri + 1:]]
        outs = int(pre.get('out', 0))
        r1, r2, r3 = on(pre, 1), on(pre, 2), on(pre, 3)
        if kind == '1B' and r2:
            o = outcome(after, r2)
            add(r2, '1B_r2', {'home': 0, 'out': 1}.get(o, 2))
        if kind == '1B' and r1 and not r2:
            o = outcome(after, r1)
            add(r1, '1B_r1', {'home': 0, '3': 0, 'out': 1}.get(o, 2))
        if kind == '2B' and r1:
            o = outcome(after, r1)
            add(r1, '2B_r1', {'home': 0, 'out': 1}.get(o, 2))
        if kind == 'fo' and r3 and outs < 2:
            o = outcome(after, r3)
            add(r3, 'fo_r3', {'home': 0, 'out': 1}.get(o, 2))
        if kind in ('go', 'gdp') and r1 and outs < 2:
            if kind == 'gdp':
                league['go:2'] += 1
            elif '출루' in opts[ri]['text']:
                league['go:0'] += 1            # 타자는 살고 1루 주자만 아웃(야수선택·포스아웃)
            elif outcome(after, r1) != 'out':
                league['go:1'] += 1            # 타자만 아웃, 주자 진루
            else:
                league['go:2'] += 1
            league['go:n'] += 1


def rates(c, grp, prior=None):
    keys, strength = GROUPS[grp]
    n = c[f'{grp}:n']
    k = 0 if prior is None else K[strength]
    return {key: (c[f'{grp}:{i}'] + k * (prior[key] if prior else 0)) / (n + k) if n + k else 0 for i, key in enumerate(keys)}


L = {'passedball': league['wp:1'] / league['wp:n']}
for g in GROUPS:
    L.update(rates(league, g))
L['go_r1_r2_out'] = league['go:0'] / league['go:n']
L['go_b_r1_out'] = league['go:1'] / league['go:n']
L = {k: round(v, 6) for k, v in L.items()}
(RESULT_DIR / 'kbo-2025-runner-league.json').write_text(json.dumps(L, ensure_ascii=False, indent=1) + '\n')

rows = []
for key, c in counts.items():
    team, name = names[key] if key in names else (TEAMS.get(key[0], key[0]), key[1])
    row = {'team': team, 'name': name, 'player_id': key if key in names else None}
    for g in GROUPS:
        row[f'n_{g}'] = c[f'{g}:n']
    for g, (keys, _) in GROUPS.items():
        for i, key in enumerate(keys):
            row[f'c_{key}'] = c[f'{g}:{i}']
    for g in GROUPS:
        row.update({k: round(v, 6) for k, v in rates(c, g, L).items()})
    rows.append(row)
P = pd.DataFrame(rows).sort_values(['team', 'n_s1'], ascending=[True, False])
P.to_csv(RESULT_DIR / 'kbo-2025-runner-players.csv', index=False)

print(f'경기 {len(files)}, 리그 기회:', {g: league[f"{g}:n"] for g in list(GROUPS) + ["go", "wp"]})
print(json.dumps(L, ensure_ascii=False))
