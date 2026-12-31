# 흡수 마르코프 연쇄 기대 득점 모델

흔히 가장 뛰어난 타자는 4번에 두는 것이 효과적이라고 한다. 반면 세이버메트릭스는 강한 2번 타자를 주장한다. 그런데 그런 주장은 어떻게 검증된 것일까?

이 질문에서 출발해 야구의 기대 득점을 계산하는 방법을 조사했고, 다른 사람도 직접 실험할 수 있도록 [sit-val](https://github.com/underhand-lab/sit-val)을 개발했다. 이후 기존에 알려진 야구 전략들을 직접 검증하고, 조건에 따라 결과가 어떻게 달라지는지 확인한 실험들을 이곳에 모았다.

**MLB에서 나온 통념이 KBO와 사회인 야구에서도 통하는가?**

- 특정 사회인 리그를 재현한 것이 아니라, 득점 수준과 타자 구성 등을 바꿔 가며 기존 통념이 어디까지 유지되는지 살펴보았다.
- 실책과 도루가 많은 환경은 번트 실험의 일부에서만 다뤘고, 타순 실험에서는 다루지 않았다.

야구 상태 전이를 흡수 마르코프 연쇄로 모델링해 상황별 기대 득점(RE24)을 계산하고, 번트의 손익을 실험한다. 계산 엔진은 [sit-val](https://github.com/underhand-lab/sit-val)의 sit-val-core 패키지다.

## 웹에서 보기

- 문서 사이트: https://underhand-lab.github.io/markov-run-expectancy/
- `main`에 push하면 [outpost](https://github.com/chess-freak/outpost)가 사이트를 다시 만든다.
  - 사이트 설정은 `configure.yaml`에 있다.

## 기록

- [흡수 마르코프 연쇄 기대 득점 모델: 실험 결과](흡수-마르코프-연쇄-기대-득점-모델.md): 첫 화면, 실험 결과 요약
- [모델과 검증](model/README.md): 모델 요약, 실제 기록과의 비교, 결과를 읽는 범위
- [번트 실험](bunt/번트-실험.md)(종합)
  - [실제 리그(KBO·MLB)](bunt/league/README.md): KBO 2025, MLB 2025에서 현재 타자의 생산성(OPS .000\~1.552, KBO 2025 평균 타자의 볼넷·안타 0\~2배)별 번트의 기대 득점·득점 확률 변화
    - [환경별 상세 표](bunt/league/환경별-상세.md)
  - [득점 환경(9이닝 1\~10점)](bunt/runs/README.md): 9이닝 기대 득점을 1점부터 10점까지 바꾼 열 환경에서 한 같은 계산
    - [환경별 상세 표](bunt/runs/환경별-상세.md), [30점 환경까지 늘려 보기](bunt/runs/30점-환경.md)
  - [불확실성과 민감도](bunt/uncertainty/README.md): 번트 결과 분포 재표집 95% 구간, 주루·땅볼 비중 민감도
  - [타자가 자주 살 때(사회인 야구 등)](bunt/타자가-자주-살-때.md)
  - [수비가 약할 때(실책이 많은 리그)](bunt/수비가-약할-때.md)
  - [도루가 쉬울 때](bunt/도루가-쉬울-때.md)
- 타순 실험
  - [공통 방법](lineup/방법.md): 모델, 탐색, 계산 조건, 용어
  - 실제 선수
    - [실제 기록 기준](lineup/players/실제-기록-기준.md)(요약): KBO 2025 10개 구단의 최선·최악 타순, 전체 타순의 득점 분포, 타석수순의 위치, 선수별 주루, 실력 분산, 표본오차
    - [짧은 경기](lineup/players/짧은-경기.md): 같은 타선을 1·3·5·7·9이닝으로 계산하면 최선 타순이 달라지는가
    - [생산성 배율](lineup/players/생산성-배율/README.md)(요약): 팀 타선의 수준을 리그 평균의 ×0.25\~×4로 바꿨을 때 최선·최악 타순이 바뀌는가
      - 삼성 추가 실험: 생산성 배율 [실제 기록 기준](lineup/players/생산성-배율/삼성-실제-기록-기준.md), [리그 환경 기준](lineup/players/생산성-배율/삼성-리그-환경-기준.md)
    - [데이터·주루 추정·검증](lineup/players/방법.md): 설정, 용어, 주루값 뽑기, 검증, 한계
    - KBO 2025 구단별: [KIA](lineup/players/2025/KIA/README.md), [KT](lineup/players/2025/KT/README.md), [LG](lineup/players/2025/LG/README.md), [NC](lineup/players/2025/NC/README.md), [SSG](lineup/players/2025/SSG/README.md), [두산](lineup/players/2025/두산/README.md), [롯데](lineup/players/2025/롯데/README.md), [삼성](lineup/players/2025/삼성/README.md), [키움](lineup/players/2025/키움/README.md), [한화](lineup/players/2025/한화/README.md)
  - [가상 타선](lineup/synthetic/README.md): 실제 선수의 기록을 쓰지 않는 실험
    - [타순 자리의 중요도](lineup/synthetic/타순-자리-중요도.md): 평균 타선의 한 자리만 바꿨을 때 자리마다 기대 득점이 얼마나 변하는가
    - [출루율과 장타율의 자리별 중요도](lineup/synthetic/타순-출루율-장타율-중요도.md): 출루율만, 장타율만 올릴 때 중요한 자리가 어떻게 다른가
    - [출루형과 장타형의 자리](lineup/synthetic/타순-출루형-장타형.md): OPS가 같은 두 유형의 타자가 자리마다 어떻게 다른가
    - [타순 자리의 평균 순위](lineup/synthetic/타순-자리-평균-순위.md): 뽑은 타선 5,000개의 최선 타순에서 어느 자리에 좋은 타자가 서는가
    - [사회인형 타선](lineup/synthetic/사회인형-타순.md): 에이스 한두 명이 있는 팀은 몇 번에 세워야 하는가
- 부록(2026-12-26까지의 기록을 그대로 옮김)
  - [모델과 가설](appendix/모델과-가설.md), [모델 검증](appendix/모델-검증.md)
  - [번트 실험: 처음 실험](appendix/번트-실험-초기.md), [데이터 검증](appendix/번트-실험-초기-데이터-검증.md)
  - [번트 실험: 타율 기준](appendix/번트-실험-타율.md): 타자 단계를 타율(.000\~.400)로 나눈 처음 결과
  - [타순 실험: sit-val 앱으로 한 실험](appendix/타순-실험-앱.md)
- [연구 자료](흡수-마르코프-연쇄-기대-득점-모델-연구-자료.md)

## 데이터

- 여러 실험이 함께 쓰는 입력은 [data](data/)에 둔다.
- 실험 결과 표와 그래프는 그 실험 폴더의 `data/`와 `charts/`에 둔다.
  - 타순 실험은 연도별로 묶어 10개 구단을 합친 표를 `lineup/players/2025/data/`에, 구단별 문서와 그래프를 `lineup/players/2025/<구단>/`에 둔다.
- 모든 표의 열 설명은 [datapackage.json](datapackage.json)에 있다([Frictionless Data Package](https://specs.frictionlessdata.io/data-package/) 형식).

### 여러 실험이 함께 쓰는 입력

| 파일 | 내용 | 출처 |
| --- | --- | --- |
| [data/kbo-2025-league-average.csv](data/kbo-2025-league-average.csv) | KBO 2025 리그 평균 타자의 타석 결과 확률. 번트 실험, 생산성 배율 실험, KBO 모델 RE24의 입력 | [KBO 팀 타자 기록](https://www.koreabaseball.com/Record/Team/Hitter/Basic1.aspx)으로 계산 |
| `data/sitval-input-mlb-2024.json`, `data/sitval-input-mlb-2025.json` | 위 모델에 넣은 리그 타격 합계와 주루값 | Retrosheet 타석 기록으로 집계 |
| [data/mlb-bunt-outcomes-2015-2026.csv](data/mlb-bunt-outcomes-2015-2026.csv) | MLB 2015\~2026 1\~8회 무사 1루 번트 타구 3,671개의 결과 상태(아웃, 주자, 득점) 분포 | Retrosheet 타석 기록으로 집계 |
| [data/kbo-2025-lineup-players.csv](data/kbo-2025-lineup-players.csv) | 타순 실험에 쓴 KBO 2025 구단별 타석 상위 9명의 타석 결과 확률과 팀 내 순위 | [KBO 선수 타자 기록](https://www.koreabaseball.com/Record/Player/HitterBasic/Basic1.aspx)으로 계산 |

### 번트 실험

| 파일 | 내용 | 출처 |
| --- | --- | --- |
| [bunt/league/data/bunt-league.csv](bunt/league/data/bunt-league.csv) | 실제 리그(KBO 2025, MLB 2025): 타자 생산성(OPS)별 강공과 번트(항상 성공, 실패 제외, 전원 생존, 실제 분포)의 기대 득점과 득점 확률 | 모델 계산 |
| [bunt/league/data/bunt-league-fine.csv](bunt/league/data/bunt-league-fine.csv) | 실제 리그(KBO 2025, MLB 2025): 같은 계산을 볼넷·안타 배수 0\~2, 0.05 간격으로 한 결과(그래프와 OPS 슬라이더) | 모델 계산 |
| [bunt/league/data/bunt-league-env-average.csv](bunt/league/data/bunt-league-env-average.csv) | 실제 리그(KBO 2025, MLB 2025): 각 환경의 평균 타자 OPS에서의 번트 손익(그래프의 ◆) | 모델 계산 |
| [bunt/league/data/bunt-league-breakeven.csv](bunt/league/data/bunt-league-breakeven.csv) | 실제 리그(KBO 2025, MLB 2025): 환경별로 번트가 손해로 바뀌는 OPS | 모델 계산 |
| [bunt/league/data/bunt-safe-rate.csv](bunt/league/data/bunt-safe-rate.csv) | 실제 리그(KBO 2025) 평균 타자: 번트 실패 비율별로 번트가 이득이 되는 타자 생존 비율 | 모델 계산 |
| [bunt/league/data/bunt-weak-defense.csv](bunt/league/data/bunt-weak-defense.csv) | 실제 리그(KBO 2025) 평균 타자: 실책 출루를 넣었을 때 번트가 이득이 되는 타자 생존 비율(득점을 맞춘 비교 포함) | 모델 계산 |
| [bunt/league/data/bunt-steal.csv](bunt/league/data/bunt-steal.csv), [bunt/league/data/bunt-steal-breakeven.csv](bunt/league/data/bunt-steal-breakeven.csv) | KBO 2025와 9이닝 1\~10점 환경: 도루 성공률별 강공, 번트, 도루 후 강공의 값과, 도루에 필요한 성공률 | 모델 계산 |
| [bunt/runs/data/bunt-runs.csv](bunt/runs/data/bunt-runs.csv) | 득점 환경(9이닝 1\~10점): 타자 생산성(OPS)별 강공과 번트(항상 성공, 실패 제외, 전원 생존, 실제 분포)의 기대 득점과 득점 확률 | 모델 계산 |
| [bunt/runs/data/bunt-runs-fine.csv](bunt/runs/data/bunt-runs-fine.csv) | 득점 환경(9이닝 1\~10점): 같은 계산을 볼넷·안타 배수 0\~2, 0.05 간격으로 한 결과(그래프와 OPS 슬라이더) | 모델 계산 |
| [bunt/runs/data/bunt-runs-env-average.csv](bunt/runs/data/bunt-runs-env-average.csv) | 득점 환경(9이닝 1\~10점): 각 환경의 평균 타자 OPS에서의 번트 손익(그래프의 ◆) | 모델 계산 |
| [bunt/runs/data/bunt-runs-breakeven.csv](bunt/runs/data/bunt-runs-breakeven.csv) | 득점 환경(9이닝 1\~10점): 환경별로 번트가 손해로 바뀌는 OPS | 모델 계산 |
| [bunt/runs/data/bunt-runs-extended.csv](bunt/runs/data/bunt-runs-extended.csv) | 득점 환경(9이닝 1\~30점): 환경 평균 타자의 번트(실패 제외, 전원 생존) 손익과 손익이 바뀌는 OPS | 모델 계산 |
| [bunt/uncertainty/data/uncertainty-bunt.csv](bunt/uncertainty/data/uncertainty-bunt.csv), [bunt/uncertainty/data/uncertainty-bunt-breakeven.csv](bunt/uncertainty/data/uncertainty-bunt-breakeven.csv), [bunt/uncertainty/data/sensitivity-bunt.csv](bunt/uncertainty/data/sensitivity-bunt.csv) | 번트 실험의 95% 구간(번트 결과 분포 재표집)과 손익이 바뀌는 OPS의 민감도(주루, 땅볼 비중) | 모델 계산 |

### 타순 실험

| 파일 | 내용 | 출처 |
| --- | --- | --- |
| [lineup/players/2025/data/kbo-2025-lineup-extremes.csv](lineup/players/2025/data/kbo-2025-lineup-extremes.csv) | 타순 실험 결과: 구단별 최선·최악 타순과 9이닝 기대 득점, sit-val 앱 타순 찾기(v0.1.1) 결과 | 모델 계산 |
| [lineup/players/2025/data/kbo-2025-lineup-rank.csv](lineup/players/2025/data/kbo-2025-lineup-rank.csv), [lineup/players/2025/data/kbo-2025-player-solo-default.csv](lineup/players/2025/data/kbo-2025-player-solo-default.csv) | 타순 실험: 최선·최악 타순의 자리별 선수와 팀 내 생산성 순위, 선수 실력(sit-val 기본 주루) | 모델 계산 |
| [lineup/players/2025/data/lineup-benchmarks.csv](lineup/players/2025/data/lineup-benchmarks.csv), [lineup/players/2025/data/lineup-distribution.csv](lineup/players/2025/data/lineup-distribution.csv), [lineup/players/2025/data/lineup-histogram.csv](lineup/players/2025/data/lineup-histogram.csv), [lineup/players/2025/data/lineup-density.csv](lineup/players/2025/data/lineup-density.csv) | 타순 실험(득점 분포): 비교 타순(타석수순, 경기수순, OPS순 등)의 위치, 구단별 분포와 정규분포 | 모델 계산 |
| [lineup/players/2025/data/lineup-slots.csv](lineup/players/2025/data/lineup-slots.csv) | 타순 실험(득점 분포): 상·하위 타순의 선수별 자리 비율과 자리 고정 손실 | 모델 계산 |
| [lineup/players/2025/data/lineup-stability.csv](lineup/players/2025/data/lineup-stability.csv) | 타순 실험(득점 분포): 선수 타석을 다시 뽑은 최선·타석수순·경기수순·OPS순의 차이 | 모델 계산 |
| [lineup/players/2025/data/run-manifest.json](lineup/players/2025/data/run-manifest.json) | 타순 실험(득점 분포): 입력·결과 해시, 엔진 버전, 설정, 검증 값 | 모델 계산 |
| [lineup/players/2025/data/kbo-2025-runner-league.json](lineup/players/2025/data/kbo-2025-runner-league.json) | KBO 2025 리그 공통 주루값(sit-val RunnerStats 항목) | 네이버 스포츠 문자중계로 집계 |
| [lineup/players/2025/data/kbo-2025-runner-players.csv](lineup/players/2025/data/kbo-2025-runner-players.csv) | KBO 2025 선수별 주루 기회·횟수와 축소 추정한 주루값 | 네이버 스포츠 문자중계로 집계 |
| [lineup/players/2025/data/kbo-2025-lineup-runner.csv](lineup/players/2025/data/kbo-2025-lineup-runner.csv) | 타순 실험(선수별 주루) 결과: 리그 공통·선수별 주루의 최선·최악 타순, 이전 탐색(v0.1.1) 결과, 맞바꾸기 확인 | 모델 계산 |
| [lineup/synthetic/data/slot-importance.csv](lineup/synthetic/data/slot-importance.csv) | 타순 실험(가상 타선): 타순 자리마다 한 타자를 바꿨을 때의 9이닝 기대 득점 변화 | 모델 계산 |
| [lineup/synthetic/data/slot-obp-slg.csv](lineup/synthetic/data/slot-obp-slg.csv) | 타순 실험(가상 타선): 자리마다 출루율만, 장타율만 올렸을 때의 9이닝 기대 득점 변화 | 모델 계산 |
| [lineup/synthetic/data/slot-type.csv](lineup/synthetic/data/slot-type.csv) | 타순 실험(가상 타선): 같은 OPS의 출루형·균형형·장타형 타자를 자리마다 넣은 9이닝 기대 득점 | 모델 계산 |
| [lineup/synthetic/data/slot-pair.csv](lineup/synthetic/data/slot-pair.csv) | 타순 실험(가상 타선): 출루형 1명과 장타형 1명을 두는 72가지 자리 조합 | 모델 계산 |
| [lineup/synthetic/data/slot-rank.csv](lineup/synthetic/data/slot-rank.csv), [lineup/synthetic/data/slot-rank-check.csv](lineup/synthetic/data/slot-rank-check.csv) | 타순 실험(가상 타선): 뽑은 타선의 자리별 평균 순위와, 빠른 탐색을 전수 결과와 대조한 표 | 모델 계산 |
| [lineup/players/2025/data/kbo-2025-lineup-dispersion.csv](lineup/players/2025/data/kbo-2025-lineup-dispersion.csv) | 타순 실험: 구단별 선수 실력 분산(실력·출루율·장타율 표준편차, 실력 엔트로피·유효 선수 수)과 최선·최악 차이 | 모델 계산 |
| [lineup/players/2025/data/kbo-2025-player-solo-re.csv](lineup/players/2025/data/kbo-2025-player-solo-re.csv) | 타순 실험의 선수 실력: 그 선수 9명 타선의 9이닝 기대 득점 | 모델 계산 |
| [lineup/players/2025/data/uncertainty-lineup-gap.csv](lineup/players/2025/data/uncertainty-lineup-gap.csv), [lineup/players/2025/data/uncertainty-dispersion-corr.csv](lineup/players/2025/data/uncertainty-dispersion-corr.csv) | 타순 실험의 최선 - 최악 차이 95% 구간(선수 타석 재표집), 실력 분산과의 상관 구간·p값·Holm 보정 | 모델 계산 |
| [lineup/players/2025/data/samsung-2025-lineup-scale.csv](lineup/players/2025/data/samsung-2025-lineup-scale.csv), [lineup/players/2025/data/samsung-2025-lineup-scale-players.csv](lineup/players/2025/data/samsung-2025-lineup-scale-players.csv) | 타순 실험(생산성 배율): 배율별 최선·최악 타순과 선수 순위 | 모델 계산 |
| [lineup/players/2025/data/samsung-2025-lineup-scale-league.csv](lineup/players/2025/data/samsung-2025-lineup-scale-league.csv), [lineup/players/2025/data/samsung-2025-lineup-scale-players-league.csv](lineup/players/2025/data/samsung-2025-lineup-scale-players-league.csv) | 타순 실험(리그 환경 기준 생산성 배율): 같은 표, 리그 평균 수준을 ×1로 | 모델 계산 |
| [lineup/players/2025/data/kbo-2025-lineup-scale-league.csv](lineup/players/2025/data/kbo-2025-lineup-scale-league.csv), [lineup/players/2025/data/kbo-2025-lineup-scale-league-rank.csv](lineup/players/2025/data/kbo-2025-lineup-scale-league-rank.csv) | 타순 실험(리그 환경 기준 생산성 배율, 10개 구단): 구단·배율별 최선·최악 타순과 자리별 생산성 순위 | 모델 계산 |
| [lineup/players/2025/data/kbo-2025-lineup-innings.csv](lineup/players/2025/data/kbo-2025-lineup-innings.csv), [lineup/players/2025/data/kbo-2025-lineup-innings-rank.csv](lineup/players/2025/data/kbo-2025-lineup-innings-rank.csv), [lineup/players/2025/data/kbo-2025-lineup-innings-ace.csv](lineup/players/2025/data/kbo-2025-lineup-innings-ace.csv), [lineup/synthetic/data/slot-innings.csv](lineup/synthetic/data/slot-innings.csv) | 타순 실험(짧은 경기): 이닝 수별 최선·최악 타순, 자리별 선수, 팀 1위 타자 고정 손실, 가상 타선의 자리별 변화 | 모델 계산 |
| [lineup/synthetic/data/amateur-env.csv](lineup/synthetic/data/amateur-env.csv), [lineup/synthetic/data/amateur-slot.csv](lineup/synthetic/data/amateur-slot.csv), [lineup/synthetic/data/amateur-ace.csv](lineup/synthetic/data/amateur-ace.csv), [lineup/synthetic/data/amateur-check.csv](lineup/synthetic/data/amateur-check.csv) | 타순 실험(사회인형 타선): 환경, 최고 타자의 자리와 고정 손실, 에이스만 다른 타선, 전수 대조 | 모델 계산 |

### 모델과 검증

| 파일 | 내용 | 출처 |
| --- | --- | --- |
| [model/data/runner-rates-mlb.csv](model/data/runner-rates-mlb.csv) | MLB 2024·2025 주루값의 sit-val 기본값과 실측값 | Retrosheet 타석 기록으로 계산 |
| [model/data/runner-actual-runs.csv](model/data/runner-actual-runs.csv) | 주루값과 실책 출루 처리를 바꿨을 때의 타석당 득점(MLB 2024·2025, KBO 2025) | 모델 계산 |

### 부록

| 파일 | 내용 | 출처 |
| --- | --- | --- |
| [appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv](appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv) | MLB 2024·2025 정규시즌의 상태별 실제 기대 득점(`actual_re`), 같은 시즌 리그 타격을 넣은 sit-val 기본 주루값 모델(`sitval_default`), 상태별 타석 수(`pa`) | Retrosheet 타석 기록으로 계산 |
| [appendix/data/bunt-by-batting-average.csv](appendix/data/bunt-by-batting-average.csv) | 부록 번트 실험(타율 기준) 결과: 환경·타율별 결과와 각 단계의 OPS | 모델 계산 |

### 자료를 만든 방식

- 실제 기대 득점은 1\~8회와 9회 초의 타석만 썼다(끝내기와 연장 승부치기 제외).
- 3아웃으로 끝나지 않은 이닝도 뺐다.
- 모델 입력에서 몸에 맞는 공은 볼넷에, 실책 출루는 아웃에 넣고 희생번트는 뺐다.
- 수집일은 2026-12-23\~24다.
- 모델 값은 sit-val-core v0.1.1로 2026-12-26에 다시 계산했다.
- The information used here was obtained free of charge from and is copyrighted by Retrosheet. Interested parties may contact Retrosheet at "www.retrosheet.org".

## 분석

```bash
python3 -m venv analysis/.venv && analysis/.venv/bin/pip install -r analysis/requirements.txt
```

- sit-val 엔진을 쓰는 스크립트는 node와 npm이 필요하다.
  - 엔진 버전은 `analysis/sitval/package.json`에 고정돼 있다(지금 v0.1.1).
  - 처음 실행할 때 `analysis/sitval/`에서 `npm install`을 자동으로 한다.
  - 버전을 올리려면 `analysis/sitval/package.json`의 릴리스 주소를 바꾼다.
- 내려받은 원본(Retrosheet)은 `analysis/work/`(git 제외)에 쌓인다.
  - 다른 곳을 쓰려면 `ANALYSIS_WORK` 환경 변수로 경로를 준다.
- KBO 기록실 기록과 네이버 스포츠 문자중계는 원본과 받는 스크립트를 공개하지 않는다.
  - 선수 표에는 타석 결과 확률(소수 일곱째 자리)과 순위만, 리그 표에는 리그 평균 확률만 있다.
    - 확률을 이 자릿수로 공개하면 많은 선수의 타석 수를 거꾸로 추정할 수 있다.
    - 자릿수를 줄이면 생산성 배율 실험의 타순 값이 0.0001점 넘게 달라져 결과를 재현할 수 없다.
  - 타석 수나 기록실의 출루율·장타율이 있어야 하는 `lineup/scripts/dispersion.py`, `lineup/scripts/uncertainty.py`, `lineup/scripts/distribution-stability.py`와 표를 만드는 `analysis/build-kbo-inputs.py`는 `analysis/work/kbo/`의 원본이 있어야 돈다.
  - 주루값을 새로 뽑는 `lineup/scripts/runner-profiles.py`는 문자중계 원본이 있어야 돈다.
  - 나머지 타순·번트 스크립트는 저장소의 표만으로 다시 돌릴 수 있다.
- 스크립트는 실험 폴더의 `scripts/`(`bunt/scripts/`, `lineup/scripts/`, `model/scripts/`, `appendix/scripts/`)에 두고, 여러 실험이 함께 쓰는 코드는 `analysis/`에 둔다.
  - 아래 경로와 명령은 저장소 맨 위에서 실행할 때 기준이다(예: `analysis/.venv/bin/python bunt/scripts/by-ops.py`).
  - 공통 코드: `paths.py`(경로), `kbo.py`(KBO 입력 읽기), `sitval_engine.py`(엔진 호출), `stats.py`(신뢰구간, 순위 상관, 순열 검정, Holm 보정, 다항 재표집. 난수 시드 고정).
  - 번트 실험의 환경, 타자 단계, 번트 결과 분포는 `bunt/scripts/envs.py`에 있다.
  - node로 도는 계산(`.mjs`)은 엔진 패키지를 함께 쓰므로 모두 `analysis/sitval/`에 둔다.

### 공통(`analysis/`)

| 스크립트 | 하는 일 | 필요한 원본 |
| --- | --- | --- |
| `analysis/fetch/fetch-retrosheet.py 1990 2026` | Retrosheet 연도별 타석 기록(약 270MB) | 없음 |
| `analysis/build-retrosheet-pa.py 1990 2026` | 원본이 Retrosheet인 스크립트의 입력(`work/retrosheet/pa.pkl`) 생성 | Retrosheet |
| `analysis/build-kbo-inputs.py` | KBO 기록실 원본에서 공개 입력 표(선수 확률·순위, 리그 평균 확률)를 만든다 | `work/kbo/`의 KBO 기록실 원본(공개하지 않음) |
| `analysis/check-reproduce.py [기준 커밋]` | 재현 검사: 저장소의 CSV를 기준 커밋(기본 `HEAD`)의 것과 비교하고 `datapackage.json`의 열 설명을 확인한다 | git |

### 번트 실험(`bunt/scripts/`)

| 스크립트 | 하는 일 | 필요한 원본 |
| --- | --- | --- |
| `bunt/scripts/by-ops.py` | 번트 실험: 실제 리그와 득점 환경(9이닝 1\~10점)의 타자 생산성(OPS)별 번트 손익. 결과를 `bunt/league/data/`와 `bunt/runs/data/`에 저장 | `data/`의 리그 평균 확률·합계와 번트 결과 분포, sit-val |
| `bunt/scripts/amateur.py` | 번트 실험: 번트가 이득이 되는 타자 생존 비율과 9이닝 1\~30점 환경. 결과를 `bunt/league/data/`와 `bunt/runs/data/`에 저장 | `data/`의 리그 평균 확률·합계와 번트 결과 분포, sit-val |
| `bunt/scripts/weak-defense.py` | 번트 실험: 실책 출루를 넣었을 때의 타자 생존 비율과 득점을 맞춘 비교. 결과를 `bunt/league/data/`에 저장 | `data/`의 리그 평균 확률과 번트 결과 분포, sit-val |
| `bunt/scripts/steal.py` | 번트 실험: 도루 후 강공과 강공·번트의 비교. 결과를 `bunt/league/data/`에 저장 | `data/`의 리그 평균 확률과 번트 결과 분포, sit-val |
| `bunt/scripts/uncertainty.py` | 번트 실험의 95% 구간과 민감도(1분 남짓, 난수 시드 고정). 결과를 `bunt/uncertainty/data/`에 저장 | `data/`의 리그 평균 확률·합계와 번트 결과 분포, 리그 공통 주루값, sit-val |
| `bunt/scripts/mlb-outcomes.py` | 번트 실험의 MLB 번트 타구 결과 분포 → `data/` | Retrosheet |

### 타순 실험(`lineup/scripts/`)

| 스크립트 | 하는 일 | 필요한 원본 |
| --- | --- | --- |
| `lineup/scripts/extremes.py` | 타순 실험: 구단별 9! 타순 전수 계산(구단당 약 2분). 결과를 `lineup/players/2025/data/`에 저장 | `data/`의 선수 표, sit-val |
| `lineup/scripts/distribution.py [--reuse]` | 타순 실험(득점 분포): 구단별 9! 타순 값을 모두 남겨 분포와 선수별 자리를 낸다(6코어에서 5\~20분). 순열별 값은 `work/lineup-distribution/`에, 나머지는 `lineup/players/2025/data/`에 저장. `--reuse`는 저장해 둔 순열별 값을 다시 쓴다 | `data/`의 선수 표, `lineup/scripts/extremes.py` 결과(대조용), sit-val |
| `lineup/scripts/distribution-stability.py` | 타순 실험(득점 분포): 선수 타석을 다시 뽑아 최선·타석수순·경기수순·OPS순을 비교한다(1분 남짓, 난수 시드 고정) | `lineup/scripts/distribution.py` 결과, sit-val, `work/kbo/`의 KBO 기록실 원본(공개하지 않음) |
| `lineup/scripts/team-pages.py` | 타순 실험: 결과 표에서 구단별 문서와 그래프(`lineup/players/2025/<구단>/`)를 만든다. 계산은 하지 않는다 | `lineup/players/2025/data/`의 표 |
| `lineup/scripts/rank.py` | 타순 실험: 최선·최악 타순에 팀 내 생산성 순위를 붙이고 자리별 평균을 낸다 | `data/`의 선수 표, 최선·최악 타순과 선수 실력(`lineup/scripts/dispersion.py` 결과), sit-val |
| `lineup/scripts/slot.py` | 타순 실험(가상 타선): 타순 자리의 중요도 (출루형·장타형, 출루율·장타율 포함) → `lineup/synthetic/data/` | `data/`의 리그 평균 확률과 선수 표, sit-val |
| `lineup/scripts/slot-rank.py` | 타순 실험(가상 타선): 타선 5,000개의 자리별 평균 순위(6코어에서 3시간쯤, 난수 시드 고정) → `lineup/synthetic/data/` | `data/`의 선수 표, `lineup/scripts/extremes.py` 결과(대조용), sit-val |
| `lineup/scripts/amateur-order.py` | 타순 실험(사회인형 타선): 12개 환경의 최선 타순과 최고 타자의 자리(6코어에서 2\~3시간, 난수 시드 고정) → `lineup/synthetic/data/` | `data/`의 선수 표, sit-val |
| `lineup/scripts/runner-profiles.py` | 타순 실험(선수별 주루): 문자중계에서 리그·선수별 주루값을 뽑아 `lineup/players/2025/data/`에 저장 | `work/kbo-relay/`의 2025 문자중계(공개하지 않음) |
| `lineup/scripts/runner.py` | 타순 실험(선수별 주루): 구단별 최선·최악 타순. `SITVAL_CORE`로 sit-val `ccc1384` 이후 번들을 넘긴다 | 위 주루값, sit-val |
| `lineup/scripts/dispersion.py` | 타순 실험: 구단별 선수 실력 분산과 최선·최악 차이 비교 | 위 두 타순 결과, sit-val, `work/kbo/`의 KBO 기록실 원본(공개하지 않음) |
| `lineup/scripts/uncertainty.py` | 타순 실험의 신뢰구간, 상관 검정과 비교 횟수 보정(1분 남짓, 난수 시드 고정). 결과를 `lineup/players/2025/data/`에 저장 | `lineup/scripts/extremes.py`와 `lineup/scripts/dispersion.py`의 결과, sit-val, `work/kbo/`의 KBO 기록실 원본(공개하지 않음) |
| `lineup/scripts/scale.py [league]` | 타순 실험(생산성 배율): 삼성 9명의 생산성 배율별 최선·최악 타순. `league`를 주면 리그 평균 수준을 ×1로 둔다 | `data/`의 선수 능력, sit-val |
| `lineup/scripts/scale-league.py` | 타순 실험(리그 환경 기준 생산성 배율, 10개 구단): 구단 10개 × 배율 5개의 9! 전수 계산(6코어에서 1시간 남짓) | `data/`의 선수 능력, sit-val |
| `lineup/scripts/innings.py` | 타순 실험(짧은 경기): 구단별 9! 타순을 1·3·5·7·9이닝으로 계산(6코어에서 8분쯤) | `data/`의 선수 표, `lineup/scripts/extremes.py`와 `lineup/scripts/rank.py` 결과, sit-val |

### 모델과 검증(`model/scripts/`)

| 스크립트 | 하는 일 | 필요한 원본 |
| --- | --- | --- |
| `model/scripts/runner-actual.py` | 주루값을 실측으로 바꿨을 때의 타석당 득점. 결과를 `model/data/`에 저장 | Retrosheet 2024·2025, `data/`의 입력, KBO 리그 공통 주루값, sit-val |

### 부록(`appendix/scripts/`)

| 스크립트 | 하는 일 | 필요한 원본 |
| --- | --- | --- |
| `appendix/scripts/re24-vs-sitval.py 2024 2025` | 부록 모델 검증: MLB 실제 RE24와 sit-val 모델 RE24 비교. 결과 표를 `appendix/data/`에 저장 | Retrosheet, sit-val |
| `appendix/scripts/bunt-outcome-re.py` | 부록 번트 처음 실험: 번트 결과 분포를 넣은 재계산 | Retrosheet, `appendix/data/`의 RE24 표 |
| `appendix/scripts/markov-kbo-re24.py [땅볼 비율]` | 부록 모델 검증: KBO 2025 입력 모델 RE24와 타석당 득점 | `data/`의 리그 평균 확률, sit-val |
| `appendix/scripts/bunt-by-batting-average.py` | 부록 번트 실험(타율 기준): 환경·타율별 번트 손익. 결과를 `appendix/data/`에 저장 | `data/`의 리그 평균 확률·합계와 번트 결과 분포, sit-val |

### 그래프와 재현 검사

- 그래프: 문서의 그래프는 실험 폴더마다 있는 `charts/`의 Vega-Lite 파일(`.vl.json`)이고, 같은 실험 폴더 `data/`의 표를 그대로 읽는다.
  - 일본어판(`.ja.vl.json`)과 영어판(`.en.vl.json`) 그래프는 `analysis/translate-charts.py`가 한국어판에서 만든다.
  - 사이트 빌더는 코드를 실행하지 않으므로 그래프에 필요한 값(예: ◆ 위치)은 스크립트가 미리 표로 만든다.
- 재현 검사: `.github/workflows/reproduce.yml`이 `analysis/`, 실험 폴더의 `scripts/`, 표(`data/`, 실험 폴더의 `data/`)가 바뀐 push마다 빠른 계산(번트, 번트 불확실성, 선수 순위)을 다시 돌려 `analysis/check-reproduce.py`로 커밋된 표와 비교한다.
  - 허용 오차는 결정적 계산 1e-4, 재표집 구간 0.01이다.
  - 타순 전수 탐색까지 다시 돌리려면 Actions에서 `full`을 켜고 수동 실행한다(2시간 안팎).
  - 기록실·문자중계·Retrosheet 원본이 필요한 스크립트와 `lineup/scripts/runner.py`는 돌리지 않는다.
- 2026-12-23의 번트 실험(KBO 2025 입력, 9인 타순에서 5·6번 타자만 바꾼 비교)은 스크립트가 남아 있지 않다.
  - 설계는 [번트 실험: 처음 실험](appendix/번트-실험-초기.md)에 있다.
  - 다시 돌리려면 `analysis/sitval/run.mjs`를 타자별 능력을 받도록 고쳐야 한다.
