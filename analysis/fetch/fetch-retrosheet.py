"""Retrosheet 연도별 타석 기록(plays CSV)을 내려받는다. 사용: python analysis/fetch/fetch-retrosheet.py 1990 2026"""
import sys, time, urllib.request
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from paths import RETRO, ensure
y0, y1 = int(sys.argv[1]), int(sys.argv[2])
ensure(RETRO)
for y in range(y0, y1 + 1):
    f = RETRO / f'{y}plays.zip'
    if f.exists() and f.stat().st_size > 0:
        continue
    urllib.request.urlretrieve(f'https://www.retrosheet.org/downloads/plays/{y}plays.zip', f)
    print(y, f.stat().st_size); time.sleep(0.5)
