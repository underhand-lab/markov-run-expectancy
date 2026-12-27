"""재현 검사: 스크립트로 다시 만든 표(data/와 실험 폴더의 data/)를 git에 커밋된 표와 비교하고, datapackage.json의 열 설명이 표와 맞는지 본다.
사용: python analysis/check-reproduce.py [비교할 git ref, 기본 HEAD]  (먼저 확인할 스크립트를 돌려 표를 다시 쓴다)
- 숫자 열은 파일마다 허용 오차(절댓값) 안이면 같다고 본다. 글자 열(타순, 이름)은 정확히 같아야 한다.
  - 기본 0.0001: 결정적 계산이고 표는 넷째 자리까지 저장한다. 마지막 자리 하나의 반올림 차이만 허용한다.
  - 부트스트랩·순열 검정(uncertainty-*.csv, lineup-stability.csv) 0.01: 시드를 고정했지만 numpy 판이 바뀌면 난수열이 달라질 수 있다.
    구간 끝이나 p값이 0.01보다 크게 움직이면 표본 수를 늘려야 한다는 신호로 본다.
- 무시하는 열: 실행 시간(초).
- 행 수, 열 이름이 다르면 실패다. 다른 값은 파일·열·행마다 최대 차이를 적는다."""
import io
import json
import subprocess
import sys
import pandas as pd
from paths import DATA, REPO, RESULTS

REF = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
TOL = {'default': 1e-4, 'uncertainty-bunt.csv': 0.01, 'uncertainty-bunt-breakeven.csv': 0.01,
       'uncertainty-lineup-gap.csv': 0.01, 'uncertainty-dispersion-corr.csv': 0.01, 'lineup-stability.csv': 0.01}
IGNORE = {'kbo-2025-lineup-runner.csv': ['player_best_sec', 'player_worst_sec']}
TABLES = sorted(f for d in [DATA, *RESULTS] for f in d.glob('*.csv'))


def committed(path):
    try:
        out = subprocess.run(['git', 'show', f'{REF}:{path}'], cwd=REPO, check=True, capture_output=True).stdout
    except subprocess.CalledProcessError:
        return None
    return pd.read_csv(io.BytesIO(out))


problems = []
for f in TABLES:
    old, new = committed(f.relative_to(REPO).as_posix()), pd.read_csv(f)
    if old is None:
        print(f'새 파일(비교 대상 없음): {f.name}')
        continue
    if list(old.columns) != list(new.columns) or len(old) != len(new):
        problems.append(f'{f.name}: 열 또는 행 수가 다르다 ({old.shape} → {new.shape})')
        continue
    tol = TOL.get(f.name, TOL['default'])
    for c in old.columns:
        if c in IGNORE.get(f.name, []):
            continue
        a, b = old[c], new[c]
        if pd.api.types.is_numeric_dtype(a) and pd.api.types.is_numeric_dtype(b):
            diff = (a.astype(float) - b.astype(float)).abs()
            both_nan = a.isna() & b.isna()
            bad = (diff > tol + 1e-12) | (a.isna() != b.isna())
            bad &= ~both_nan
            if bad.any():
                problems.append(f'{f.name}:{c}: {bad.sum()}행이 {tol}보다 다르다(최대 {diff[bad].max():.6g})')
        elif not (a.astype(str) == b.astype(str)).all():
            n = (a.astype(str) != b.astype(str)).sum()
            problems.append(f'{f.name}:{c}: 글자 값 {n}행이 다르다(예: {a[a.astype(str) != b.astype(str)].iloc[0]!r} → {b[a.astype(str) != b.astype(str)].iloc[0]!r})')

# datapackage.json: 모든 CSV에 자원이 있고, 열 이름·순서가 같고, 설명이 비어 있지 않아야 한다.
pkg = json.loads((REPO / 'datapackage.json').read_text(encoding='utf-8'))
res = {r['path']: r for r in pkg['resources']}
for f in TABLES:
    r = res.get(f.relative_to(REPO).as_posix())
    if r is None:
        problems.append(f'datapackage.json: {f.name}의 설명이 없다')
        continue
    cols = list(pd.read_csv(f, nrows=0).columns)
    fields = [x['name'] for x in r['schema']['fields']]
    if cols != fields:
        problems.append(f'datapackage.json: {f.name}의 열이 다르다(표 {cols} / 설명 {fields})')
    empty = [x['name'] for x in r['schema']['fields'] if not x.get('description')]
    if empty:
        problems.append(f'datapackage.json: {f.name}에 설명 없는 열 {empty}')
for p in res:
    if not (REPO / p).exists():
        problems.append(f'datapackage.json: 없는 파일 {p}')

if problems:
    print('재현 검사 실패')
    for p in problems:
        print(' -', p)
    sys.exit(1)
print(f'재현 검사 통과({REF}와 비교, 표 {len(TABLES)}개)')
