"""공통 경로. 내려받은 원본은 WORK(기본: 이 폴더의 work/, git 제외)에, 여러 실험이 함께 쓰는 입력은 저장소의 data/에,
실험 결과는 그 실험 폴더의 data/에 둔다."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
DATA = REPO / 'data'                                         # 여러 실험이 함께 쓰는 입력
WORK = Path(os.environ.get('ANALYSIS_WORK', HERE / 'work'))  # 내려받은 원본

KBO_PLAYERS_2025 = DATA / 'kbo-2025-lineup-players.csv'       # 공개: 확률과 순위
KBO_LEAGUE_2025 = DATA / 'kbo-2025-league-average.csv'        # 공개: 리그 평균 확률
KBO_PLAYERS_RAW_2025 = WORK / 'kbo' / 'kbo-2025-lineup-players.csv'   # 비공개: KBO 기록실 원본
KBO_TEAM_RAW_2025 = WORK / 'kbo' / 'kbo-team-batting-2025.csv'
# 실험별 결과
BUNT_LEAGUE = REPO / 'bunt' / 'league' / 'data'
BUNT_RUNS = REPO / 'bunt' / 'runs' / 'data'
BUNT_UNCERTAINTY = REPO / 'bunt' / 'uncertainty' / 'data'
LINEUP = REPO / 'lineup' / 'players' / '2025' / 'data'                    # 타순 실험은 연도별로 한 폴더
LINEUP_SYNTHETIC = REPO / 'lineup' / 'synthetic' / 'data'
APPENDIX = REPO / 'appendix' / 'data'
MODEL = REPO / 'model' / 'data'                               # 모델과 검증
RESULTS = [BUNT_LEAGUE, BUNT_RUNS, BUNT_UNCERTAINTY, LINEUP, LINEUP_SYNTHETIC, APPENDIX, MODEL]

MLB_RE24 = APPENDIX / 'mlb-re24-actual-vs-sitval-2024-2025.csv'

RETRO = WORK / 'retrosheet'

def ensure(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p
