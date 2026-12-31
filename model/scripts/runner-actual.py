"""[모델과 검증] 주루값을 sit-val 기본값에서 실측값으로 바꿨을 때 모델의 득점이 실제에 가까워지는지 본다.
사용: python model/scripts/runner-actual.py  (먼저 python analysis/fetch/fetch-retrosheet.py 2024 2025)
- MLB: Retrosheet 타석 기록에서 주루 항목을 lineup/scripts/runner-profiles.py와 같은 분류로 뽑는다.
  도루·폭투는 타석 앞의 주루 사건을 그 타석에 묶고, 기회는 그 묶음이 시작될 때의 주자로 센다.
- KBO: 저장소의 리그 공통 주루값(lineup/players/2025/data/kbo-2025-runner-league.json)을 쓴다.
- 타석당 득점의 타석은 희생번트를 뺀 것이다(모델 입력과 같다).
- 결과: model/data/runner-rates-mlb.csv(주루값), model/data/runner-actual-runs.csv(타석당 득점)."""
import json, sys, zipfile
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'analysis'))  # 공통 코드
from paths import DATA, LINEUP, MLB_RE24, MODEL, RETRO, ensure
from kbo import league
import sitval_engine as sv

# KBO 2025 팀 타자 기록 합계: 득점 / (타석 - 희생번트)
KBO_ACTUAL = 6813 / (55996 - 594)
GROUPS = {'single_from_2b': ['1B_r2_home_safe', '1B_r2_home_out', '1B_r2_r3_safe'],
          'single_from_1b': ['1B_r1_r3_safe', '1B_r1_r3_out', '1B_r1_r2_safe'],
          'double_from_1b': ['2B_r1_home_safe', '2B_r1_home_out', '2B_r1_r3_safe'],
          'flyout_from_3b': ['fo_r3_home_safe', 'fo_r3_home_out', 'fo_r3_r3_safe'],
          'groundout_double_play': ['go_r1_r2_out', 'go_b_r1_out'],
          'steal': ['s_r1_r2_safe', 's_r1_r2_out', 's_r2_r3_safe', 's_r2_r3_out'],
          'wild_pitch': ['passedball']}
COLS = ['gid', 'inning', 'top_bot', 'gametype', 'batter', 'pa', 'single', 'double', 'triple', 'hr', 'sh', 'hbp', 'walk', 'k', 'roe',
        'ground', 'fly', 'line', 'bunt', 'wp', 'pb', 'sb2', 'sb3', 'cs2', 'cs3', 'outs_pre', 'br1_pre', 'br2_pre', 'br3_pre',
        'br1_post', 'br2_post', 'br3_post', 'run_b', 'run1', 'run2', 'run3', 'runs']


def plays(year):
    with zipfile.ZipFile(RETRO / f'{year}plays.zip') as z:
        d = pd.read_csv(z.open(z.namelist()[0]), usecols=COLS, low_memory=False)
    return d[d.gametype == 'regular'].reset_index(drop=True)


def measured(d):
    """주루값 실측"""
    out = {}
    half = d.gid + '_' + d.inning.astype(str) + '_' + d.top_bot.astype(str)
    g = d.pa.groupby(half).cumsum() - d.pa            # 타석 앞의 주루 사건까지 한 묶음
    groups = d.groupby([half, g], sort=False)
    ev = groups[['sb2', 'sb3', 'cs2', 'cs3', 'wp', 'pb', 'pa']].max()
    start = d[~pd.DataFrame({'h': half, 'g': g}).duplicated()]
    start = start.set_index([half[start.index], g[start.index]]).reindex(ev.index)
    ev, start = ev[ev.pa == 1], start[ev.pa == 1]
    for key, base, ahead, sb, cs in [('s_r1_r2', 'br1_pre', 'br2_pre', 'sb2', 'cs2'), ('s_r2_r3', 'br2_pre', 'br3_pre', 'sb3', 'cs3')]:
        m = start[base].notna() & start[ahead].isna()
        out[key + '_safe'] = (ev[sb][m] > 0).mean()
        out[key + '_out'] = ((ev[cs][m] > 0) & ~(ev[sb][m] > 0)).mean()
    on = start[['br1_pre', 'br2_pre', 'br3_pre']].notna().any(axis=1)
    out['passedball'] = ((ev.wp[on] > 0) | (ev.pb[on] > 0)).mean()

    E = d[d.pa == 1]
    at = lambda e, who, bases: pd.concat([e[b] == e[who] for b in bases], axis=1).any(axis=1)

    def split(mask, runner, scored, third, safe_bases, keys):
        """첫 항목(득점, third에 루가 있으면 그 루까지), 아웃, 그 밖의 진루·잔류"""
        e = E[mask]
        good = e[scored].notna()
        if third:
            good |= e[third] == e[runner]
        safe = ~good & at(e, runner, safe_bases)
        out[keys[0]], out[keys[1]], out[keys[2]] = good.mean(), 1 - good.mean() - safe.mean(), safe.mean()

    split((E.single == 1) & E.br2_pre.notna(), 'br2_pre', 'run2', None, ['br3_post', 'br2_post'], GROUPS['single_from_2b'])
    split((E.single == 1) & E.br1_pre.notna() & E.br2_pre.isna(), 'br1_pre', 'run1', 'br3_post', ['br2_post', 'br1_post'], GROUPS['single_from_1b'])
    split((E.double == 1) & E.br1_pre.notna(), 'br1_pre', 'run1', None, ['br3_post', 'br2_post'], GROUPS['double_from_1b'])
    hit = (E.single + E.double + E.triple + E.hr) > 0
    inplay = ~hit & (E.walk == 0) & (E.hbp == 0) & (E.k == 0) & (E.roe == 0) & (E.bunt != 1) & (E.outs_pre < 2)
    split(inplay & (E.ground != 1) & ((E.fly == 1) | (E.line == 1)) & E.br3_pre.notna(), 'br3_pre', 'run3', None, ['br3_post'], GROUPS['flyout_from_3b'])
    e = E[inplay & (E.ground == 1) & E.br1_pre.notna()]
    posts = ['br1_post', 'br2_post', 'br3_post']
    batter_safe = e.run_b.notna() | at(e, 'batter', posts)
    runner_safe = e.run1.notna() | at(e, 'br1_pre', posts)
    n = (~(batter_safe & runner_safe)).sum()
    out['go_r1_r2_out'] = (batter_safe & ~runner_safe).sum() / n
    out['go_b_r1_out'] = (~batter_safe & runner_safe).sum() / n
    return {k: round(float(out[k]), 4) for k in sv.DEFAULT_RUNNER}


rates, runs = [], []


def add(lg, season, name, roe, batter, runner, actual, gap=None):
    r = sv.run(batter, runner)
    runs.append(dict(league=lg, season=season, runner=name, reach_on_error=roe, model_per_pa=round(r['runs_per_pa'], 4),
                     actual_per_pa=round(actual, 4), diff_pct=round((r['runs_per_pa'] / actual - 1) * 100, 1),
                     bunt_gap_model=round(r['re24'][1] - r['re24'][10], 3), bunt_gap_actual=gap))


RE = pd.read_csv(MLB_RE24)
for year in (2024, 2025):
    d = plays(year)
    actual_runner = measured(d)
    rates += [dict(season=year, item=k, sitval_default=v, actual=actual_runner[k]) for k, v in sv.DEFAULT_RUNNER.items()]
    batter = json.loads((DATA / f'sitval-input-mlb-{year}.json').read_text())['batter']
    Q = d[(d.pa == 1) & (d.sh != 1)]
    actual = d.runs.sum() / len(Q)
    state = lambda outs, b1, b2: RE[(RE.season == year) & (RE.outs == outs) & (RE.runner_1b == b1) & (RE.runner_2b == b2) & (RE.runner_3b == 0)].actual_re.iloc[0]
    gap = round(state(0, 1, 0) - state(1, 0, 1), 3)
    variants = {'default': sv.DEFAULT_RUNNER, 'actual': actual_runner}
    variants.update({f'actual_{g}': dict(sv.DEFAULT_RUNNER, **{k: actual_runner[k] for k in keys}) for g, keys in GROUPS.items()})
    for name, runner in variants.items():
        add('MLB', year, name, 'out', batter, runner, actual, gap)
    # 실책 출루를 아웃 대신 단타로 넣는다
    err = Q[Q.roe == 1]
    ground = int((err.ground == 1).sum())
    with_roe = dict(batter, **{'1B': batter['1B'] + len(err), 'go': batter['go'] - ground, 'fo': batter['fo'] - (len(err) - ground)})
    for name in ('default', 'actual'):
        add('MLB', year, name, 'single', with_roe, variants[name], actual, gap)

batter = league()
bip = batter['go'] + batter['fo']
batter.update(go=bip / 2, fo=bip / 2)
kbo_runner = json.loads((LINEUP / 'kbo-2025-runner-league.json').read_text())
for name, runner in (('default', sv.DEFAULT_RUNNER), ('actual', kbo_runner)):
    add('KBO', 2025, name, 'out', batter, runner, KBO_ACTUAL)

ensure(MODEL)
pd.DataFrame(rates).to_csv(MODEL / 'runner-rates-mlb.csv', index=False)
pd.DataFrame(runs).to_csv(MODEL / 'runner-actual-runs.csv', index=False)
print(pd.DataFrame(runs).to_string(index=False))
