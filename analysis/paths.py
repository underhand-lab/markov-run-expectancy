"""공통 경로. 내려받은 원본은 WORK(기본: 이 폴더의 work/, git 제외)에, 보관할 결과는 저장소의 data/에 둔다."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data'                                  # 보관용 데이터
WORK = Path(os.environ.get('ANALYSIS_WORK', HERE / 'work'))  # 내려받은 원본

KBO_TEAM_BATTING_2025 = DATA / 'kbo-team-batting-2025.csv'
MLB_RE24 = DATA / 'mlb-re24-actual-vs-sitval-2024-2025.csv'

RETRO = WORK / 'retrosheet'

def ensure(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p
