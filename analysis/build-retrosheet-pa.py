"""Retrosheet 연도별 plays ZIP에서 필요한 열만 읽어 하나의 피클(work/retrosheet/pa.pkl)로 합친다.
사용: python analysis/build-retrosheet-pa.py 1990 2026  (먼저 analysis/fetch/fetch-retrosheet.py 실행)"""
import sys, zipfile, pandas as pd
from paths import RETRO
COLS = ['gid','inning','top_bot','batter','pitcher','pa','ab','single','double','triple','hr','sh','sf','hbp','walk','k','iw','roe','fc','gdp',
        'ground','fly','line','bunt','outs_pre','outs_post','br1_pre','br2_pre','br3_pre','br1_post','br2_post','br3_post',
        'run_b','run1','run2','run3','runs','gametype','event']
y0, y1 = int(sys.argv[1]), int(sys.argv[2])
out = []
for y in range(y0, y1 + 1):
    with zipfile.ZipFile(RETRO / f'{y}plays.zip') as z:
        d = pd.read_csv(z.open(z.namelist()[0]), usecols=lambda c: c in COLS, low_memory=False)
    d['year'] = y; out.append(d); print(y, len(d), flush=True)
pd.concat(out, ignore_index=True).to_pickle(RETRO / 'pa.pkl')
