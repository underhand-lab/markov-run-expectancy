# 흡수 마르코프 연쇄 기대 득점 모델

야구 상태 전이를 흡수 마르코프 연쇄로 모델링해 상황별 기대 득점(RE24)을 계산하고, 번트의 손익을 실험한다. 계산 엔진은 [sit-val](https://github.com/underhand-lab/sit-val)의 sit-val-core 패키지다.

## 웹에서 보기

- 문서 사이트: https://underhand-lab.github.io/markov-run-expectancy/
- `main`에 push하면 [research-site](https://github.com/Easy-H/research-site)가 사이트를 다시 만든다. 사이트 설정은 `configure.yaml`에 있다.

## 기록

- [흡수 마르코프 연쇄로 야구 상황별 기대 득점 계산하기](흡수-마르코프-연쇄-기대-득점-모델.md): 개요. 질문, 가설, 모델 요약, 엔진에서 확인한 점, 실험 목록
  - [연구 자료](흡수-마르코프-연쇄-기대-득점-모델-연구-자료.md)
- [모델 검증](validation/흡수-마르코프-모델-검증.md): 리그 평균(KBO 2025)과 상태별 실제 RE24(MLB 2024·2025) 비교, 엔진 수정 뒤 재계산
- [번트 실험](bunt/번트-실험.md): 현재 타자와 다음 타자의 능력에 따른 번트의 손익
  - [데이터 검증](bunt/번트-실험-데이터-검증.md): 실제 번트 결과 분포를 넣은 재계산
- [타순 실험](lineup/타순-실험.md): 같은 아홉 타자의 최적 타순과 최악 타순

## 데이터

| 파일 | 내용 | 출처 |
| --- | --- | --- |
| [data/kbo-team-batting-2025.csv](data/kbo-team-batting-2025.csv) | 2025 KBO 팀 타격 기록(기본 기록 1·2 합본). 번트 실험과 KBO 모델 RE24의 입력 | [KBO 팀 타자 기록](https://www.koreabaseball.com/Record/Team/Hitter/Basic1.aspx) |
| [data/mlb-re24-actual-vs-sitval-2024-2025.csv](data/mlb-re24-actual-vs-sitval-2024-2025.csv) | MLB 2024·2025 정규시즌의 상태별 실제 기대 득점(`actual_re`), 같은 시즌 리그 타격을 넣은 sit-val 기본 주루값 모델(`sitval_default`), 상태별 타석 수(`pa`) | Retrosheet 타석 기록으로 계산 |
| `data/sitval-input-mlb-2024.json`, `data/sitval-input-mlb-2025.json` | 위 모델에 넣은 리그 타격 합계와 주루값 | Retrosheet 타석 기록으로 집계 |

- 실제 기대 득점은 1\~8회와 9회 초의 타석만 썼다(끝내기와 연장 승부치기 제외). 3아웃으로 끝나지 않은 이닝도 뺐다.
- 모델 입력에서 몸에 맞는 공은 볼넷에, 실책 출루는 아웃에 넣고 희생번트는 뺐다.
- 수집일은 2026-12-23\~24다. 모델 값은 sit-val-core v0.1.1로 2026-12-26에 다시 계산했다.
- The information used here was obtained free of charge from and is copyrighted by Retrosheet. Interested parties may contact Retrosheet at "www.retrosheet.org".

## 분석

```bash
cd analysis
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

- sit-val 엔진을 쓰는 스크립트는 node와 npm이 필요하다. 엔진 버전은 `sitval/package.json`에 고정돼 있다(지금 v0.1.1). 처음 실행할 때 `sitval/`에서 `npm install`을 자동으로 한다. 버전을 올리려면 `sitval/package.json`의 릴리스 주소를 바꾼다.
- 내려받은 원본(Retrosheet)은 `analysis/work/`(git 제외)에 쌓인다. 다른 곳을 쓰려면 `ANALYSIS_WORK` 환경 변수로 경로를 준다.

| 스크립트 | 하는 일 | 필요한 원본 |
| --- | --- | --- |
| `fetch/fetch-retrosheet.py 1990 2026` | Retrosheet 연도별 타석 기록(약 270MB) | 없음 |
| `build-retrosheet-pa.py 1990 2026` | 아래 스크립트의 입력(`work/retrosheet/pa.pkl`) 생성 | Retrosheet |
| `fetch/fetch-kbo-team-batting.py 2025` | KBO 팀 타격 기록 → `data/`에 바로 저장 | 없음 |
| `re24-vs-sitval.py 2024 2025` | 모델 검증: MLB 실제 RE24와 sit-val 모델 RE24 비교. 결과 표를 `data/`에 저장 | Retrosheet, sit-val |
| `bunt-outcome-re.py` | 번트 실험: 번트 결과 분포를 넣은 재계산 | Retrosheet, `data/`의 RE24 표 |
| `markov-kbo-re24.py [땅볼 비율]` | 모델 검증: KBO 2025 입력 모델 RE24와 타석당 득점 | sit-val |

- 2026-12-23의 번트 실험(KBO 2025 입력, 9인 타순에서 5·6번 타자만 바꾼 비교)은 스크립트가 남아 있지 않다. 설계는 [번트 실험](bunt/번트-실험.md)에 있다. 다시 돌리려면 `sitval/run.mjs`를 타자별 능력을 받도록 고쳐야 한다.
