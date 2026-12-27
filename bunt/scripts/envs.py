"""번트 실험의 공통 입력: 환경(리그 2개, 9이닝 득점 10단계), 현재 타자 단계, 번트 결과 분포. bunt/scripts/by-ops.py와 bunt/scripts/uncertainty.py가 함께 쓴다.
- KBO 2025: data/kbo-team-batting-2025.csv의 리그 합계. 몸에 맞는 공은 볼넷에, 희생번트는 뺀다. 인플레이 아웃은 땅볼·뜬공 반씩(go_share).
- MLB 2025: data/sitval-input-mlb-2025.json(Retrosheet 타석 기록 합계)
- 9이닝 1점~10점: KBO 2025 평균 타자의 볼넷·안타 비율을 같은 배수로 늘리거나 줄여 9이닝 기대 득점을 그 점수에 맞춘다."""
import json
import numpy as np
import pandas as pd
from paths import DATA, KBO_TEAM_BATTING_2025

LEAGUES = ['KBO 2025', 'MLB 2025']
RUNS = [f'9이닝 {r}점' for r in range(1, 11)]
SCALES = [0, 0.5, 1, 1.5, 2]                     # 현재 타자: KBO 2025 평균 타자의 볼넷·안타 비율에 곱하는 배수
FINE = [round(i * 0.05, 2) for i in range(41)]
OUTCOMES = pd.read_csv(DATA / 'mlb-bunt-outcomes-2015-2026.csv')

_d = pd.read_csv(KBO_TEAM_BATTING_2025).sum(numeric_only=True)
_mlb = json.load(open(DATA / 'sitval-input-mlb-2025.json'))['batter']


def kbo_counts(go_share=0.5):
    d = _d
    bb, hits, pa = d['BB'] + d['HBP'], d['H'], d['PA'] - d['SAC']
    bip = pa - bb - hits - d['SO']
    return {'bb': float(bb), '1B': float(hits - d['2B'] - d['3B'] - d['HR']), '2B': float(d['2B']), '3B': float(d['3B']),
            'hr': float(d['HR']), 'so': float(d['SO']), 'go': float(bip * go_share), 'fo': float(bip * (1 - go_share))}


def envs(go_share=0.5):
    """bunt.mjs에 넘길 환경 12개. 리그 2개 뒤에 득점 환경 10개"""
    return [{'name': 'KBO 2025', 'counts': kbo_counts(go_share)}, {'name': 'MLB 2025', 'counts': _mlb},
            *({'name': n, 'from': 'KBO 2025', 'target': float(r)} for r, n in enumerate(RUNS, 1))]


def breakeven(ops, delta):
    """delta가 양수에서 음수로 처음 바뀌는 OPS(이웃한 두 점 사이 직선). delta는 [단계] 또는 [표본, 단계]. 바뀌는 곳이 없으면 nan"""
    ops, m = np.asarray(ops, float), np.atleast_2d(np.asarray(delta, float))
    cross = (m[:, :-1] >= 0) & (m[:, 1:] < 0)
    i, row = cross.argmax(axis=1), np.arange(len(m))
    a, b = m[row, i], m[row, i + 1]
    with np.errstate(divide='ignore', invalid='ignore'):
        out = np.where(cross.any(axis=1), ops[i] + (ops[i + 1] - ops[i]) * a / (a - b), np.nan)
    return out if np.ndim(delta) == 2 else float(out[0])
