"""KBO 2025 입력 읽기. 공개 표(data/)는 기록실 원본에서 만든 타석 결과 확률과 순위뿐이다(analysis/build-kbo-inputs.py).
- players(), league(): 공개 표. 소수 일곱째 자리까지 반올림한 확률이라 합이 1이 되게 다시 나눈다.
- players_raw(): 타석 수가 있어야 하는 계산(재표집, 기록실 출루율·장타율)에만 쓰는 비공개 원본. work/kbo/에 없으면 멈춘다."""
import pandas as pd
from paths import KBO_LEAGUE_2025, KBO_PLAYERS_2025, KBO_PLAYERS_RAW_2025

KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo']


def _normalize(d):
    d[KEYS] = d[KEYS].div(d[KEYS].sum(axis=1), axis=0)
    return d


def players():
    """구단마다 타석수 순위 1~9위 순서"""
    return _normalize(pd.read_csv(KBO_PLAYERS_2025)).sort_values(['team', 'pa_rank']).reset_index(drop=True)


def ability(r):
    return {k: float(r[k]) for k in KEYS}


def league():
    """리그 평균 타자의 타석 결과 확률"""
    return ability(_normalize(pd.read_csv(KBO_LEAGUE_2025)).iloc[0])


def players_raw():
    if not KBO_PLAYERS_RAW_2025.exists():
        raise SystemExit(f'{KBO_PLAYERS_RAW_2025}가 없다. 선수별 타석 수가 든 KBO 기록실 원본은 공개하지 않으므로 이 계산은 저장소만으로 다시 돌릴 수 없다.')
    return pd.read_csv(KBO_PLAYERS_RAW_2025)
