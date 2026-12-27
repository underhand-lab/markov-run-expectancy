"""공통 경로. 내려받은 원본은 WORK(기본: 이 폴더의 work/, git 제외)에, 여러 실험이 함께 쓰는 입력은 저장소의 data/에,
실험 결과는 그 실험 폴더의 data/에 둔다."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
DATA = REPO / 'data'                                         # 여러 실험이 함께 쓰는 입력
WORK = Path(os.environ.get('ANALYSIS_WORK', HERE / 'work'))  # 내려받은 원본

KBO_TEAM_BATTING_2025 = DATA / 'kbo-team-batting-2025.csv'
# 실험별 결과
BUNT_LEAGUE = REPO / 'bunt' / 'league' / 'data'
BUNT_RUNS = REPO / 'bunt' / 'runs' / 'data'
BUNT_UNCERTAINTY = REPO / 'bunt' / 'uncertainty' / 'data'
EXTREMES = REPO / 'lineup' / 'extremes' / 'data'
RUNNER = REPO / 'lineup' / 'runner' / 'data'
DISTRIBUTION = REPO / 'lineup' / 'distribution' / 'data'
DISPERSION = REPO / 'lineup' / 'dispersion' / 'data'
LINEUP_UNCERTAINTY = REPO / 'lineup' / 'uncertainty' / 'data'
SCALE = REPO / 'lineup' / 'scale' / 'data'
APPENDIX = REPO / 'appendix' / 'data'
RESULTS = [BUNT_LEAGUE, BUNT_RUNS, BUNT_UNCERTAINTY, EXTREMES, DISTRIBUTION, RUNNER, DISPERSION, LINEUP_UNCERTAINTY, SCALE, APPENDIX]

MLB_RE24 = APPENDIX / 'mlb-re24-actual-vs-sitval-2024-2025.csv'

RETRO = WORK / 'retrosheet'

def ensure(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p
