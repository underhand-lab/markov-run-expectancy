# 吸収マルコフ連鎖による期待得点モデル

一般に、最も優れた打者は4番に置くのが効果的だと言われる。一方、セイバーメトリクスは強打の2番打者を主張する。では、そうした主張はどのように検証されたのだろうか。

この問いから出発して野球の期待得点を計算する方法を調べ、ほかの人も自分で実験できるように [sit-val](https://github.com/underhand-lab/sit-val) を開発した。その後、よく知られた野球の戦術を自ら検証し、条件によって結果がどう変わるかを確かめた実験をここにまとめた。

**MLB で生まれた通説は KBO や草野球でも通用するのか？**

- 特定の草野球リーグを再現したのではなく、得点水準や打者の構成などを変えながら、従来の通説がどこまで保たれるかを調べた。
- 失策や盗塁の多い環境はバント実験の一部でだけ扱い、打順実験では扱っていない。

野球の状態遷移を吸収マルコフ連鎖でモデル化して状況別の期待得点（RE24）を計算し、バントの損益を実験する。計算エンジンは [sit-val](https://github.com/underhand-lab/sit-val) の sit-val-core パッケージである。

## ウェブで読む

- 文書サイト：https://underhand-lab.github.io/markov-run-expectancy/
- `main` に push すると [outpost](https://github.com/chess-freak/outpost) がサイトを作り直す。
  - サイトの設定は `configure.yaml` にある。

## 記録

- [吸収マルコフ連鎖による期待得点モデル：実験結果](흡수-마르코프-연쇄-기대-득점-모델.md)：トップページ、実験結果の要約
- [モデルと検証](model/README.md)：モデルの要約、実際の記録との比較、結果を読める範囲
- [バント実験](bunt/번트-실험.md)（まとめ）
  - [実際のリーグ（KBO・MLB）](bunt/league/README.md)：KBO 2025 と MLB 2025 で、打席の打者の生産性（OPS .000\~1.552、KBO 2025 平均打者の四球・安打の0\~2倍）ごとのバントによる期待得点・得点確率の変化
    - [環境別の詳細表](bunt/league/환경별-상세.md)
  - [得点環境（9イニング1\~10点）](bunt/runs/README.md)：9イニングの期待得点を1点から10点まで変えた10の環境で行った同じ計算
    - [環境別の詳細表](bunt/runs/환경별-상세.md), [30点の環境まで広げる](bunt/runs/30점-환경.md)
  - [不確実性と感度](bunt/uncertainty/README.md)：バント結果の分布の再抽出による95%区間、走塁とゴロの割合に対する感度
  - [打者がよく生きる場合（草野球など）](bunt/타자가-자주-살-때.md)
  - [守備が弱い場合（失策の多いリーグ）](bunt/수비가-약할-때.md)
  - [盗塁しやすい場合](bunt/도루가-쉬울-때.md)
- 打順実験
  - [共通の方法](lineup/방법.md)：モデル、探索、計算条件、用語
  - 実際の選手
    - [実際の記録基準](lineup/players/실제-기록-기준.md)（要約）：KBO 2025 の10球団の最善・最悪打順、全打順の得点分布、打席数順の位置、選手別の走塁、実力の分散、標本誤差
    - [短い試合](lineup/players/짧은-경기.ja.md)：同じ打線を1・3・5・7・9回で計算すると最善打順は変わるか
    - [生産性倍率](lineup/players/생산성-배율/README.md)（要約）：チーム打線の水準をリーグ平均の×0.25\~×4に変えたとき、最善・最悪打順が変わるか
      - サムスンの追加実験：生産性倍率の[実際の記録基準](lineup/players/생산성-배율/삼성-실제-기록-기준.md)、[リーグ環境基準](lineup/players/생산성-배율/삼성-리그-환경-기준.md)
    - [データ・走塁推定・検証](lineup/players/방법.md)：設定、用語、走塁値の抽出、検証、限界
    - KBO 2025 球団別：[KIA](lineup/players/2025/KIA/README.md)、[KT](lineup/players/2025/KT/README.md)、[LG](lineup/players/2025/LG/README.md)、[NC](lineup/players/2025/NC/README.md)、[SSG](lineup/players/2025/SSG/README.md)、[斗山](lineup/players/2025/두산/README.md)、[ロッテ](lineup/players/2025/롯데/README.md)、[サムスン](lineup/players/2025/삼성/README.md)、[キウム](lineup/players/2025/키움/README.md)、[ハンファ](lineup/players/2025/한화/README.md)
  - [仮想打線](lineup/synthetic/README.md)：実際の選手の記録を使わない実験
    - [打順の位置の重要度](lineup/synthetic/타순-자리-중요도.ja.md)：平均打線の1か所だけを入れ替えると、位置ごとに期待得点がどれだけ変わるか
    - [出塁率と長打率の位置別重要度](lineup/synthetic/타순-출루율-장타율-중요도.ja.md)：出塁率だけ、長打率だけを上げるとき重要な位置がどう違うか
    - [出塁型と長打型の位置](lineup/synthetic/타순-출루형-장타형.ja.md)：OPS が同じ2つのタイプの打者が位置ごとにどう違うか
    - [打順の位置の平均順位](lineup/synthetic/타순-자리-평균-순위.ja.md)：抽出した打線5,000の最善打順で、どの位置に良い打者が立つか
    - [草野球型の打線](lineup/synthetic/사회인형-타순.ja.md)：エースが1人か2人いるチームは何番に置くべきか
- 付録（2026-12-26までの記録をそのまま移したもの）
  - [モデルと仮説](appendix/모델과-가설.md)、[モデルの検証](appendix/모델-검증.md)
  - [バント実験：初期の実験](appendix/번트-실험-초기.md)、[データの検証](appendix/번트-실험-초기-데이터-검증.md)
  - [バント実験：打率基準](appendix/번트-실험-타율.md)：打者の段階を打率（.000\~.400）で分けた最初の結果
  - [打順実験：sit-val アプリで行った実験](appendix/타순-실험-앱.md)
- [研究資料](흡수-마르코프-연쇄-기대-득점-모델-연구-자료.md)

## データ

- 複数の実験で共通して使う入力は [data](data/) に置く。
- 実験結果の表とグラフは、その実験フォルダーの `data/` と `charts/` に置く。
  - 打順実験は年度ごとにまとめ、10球団をまとめた表を `lineup/players/2025/data/` に、球団別の文書とグラフを `lineup/players/2025/<球団>/` に置く。
- すべての表の列の説明は [datapackage.json](datapackage.json) にある（[Frictionless Data Package](https://specs.frictionlessdata.io/data-package/) 形式）。

### 複数の実験で共通して使う入力

| ファイル | 内容 | 出典 |
| --- | --- | --- |
| [data/kbo-2025-league-average.csv](data/kbo-2025-league-average.csv) | KBO 2025 のリーグ平均打者の打席結果確率。バント実験、生産性倍率実験、KBO モデル RE24 の入力 | [KBO チーム打撃成績](https://www.koreabaseball.com/Record/Team/Hitter/Basic1.aspx)から計算 |
| `data/sitval-input-mlb-2024.json`、`data/sitval-input-mlb-2025.json` | 上記モデルに入力したリーグの打撃合計と走塁値 | Retrosheet の打席記録から集計 |
| [data/mlb-bunt-outcomes-2015-2026.csv](data/mlb-bunt-outcomes-2015-2026.csv) | MLB 2015\~2026 の1\~8回、無死一塁でのバント打球3,671件の結果状態（アウト、走者、得点）の分布 | Retrosheet の打席記録から集計 |
| [data/kbo-2025-lineup-players.csv](data/kbo-2025-lineup-players.csv) | 打順実験に使った KBO 2025 の球団別打席数上位9人の打席結果確率とチーム内順位 | [KBO 選手打撃成績](https://www.koreabaseball.com/Record/Player/HitterBasic/Basic1.aspx)から計算 |

### バント実験

| ファイル | 内容 | 出典 |
| --- | --- | --- |
| [bunt/league/data/bunt-league.csv](bunt/league/data/bunt-league.csv) | 実際のリーグ（KBO 2025、MLB 2025）：打者の生産性（OPS）ごとの強攻とバント（必ず成功、失敗を除外、全員生存、実際の分布）の期待得点と得点確率 | モデル計算 |
| [bunt/league/data/bunt-league-fine.csv](bunt/league/data/bunt-league-fine.csv) | 実際のリーグ（KBO 2025、MLB 2025）：同じ計算を四球・安打の倍数0\~2、0.05刻みで行った結果（グラフと OPS スライダー） | モデル計算 |
| [bunt/league/data/bunt-league-env-average.csv](bunt/league/data/bunt-league-env-average.csv) | 実際のリーグ（KBO 2025、MLB 2025）：各環境の平均打者 OPS でのバントの損益（グラフの◆） | モデル計算 |
| [bunt/league/data/bunt-league-breakeven.csv](bunt/league/data/bunt-league-breakeven.csv) | 実際のリーグ（KBO 2025、MLB 2025）：環境ごとのバントが損に変わる OPS | モデル計算 |
| [bunt/league/data/bunt-safe-rate.csv](bunt/league/data/bunt-safe-rate.csv) | 実際のリーグ（KBO 2025）の平均打者：バント失敗の割合ごとの、バントが得になる打者の生存の割合 | モデル計算 |
| [bunt/league/data/bunt-weak-defense.csv](bunt/league/data/bunt-weak-defense.csv) | 実際のリーグ（KBO 2025）の平均打者：失策出塁を入れたときの、バントが得になる打者の生存の割合（得点をそろえた比較を含む） | モデル計算 |
| [bunt/league/data/bunt-steal.csv](bunt/league/data/bunt-steal.csv), [bunt/league/data/bunt-steal-breakeven.csv](bunt/league/data/bunt-steal-breakeven.csv) | KBO 2025 と9イニング1\~10点の環境：盗塁成功率ごとの強攻、バント、盗塁してから強攻の値と、盗塁に必要な成功率 | モデル計算 |
| [bunt/runs/data/bunt-runs.csv](bunt/runs/data/bunt-runs.csv) | 得点環境（9イニング1\~10点）：打者の生産性（OPS）ごとの強攻とバント（必ず成功、失敗を除外、全員生存、実際の分布）の期待得点と得点確率 | モデル計算 |
| [bunt/runs/data/bunt-runs-fine.csv](bunt/runs/data/bunt-runs-fine.csv) | 得点環境（9イニング1\~10点）：同じ計算を四球・安打の倍数0\~2、0.05刻みで行った結果（グラフと OPS スライダー） | モデル計算 |
| [bunt/runs/data/bunt-runs-env-average.csv](bunt/runs/data/bunt-runs-env-average.csv) | 得点環境（9イニング1\~10点）：各環境の平均打者 OPS でのバントの損益（グラフの◆） | モデル計算 |
| [bunt/runs/data/bunt-runs-breakeven.csv](bunt/runs/data/bunt-runs-breakeven.csv) | 得点環境（9イニング1\~10点）：環境ごとのバントが損に変わる OPS | モデル計算 |
| [bunt/runs/data/bunt-runs-extended.csv](bunt/runs/data/bunt-runs-extended.csv) | 得点環境（9イニング1\~30点）：環境の平均打者のバント（失敗を除外、全員生存）の損益と損益が変わる OPS | モデル計算 |
| [bunt/uncertainty/data/uncertainty-bunt.csv](bunt/uncertainty/data/uncertainty-bunt.csv)、[bunt/uncertainty/data/uncertainty-bunt-breakeven.csv](bunt/uncertainty/data/uncertainty-bunt-breakeven.csv)、[bunt/uncertainty/data/sensitivity-bunt.csv](bunt/uncertainty/data/sensitivity-bunt.csv) | バント実験の95%区間（バント結果の分布の再抽出）と、損益が変わる OPS の感度（走塁、ゴロの割合） | モデル計算 |

### 打順実験

| ファイル | 内容 | 出典 |
| --- | --- | --- |
| [lineup/players/2025/data/kbo-2025-lineup-extremes.csv](lineup/players/2025/data/kbo-2025-lineup-extremes.csv) | 打順実験の結果：球団別の最善・最悪打順と9イニング期待得点、sit-val アプリの打順探索（v0.1.1）の結果 | モデル計算 |
| [lineup/players/2025/data/kbo-2025-lineup-rank.csv](lineup/players/2025/data/kbo-2025-lineup-rank.csv)、[lineup/players/2025/data/kbo-2025-player-solo-default.csv](lineup/players/2025/data/kbo-2025-player-solo-default.csv) | 打順実験：最善・最悪打順の各位置の選手とチーム内生産性順位、選手の実力（sit-val の標準走塁） | モデル計算 |
| [lineup/players/2025/data/lineup-benchmarks.csv](lineup/players/2025/data/lineup-benchmarks.csv)、[lineup/players/2025/data/lineup-distribution.csv](lineup/players/2025/data/lineup-distribution.csv)、[lineup/players/2025/data/lineup-histogram.csv](lineup/players/2025/data/lineup-histogram.csv)、[lineup/players/2025/data/lineup-density.csv](lineup/players/2025/data/lineup-density.csv) | 打順実験（得点分布）：比較打順（打席数順、試合数順、OPS 順など）の位置、球団別の分布と正規分布 | モデル計算 |
| [lineup/players/2025/data/lineup-slots.csv](lineup/players/2025/data/lineup-slots.csv) | 打順実験（得点分布）：上位・下位の打順における選手ごとの位置の割合と、位置固定の損失 | モデル計算 |
| [lineup/players/2025/data/lineup-stability.csv](lineup/players/2025/data/lineup-stability.csv) | 打順実験（得点分布）：選手の打席を再抽出して比べた最善・打席数順・試合数順・OPS 順の差 | モデル計算 |
| [lineup/players/2025/data/run-manifest.json](lineup/players/2025/data/run-manifest.json) | 打順実験（得点分布）：入力と結果のハッシュ、エンジンのバージョン、設定、検証値 | モデル計算 |
| [lineup/players/2025/data/kbo-2025-runner-league.json](lineup/players/2025/data/kbo-2025-runner-league.json) | KBO 2025 のリーグ共通の走塁値（sit-val の RunnerStats の項目） | NAVER スポーツの文字速報から集計 |
| [lineup/players/2025/data/kbo-2025-runner-players.csv](lineup/players/2025/data/kbo-2025-runner-players.csv) | KBO 2025 の選手別の走塁機会と回数、縮小推定した走塁値 | NAVER スポーツの文字速報から集計 |
| [lineup/players/2025/data/kbo-2025-lineup-runner.csv](lineup/players/2025/data/kbo-2025-lineup-runner.csv) | 打順実験（選手別の走塁）の結果：リーグ共通・選手別の走塁での最善・最悪打順、以前の探索（v0.1.1）の結果、入れ替え確認 | モデル計算 |
| [lineup/synthetic/data/slot-importance.csv](lineup/synthetic/data/slot-importance.csv) | 打順実験（仮想打線）：1か所の打者を入れ替えたときの9イニング期待得点の変化 | モデル計算 |
| [lineup/synthetic/data/slot-obp-slg.csv](lineup/synthetic/data/slot-obp-slg.csv) | 打順実験（仮想打線）：各位置で出塁率だけ、長打率だけを上げたときの9イニング期待得点の変化 | モデル計算 |
| [lineup/synthetic/data/slot-type.csv](lineup/synthetic/data/slot-type.csv) | 打順実験（仮想打線）：OPS が同じ出塁型・均衡型・長打型の打者を各位置に入れた9イニング期待得点 | モデル計算 |
| [lineup/synthetic/data/slot-pair.csv](lineup/synthetic/data/slot-pair.csv) | 打順実験（仮想打線）：出塁型1人と長打型1人を置く72通りの組み合わせ | モデル計算 |
| [lineup/synthetic/data/slot-rank.csv](lineup/synthetic/data/slot-rank.csv), [lineup/synthetic/data/slot-rank-check.csv](lineup/synthetic/data/slot-rank-check.csv) | 打順実験（仮想打線）：抽出した打線の位置別平均順位と、高速探索を全通り計算と照合した表 | モデル計算 |
| [lineup/players/2025/data/kbo-2025-lineup-dispersion.csv](lineup/players/2025/data/kbo-2025-lineup-dispersion.csv) | 打順実験：球団別の選手の実力の分散（実力・出塁率・長打率の標準偏差、実力エントロピー、有効選手数）と最善・最悪の差 | モデル計算 |
| [lineup/players/2025/data/kbo-2025-player-solo-re.csv](lineup/players/2025/data/kbo-2025-player-solo-re.csv) | 打順実験の選手の実力：その選手9人の打線の9イニング期待得点 | モデル計算 |
| [lineup/players/2025/data/uncertainty-lineup-gap.csv](lineup/players/2025/data/uncertainty-lineup-gap.csv)、[lineup/players/2025/data/uncertainty-dispersion-corr.csv](lineup/players/2025/data/uncertainty-dispersion-corr.csv) | 打順実験の最善 − 最悪の差の95%区間（選手の打席の再抽出）、実力の分散との相関の区間、p値、Holm 補正 | モデル計算 |
| [lineup/players/2025/data/samsung-2025-lineup-scale.csv](lineup/players/2025/data/samsung-2025-lineup-scale.csv)、[lineup/players/2025/data/samsung-2025-lineup-scale-players.csv](lineup/players/2025/data/samsung-2025-lineup-scale-players.csv) | 打順実験（生産性倍率）：倍率ごとの最善・最悪打順と選手の順位 | モデル計算 |
| [lineup/players/2025/data/samsung-2025-lineup-scale-league.csv](lineup/players/2025/data/samsung-2025-lineup-scale-league.csv)、[lineup/players/2025/data/samsung-2025-lineup-scale-players-league.csv](lineup/players/2025/data/samsung-2025-lineup-scale-players-league.csv) | 打順実験（リーグ環境基準の生産性倍率）：同じ表で、リーグ平均の水準を×1としたもの | モデル計算 |
| [lineup/players/2025/data/kbo-2025-lineup-scale-league.csv](lineup/players/2025/data/kbo-2025-lineup-scale-league.csv)、[lineup/players/2025/data/kbo-2025-lineup-scale-league-rank.csv](lineup/players/2025/data/kbo-2025-lineup-scale-league-rank.csv) | 打順実験（リーグ環境基準の生産性倍率、10球団）：球団・倍率ごとの最善・最悪打順と位置ごとの生産性順位 | モデル計算 |
| [lineup/players/2025/data/kbo-2025-lineup-innings.csv](lineup/players/2025/data/kbo-2025-lineup-innings.csv)、[lineup/players/2025/data/kbo-2025-lineup-innings-rank.csv](lineup/players/2025/data/kbo-2025-lineup-innings-rank.csv)、[lineup/players/2025/data/kbo-2025-lineup-innings-ace.csv](lineup/players/2025/data/kbo-2025-lineup-innings-ace.csv)、[lineup/synthetic/data/slot-innings.csv](lineup/synthetic/data/slot-innings.csv) | 打順実験（短い試合）：イニング数別の最善・最悪打順、位置別の選手、1位打者の固定損失、仮想打線の位置別の変化 | モデル計算 |
| [lineup/synthetic/data/amateur-env.csv](lineup/synthetic/data/amateur-env.csv)、[lineup/synthetic/data/amateur-slot.csv](lineup/synthetic/data/amateur-slot.csv)、[lineup/synthetic/data/amateur-ace.csv](lineup/synthetic/data/amateur-ace.csv)、[lineup/synthetic/data/amateur-check.csv](lineup/synthetic/data/amateur-check.csv) | 打順実験（草野球型の打線）：環境、最高打者の位置と固定損失、エースだけが違う打線、全通り照合 | モデル計算 |

### モデルと検証

| ファイル | 内容 | 出典 |
| --- | --- | --- |
| [model/data/runner-rates-mlb.csv](model/data/runner-rates-mlb.csv) | MLB 2024・2025 の走塁値の sit-val 標準値と実測値 | Retrosheet の打席記録から計算 |
| [model/data/runner-actual-runs.csv](model/data/runner-actual-runs.csv) | 走塁値と失策出塁の扱いを変えたときの打席あたり得点（MLB 2024・2025、KBO 2025） | モデル計算 |

### 付録

| ファイル | 内容 | 出典 |
| --- | --- | --- |
| [appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv](appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv) | MLB 2024・2025 レギュラーシーズンの状態別の実際の期待得点（`actual_re`）、同じシーズンのリーグ打撃を入力した sit-val 標準走塁値モデル（`sitval_default`）、状態別の打席数（`pa`） | Retrosheet の打席記録から計算 |
| [appendix/data/bunt-by-batting-average.csv](appendix/data/bunt-by-batting-average.csv) | 付録のバント実験（打率基準）の結果：環境・打率ごとの結果と各段階の OPS | モデル計算 |

### データの作り方

- 実際の期待得点には、1\~8回と9回表の打席だけを使った（サヨナラと延長タイブレークは除外）。
- 3アウトで終わらなかったイニングも除いた。
- モデルの入力では、死球は四球に、失策出塁はアウトに含め、犠牲バントは除いた。
- 収集日は2026-12-23\~24である。
- モデルの値は sit-val-core v0.1.1 で2026-12-26に計算し直した。
- The information used here was obtained free of charge from and is copyrighted by Retrosheet. Interested parties may contact Retrosheet at "www.retrosheet.org".

## 分析

```bash
python3 -m venv analysis/.venv && analysis/.venv/bin/pip install -r analysis/requirements.txt
```

- sit-val エンジンを使うスクリプトには node と npm が必要である。
  - エンジンのバージョンは `analysis/sitval/package.json` に固定されている（現在 v0.1.1）。
  - 初回実行時に `analysis/sitval/` で `npm install` を自動で行う。
  - バージョンを上げるには `analysis/sitval/package.json` のリリースのアドレスを変える。
- ダウンロードした原本（Retrosheet）は `analysis/work/`（git の対象外）にたまる。
  - 別の場所を使う場合は、環境変数 `ANALYSIS_WORK` でパスを指定する。
- KBO の記録室の記録と NAVER スポーツの文字速報は、原本も取得スクリプトも公開しない。
  - 選手の表には打席結果の確率（小数第7位まで）と順位だけ、リーグの表にはリーグ平均の確率だけがある。
    - この桁数で確率を公開すると、多くの選手の打席数を逆算して推定できる。
    - 桁数を減らすと、生産性倍率実験の打順の値が0.0001点を超えて変わり、結果を再現できない。
  - 打席数や記録室の出塁率・長打率が必要な `lineup/scripts/dispersion.py`、`lineup/scripts/uncertainty.py`、`lineup/scripts/distribution-stability.py` と、表を作る `analysis/build-kbo-inputs.py` は、`analysis/work/kbo/` の原本がないと動かない。
  - 走塁値を新たに抽出する `lineup/scripts/runner-profiles.py` は、文字速報の原本がないと動かない。
  - 残りの打順・バントのスクリプトは、リポジトリの表だけで再実行できる。
- スクリプトは実験フォルダーの `scripts/`（`bunt/scripts/`、`lineup/scripts/`、`model/scripts/`、`appendix/scripts/`）に置き、複数の実験で共通して使うコードは `analysis/` に置く。
  - 下のパスとコマンドは、リポジトリの最上位で実行する場合のものである（例：`analysis/.venv/bin/python bunt/scripts/by-ops.py`）。
  - 共通コード：`paths.py`（パス）、`kbo.py`（KBO の入力の読み込み）、`sitval_engine.py`（エンジンの呼び出し）、`stats.py`（信頼区間、順位相関、並べ替え検定、Holm 補正、多項再抽出。乱数シードは固定）。
  - バント実験の環境、打者の段階、バント結果の分布は `bunt/scripts/envs.py` にある。
  - node で動く計算（`.mjs`）はエンジンのパッケージを共有するので、すべて `analysis/sitval/` に置く。

### 共通（`analysis/`）

| スクリプト | 処理内容 | 必要な原本 |
| --- | --- | --- |
| `analysis/fetch/fetch-retrosheet.py 1990 2026` | Retrosheet の年度別の打席記録（約270MB） | なし |
| `analysis/build-retrosheet-pa.py 1990 2026` | Retrosheet を原本とするスクリプトの入力（`work/retrosheet/pa.pkl`）を生成 | Retrosheet |
| `analysis/build-kbo-inputs.py` | KBO の記録室の原本から公開用の入力表（選手の確率・順位、リーグ平均の確率）を作る | `work/kbo/` の KBO 記録室の原本（非公開） |
| `analysis/check-reproduce.py [基準コミット]` | 再現性チェック：リポジトリの CSV を基準コミット（既定は `HEAD`）のものと比較し、`datapackage.json` の列の説明を確認する | git |

### バント実験（`bunt/scripts/`）

| スクリプト | 処理内容 | 必要な原本 |
| --- | --- | --- |
| `bunt/scripts/by-ops.py` | バント実験：実際のリーグと得点環境（9イニング1\~10点）の打者の生産性（OPS）ごとのバント損益。結果を `bunt/league/data/` と `bunt/runs/data/` に保存 | `data/` のリーグ平均の確率・合計とバント結果の分布、sit-val |
| `bunt/scripts/amateur.py` | バント実験：バントが得になる打者の生存の割合と9イニング1\~30点の環境。結果を `bunt/league/data/` と `bunt/runs/data/` に保存 | `data/` のリーグ平均の確率・合計とバント結果の分布、sit-val |
| `bunt/scripts/weak-defense.py` | バント実験：失策出塁を入れたときの打者の生存の割合と、得点をそろえた比較。結果を `bunt/league/data/` に保存 | `data/` のリーグ平均の確率とバント結果の分布、sit-val |
| `bunt/scripts/steal.py` | バント実験：盗塁してから強攻と、強攻・バントの比較。結果を `bunt/league/data/` に保存 | `data/` のリーグ平均の確率とバント結果の分布、sit-val |
| `bunt/scripts/uncertainty.py` | バント実験の95%区間と感度（1分余り、乱数シード固定）。結果を `bunt/uncertainty/data/` に保存 | `data/` のリーグ平均の確率・合計とバント結果の分布、リーグ共通の走塁値、sit-val |
| `bunt/scripts/mlb-outcomes.py` | バント実験の MLB のバント打球の結果分布 → `data/` | Retrosheet |

### 打順実験（`lineup/scripts/`）

| スクリプト | 処理内容 | 必要な原本 |
| --- | --- | --- |
| `lineup/scripts/extremes.py` | 打順実験：球団ごとの 9! 通りの打順の全数計算（1球団あたり約2分）。結果を `lineup/players/2025/data/` に保存 | `data/` の選手の表、sit-val |
| `lineup/scripts/distribution.py [--reuse]` | 打順実験（得点分布）：球団ごとの 9! 通りの値をすべて残し、分布と選手ごとの位置を出す（6コアで5\~20分）。順列ごとの値は `work/lineup-distribution/` に、残りは `lineup/players/2025/data/` に保存。`--reuse` は保存済みの順列ごとの値を再利用する | `data/` の選手の表、`lineup/scripts/extremes.py` の結果（照合用）、sit-val |
| `lineup/scripts/distribution-stability.py` | 打順実験（得点分布）：選手の打席を再抽出して最善・打席数順・試合数順・OPS 順を比較する（1分余り、乱数シード固定） | `lineup/scripts/distribution.py` の結果、sit-val、`work/kbo/` の KBO 記録室の原本（非公開） |
| `lineup/scripts/team-pages.py` | 打順実験：結果の表から球団別の文書とグラフ（`lineup/players/2025/<球団>/`）を作る。計算はしない | `lineup/players/2025/data/` の表 |
| `lineup/scripts/rank.py` | 打順実験：最善・最悪打順にチーム内生産性順位を付け、位置ごとの平均を出す | `data/` の選手の表、最善・最悪打順と選手の実力（`lineup/scripts/dispersion.py` の結果）、sit-val |
| `lineup/scripts/slot.py` | 打順実験（仮想打線）：打順の位置の重要度（出塁型・長打型、出塁率・長打率を含む） → `lineup/synthetic/data/` | `data/` のリーグ平均の確率と選手の表、sit-val |
| `lineup/scripts/slot-rank.py` | 打順実験（仮想打線）：打線5,000の位置別平均順位（6コアで約3時間、乱数シード固定） → `lineup/synthetic/data/` | `data/` の選手の表、`lineup/scripts/extremes.py` の結果（照合用）、sit-val |
| `lineup/scripts/amateur-order.py` | 打順実験（草野球型の打線）：12環境の最善打順と最高打者の位置（6コアで2\~3時間、乱数シード固定） → `lineup/synthetic/data/` | `data/` の選手の表、sit-val |
| `lineup/scripts/runner-profiles.py` | 打順実験（選手別の走塁）：文字速報からリーグ・選手別の走塁値を抽出して `lineup/players/2025/data/` に保存 | `work/kbo-relay/` の2025年の文字速報（非公開） |
| `lineup/scripts/runner.py` | 打順実験（選手別の走塁）：球団別の最善・最悪打順。`SITVAL_CORE` で sit-val `ccc1384` 以降のバンドルを渡す | 上記の走塁値、sit-val |
| `lineup/scripts/dispersion.py` | 打順実験：球団別の選手の実力の分散と最善・最悪の差の比較 | 上記2つの打順の結果、sit-val、`work/kbo/` の KBO 記録室の原本（非公開） |
| `lineup/scripts/uncertainty.py` | 打順実験の信頼区間、相関の検定と多重比較の補正（1分余り、乱数シード固定）。結果を `lineup/players/2025/data/` に保存 | `lineup/scripts/extremes.py` と `lineup/scripts/dispersion.py` の結果、sit-val、`work/kbo/` の KBO 記録室の原本（非公開） |
| `lineup/scripts/scale.py [league]` | 打順実験（生産性倍率）：サムスンの9人の生産性倍率ごとの最善・最悪打順。`league` を指定するとリーグ平均の水準を×1とする | `data/` の選手の能力、sit-val |
| `lineup/scripts/scale-league.py` | 打順実験（リーグ環境基準の生産性倍率、10球団）：10球団 × 5倍率の 9! 通りの全数計算（6コアで1時間余り） | `data/` の選手の能力、sit-val |
| `lineup/scripts/innings.py` | 打順実験（短い試合）：球団ごとの 9! 通りの打順を1・3・5・7・9回で計算（6コアで約8分） | `data/` の選手の表、`lineup/scripts/extremes.py` と `lineup/scripts/rank.py` の結果、sit-val |

### モデルと検証（`model/scripts/`）

| スクリプト | すること | 必要な原本 |
| --- | --- | --- |
| `model/scripts/runner-actual.py` | 走塁値を実測に変えたときの打席あたり得点。結果を `model/data/` に保存 | Retrosheet 2024・2025、`data/` の入力、KBO リーグ共通の走塁値、sit-val |

### 付録（`appendix/scripts/`）

| スクリプト | 処理内容 | 必要な原本 |
| --- | --- | --- |
| `appendix/scripts/re24-vs-sitval.py 2024 2025` | 付録のモデル検証：MLB の実際の RE24 と sit-val モデルの RE24 の比較。結果の表を `appendix/data/` に保存 | Retrosheet、sit-val |
| `appendix/scripts/bunt-outcome-re.py` | 付録のバント初期実験：バント結果の分布を入れた再計算 | Retrosheet、`appendix/data/` の RE24 の表 |
| `appendix/scripts/markov-kbo-re24.py [ゴロの割合]` | 付録のモデル検証：KBO 2025 を入力したモデルの RE24 と1打席あたりの得点 | `data/` のリーグ平均の確率、sit-val |
| `appendix/scripts/bunt-by-batting-average.py` | 付録のバント実験（打率基準）：環境・打率ごとのバント損益。結果を `appendix/data/` に保存 | `data/` のリーグ平均の確率・合計とバント結果の分布、sit-val |

### グラフと再現性チェック

- グラフ：文書のグラフは実験フォルダーごとの `charts/` にある Vega-Lite ファイル（`.vl.json`）で、同じ実験フォルダーの `data/` の表をそのまま読み込む。
  - 日本語版（`.ja.vl.json`）と英語版（`.en.vl.json`）のグラフは `analysis/translate-charts.py` が韓国語版から作る。
  - サイトのビルダーはコードを実行しないので、グラフに必要な値（例：◆の位置）はスクリプトがあらかじめ表にする。
- 再現性チェック：`.github/workflows/reproduce.yml` は、`analysis/`、実験フォルダーの `scripts/`、表（`data/`、実験フォルダーの `data/`）が変わった push のたびに、短時間の計算（バント、バントの不確実性、選手の順位）を再実行し、`analysis/check-reproduce.py` でコミット済みの表と比較する。
  - 許容誤差は、決定的な計算が1e-4、再抽出の区間が0.01である。
  - 打順の全数探索まで再実行するには、Actions で `full` を有効にして手動で実行する（2時間前後）。
  - 記録室・文字速報・Retrosheet の原本が必要なスクリプトと `lineup/scripts/runner.py` は実行しない。
- 2026-12-23のバント実験（KBO 2025 を入力し、9人の打順で5番と6番の打者だけを変えた比較）は、スクリプトが残っていない。
  - 設計は[バント実験：初期の実験](appendix/번트-실험-초기.md)にある。
  - 再実行するには、`analysis/sitval/run.mjs` が打者ごとの能力を受け取れるように直す必要がある。
