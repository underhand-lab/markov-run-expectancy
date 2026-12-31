# Absorbing Markov chain expected-runs model

It is often said that the best hitter is most useful batting fourth. Sabermetrics, on the other hand, argues for a strong number-two hitter. But how were such claims verified?

Starting from that question, I looked into how to compute expected runs in baseball and built [sit-val](https://github.com/underhand-lab/sit-val) so that others can run experiments themselves. This site collects the experiments that then tested well-known baseball strategies directly and checked how the results change with the conditions.

**Does conventional wisdom from MLB also hold in the KBO and in amateur baseball?**

- Rather than reproducing a particular amateur league, the scoring level, the makeup of the hitters and other conditions were varied to see how far the conventional wisdom holds.
- Environments with many errors and stolen bases were covered only in parts of the bunt experiment, not in the batting order experiments.

Baseball state transitions are modeled as an absorbing Markov chain to compute expected runs by situation (RE24), and the gain or loss from bunting is tested. The calculation engine is the sit-val-core package of [sit-val](https://github.com/underhand-lab/sit-val).

## Read on the web

- Documentation site: https://underhand-lab.github.io/markov-run-expectancy/
- Pushing to `main` makes [outpost](https://github.com/chess-freak/outpost) rebuild the site.
  - Site settings are in `configure.yaml`.

## Records

- [Absorbing Markov chain expected-runs model: experiment results](흡수-마르코프-연쇄-기대-득점-모델.md): front page, summary of results
- [Model and validation](model/README.md): summary of the model, comparison with actual records, how far the results can be read
- [Bunt experiment](bunt/번트-실험.md) (overview)
  - [Real leagues (KBO and MLB)](bunt/league/README.md): change in expected runs and scoring probability from bunting by the current batter's productivity (OPS .000\~1.552, 0\~2 times the walks and hits of the KBO 2025 average batter) in KBO 2025 and MLB 2025
    - [Detailed tables by environment](bunt/league/환경별-상세.md)
  - [Scoring environments (1\~10 runs per 9 innings)](bunt/runs/README.md): the same calculation in ten environments with expected runs per 9 innings from 1 to 10
    - [Detailed tables by environment](bunt/runs/환경별-상세.md), [Extending to 30-run environments](bunt/runs/30점-환경.md)
  - [Uncertainty and sensitivity](bunt/uncertainty/README.md): 95% intervals from resampling the bunt outcome distribution, sensitivity to baserunning and ground-ball share
  - [When the batter is often safe (amateur baseball and the like)](bunt/타자가-자주-살-때.md)
  - [Weak defense (leagues with many errors)](bunt/수비가-약할-때.md)
  - [When stealing is easy](bunt/도루가-쉬울-때.md)
- Lineup experiment
  - [Common method](lineup/방법.md): model, search, calculation conditions, terms
  - Real players
    - [Actual-record baseline](lineup/players/실제-기록-기준.md) (summary): best and worst lineups of the 10 KBO 2025 teams, run distribution over all lineups, position of the PA order, player-specific baserunning, spread of skill, sampling error
    - [Short games](lineup/players/짧은-경기.en.md): does the best order change when the same lineups are computed over 1, 3, 5, 7 and 9 innings?
    - [Productivity multipliers](lineup/players/생산성-배율/README.md) (summary): whether the best and worst lineups change when the level of the team lineup is changed to ×0.25\~×4 of the league average
      - Additional Samsung experiments: productivity multipliers on the [actual-record baseline](lineup/players/생산성-배율/삼성-실제-기록-기준.md) and the [league-environment baseline](lineup/players/생산성-배율/삼성-리그-환경-기준.md)
    - [Data, baserunning estimates and verification](lineup/players/방법.md): settings, terms, extracting baserunning values, verification, limitations
    - KBO 2025 by team: [KIA](lineup/players/2025/KIA/README.md), [KT](lineup/players/2025/KT/README.md), [LG](lineup/players/2025/LG/README.md), [NC](lineup/players/2025/NC/README.md), [SSG](lineup/players/2025/SSG/README.md), [Doosan](lineup/players/2025/두산/README.md), [Lotte](lineup/players/2025/롯데/README.md), [Samsung](lineup/players/2025/삼성/README.md), [Kiwoom](lineup/players/2025/키움/README.md), [Hanwha](lineup/players/2025/한화/README.md)
  - [Synthetic lineups](lineup/synthetic/README.md): experiments that do not use real player records
    - [Importance of each batting order slot](lineup/synthetic/타순-자리-중요도.en.md): how much expected runs change when one slot of an average lineup is replaced
    - [Importance of OBP and SLG by slot](lineup/synthetic/타순-출루율-장타율-중요도.en.md): how the important slots differ when only OBP or only SLG is raised
    - [Slots for on-base and power hitters](lineup/synthetic/타순-출루형-장타형.en.md): how two hitter types with the same OPS differ by slot
    - [Average rank by batting order slot](lineup/synthetic/타순-자리-평균-순위.en.md): which slots get the better hitters in the best orders of 5,000 drawn lineups
    - [Amateur-style lineups](lineup/synthetic/사회인형-타순.en.md): where should a team with one or two aces bat them?
- Appendix (records up to 2026-12-26, moved unchanged)
  - [Model and hypothesis](appendix/모델과-가설.md), [Validating the model](appendix/모델-검증.md)
  - [Bunt experiment: first experiment](appendix/번트-실험-초기.md), [data check](appendix/번트-실험-초기-데이터-검증.md)
  - [Bunt experiment: by batting average](appendix/번트-실험-타율.md): the first results with batter steps by batting average (.000\~.400)
  - [Lineup experiment: with the sit-val app](appendix/타순-실험-앱.md)
- [Research materials](흡수-마르코프-연쇄-기대-득점-모델-연구-자료.md)

## Data

- Inputs shared by several experiments are in [data](data/).
- Result tables and charts of an experiment are in `data/` and `charts/` of its folder.
  - The lineup experiment is grouped by year: tables covering all 10 teams are in `lineup/players/2025/data/`, and team pages and charts in `lineup/players/2025/<team>/`.
- Column descriptions of all tables are in [datapackage.json](datapackage.json) ([Frictionless Data Package](https://specs.frictionlessdata.io/data-package/) format).

### Inputs shared by several experiments

| File | Contents | Source |
| --- | --- | --- |
| [data/kbo-2025-league-average.csv](data/kbo-2025-league-average.csv) | League-average batter plate appearance result probabilities for KBO 2025. Input of the bunt experiment, the productivity multiplier experiment and the KBO model RE24 | Computed from [KBO team batting records](https://www.koreabaseball.com/Record/Team/Hitter/Basic1.aspx) |
| `data/sitval-input-mlb-2024.json`, `data/sitval-input-mlb-2025.json` | League batting totals and baserunning values fed into the model above | Aggregated from Retrosheet plate appearance records |
| [data/mlb-bunt-outcomes-2015-2026.csv](data/mlb-bunt-outcomes-2015-2026.csv) | Distribution of result states (outs, runners, runs) of 3,671 MLB bunted balls with no outs and a runner on 1st, innings 1\~8, 2015\~2026 | Aggregated from Retrosheet plate appearance records |
| [data/kbo-2025-lineup-players.csv](data/kbo-2025-lineup-players.csv) | Plate appearance result probabilities and team ranks of the nine players with the most plate appearances on each KBO 2025 team, used in the lineup experiment | Computed from [KBO player batting records](https://www.koreabaseball.com/Record/Player/HitterBasic/Basic1.aspx) |

### Bunt experiment

| File | Contents | Source |
| --- | --- | --- |
| [bunt/league/data/bunt-league.csv](bunt/league/data/bunt-league.csv) | Real leagues (KBO 2025, MLB 2025): expected runs and scoring probability of swinging and bunting (always successful, failures removed, all safe, actual outcomes) by batter productivity (OPS) | Model calculation |
| [bunt/league/data/bunt-league-fine.csv](bunt/league/data/bunt-league-fine.csv) | Real leagues: the same calculation at walk/hit multipliers 0\~2 in steps of 0.05 (charts and OPS slider) | Model calculation |
| [bunt/league/data/bunt-league-env-average.csv](bunt/league/data/bunt-league-env-average.csv) | Real leagues: bunt gain or loss at the average batter OPS of each environment (◆ in the charts) | Model calculation |
| [bunt/league/data/bunt-league-breakeven.csv](bunt/league/data/bunt-league-breakeven.csv) | Real leagues: OPS at which bunting turns into a loss, by environment | Model calculation |
| [bunt/league/data/bunt-safe-rate.csv](bunt/league/data/bunt-safe-rate.csv) | Real league (KBO 2025) average batter: safe rate above which bunting pays, by share of failed bunts | Model calculation |
| [bunt/league/data/bunt-weak-defense.csv](bunt/league/data/bunt-weak-defense.csv) | Real league (KBO 2025) average batter: safe rate above which bunting pays with reaching on error added (including scoring-matched comparisons) | Model calculation |
| [bunt/league/data/bunt-steal.csv](bunt/league/data/bunt-steal.csv), [bunt/league/data/bunt-steal-breakeven.csv](bunt/league/data/bunt-steal-breakeven.csv) | KBO 2025 and environments of 1\~10 runs per 9 innings: values of swinging away, bunting and stealing then swinging by stolen base success rate, and the success rate stealing requires | Model calculation |
| [bunt/runs/data/bunt-runs.csv](bunt/runs/data/bunt-runs.csv) | Scoring environments (1\~10 runs per 9 innings): expected runs and scoring probability of swinging and bunting (always successful, failures removed, all safe, actual outcomes) by batter productivity (OPS) | Model calculation |
| [bunt/runs/data/bunt-runs-fine.csv](bunt/runs/data/bunt-runs-fine.csv) | Scoring environments: the same calculation at walk/hit multipliers 0\~2 in steps of 0.05 (charts and OPS slider) | Model calculation |
| [bunt/runs/data/bunt-runs-env-average.csv](bunt/runs/data/bunt-runs-env-average.csv) | Scoring environments: bunt gain or loss at the average batter OPS of each environment (◆ in the charts) | Model calculation |
| [bunt/runs/data/bunt-runs-breakeven.csv](bunt/runs/data/bunt-runs-breakeven.csv) | Scoring environments: OPS at which bunting turns into a loss, by environment | Model calculation |
| [bunt/runs/data/bunt-runs-extended.csv](bunt/runs/data/bunt-runs-extended.csv) | Scoring environments (1\~30 runs per 9 innings): gain or loss from the average batter's bunt (failures removed, all safe) and the OPS where it turns | Model calculation |
| [bunt/uncertainty/data/uncertainty-bunt.csv](bunt/uncertainty/data/uncertainty-bunt.csv), [bunt/uncertainty/data/uncertainty-bunt-breakeven.csv](bunt/uncertainty/data/uncertainty-bunt-breakeven.csv), [bunt/uncertainty/data/sensitivity-bunt.csv](bunt/uncertainty/data/sensitivity-bunt.csv) | 95% intervals of the bunt experiment (resampled bunt outcome distribution) and sensitivity of the break-even OPS (baserunning, ground-ball share) | Model calculation |

### Lineup experiment

| File | Contents | Source |
| --- | --- | --- |
| [lineup/players/2025/data/kbo-2025-lineup-extremes.csv](lineup/players/2025/data/kbo-2025-lineup-extremes.csv) | Lineup experiment results: best and worst lineups and expected runs per 9 by team, and results of the sit-val app order search (v0.1.1) | Model calculation |
| [lineup/players/2025/data/kbo-2025-lineup-rank.csv](lineup/players/2025/data/kbo-2025-lineup-rank.csv), [lineup/players/2025/data/kbo-2025-player-solo-default.csv](lineup/players/2025/data/kbo-2025-player-solo-default.csv) | Player by slot and team productivity rank in best and worst lineups, and player skill (sit-val default baserunning) | Model calculation |
| [lineup/players/2025/data/lineup-benchmarks.csv](lineup/players/2025/data/lineup-benchmarks.csv), [lineup/players/2025/data/lineup-distribution.csv](lineup/players/2025/data/lineup-distribution.csv), [lineup/players/2025/data/lineup-histogram.csv](lineup/players/2025/data/lineup-histogram.csv), [lineup/players/2025/data/lineup-density.csv](lineup/players/2025/data/lineup-density.csv) | Run distribution: where comparison lineups (PA, games, OPS order and so on) stand, and team distributions with normal distributions | Model calculation |
| [lineup/players/2025/data/lineup-slots.csv](lineup/players/2025/data/lineup-slots.csv) | Run distribution: share of slots by player in top and bottom lineups, and fixed-slot loss | Model calculation |
| [lineup/players/2025/data/lineup-stability.csv](lineup/players/2025/data/lineup-stability.csv) | Run distribution: differences between the best, PA, games and OPS orders with resampled plate appearances | Model calculation |
| [lineup/players/2025/data/run-manifest.json](lineup/players/2025/data/run-manifest.json) | Run distribution: input and result hashes, engine version, settings and verification values | Model calculation |
| [lineup/players/2025/data/kbo-2025-runner-league.json](lineup/players/2025/data/kbo-2025-runner-league.json) | KBO 2025 league-wide baserunning values (sit-val RunnerStats items) | Aggregated from NAVER Sports play-by-play text |
| [lineup/players/2025/data/kbo-2025-runner-players.csv](lineup/players/2025/data/kbo-2025-runner-players.csv) | KBO 2025 baserunning opportunities and counts by player, and shrunk baserunning values | Aggregated from NAVER Sports play-by-play text |
| [lineup/players/2025/data/kbo-2025-lineup-runner.csv](lineup/players/2025/data/kbo-2025-lineup-runner.csv) | Player-specific baserunning results: best and worst lineups with league and player baserunning, earlier search (v0.1.1) results, swap check | Model calculation |
| [lineup/synthetic/data/slot-importance.csv](lineup/synthetic/data/slot-importance.csv) | Synthetic lineups: change in expected runs per 9 innings when the batter in one slot is replaced | Model calculation |
| [lineup/synthetic/data/slot-obp-slg.csv](lineup/synthetic/data/slot-obp-slg.csv) | Synthetic lineups: change in expected runs per 9 innings when only OBP or only SLG is raised in each slot | Model calculation |
| [lineup/synthetic/data/slot-type.csv](lineup/synthetic/data/slot-type.csv) | Synthetic lineups: expected runs per 9 innings with on-base, balanced and power hitters of equal OPS in each slot | Model calculation |
| [lineup/synthetic/data/slot-pair.csv](lineup/synthetic/data/slot-pair.csv) | Synthetic lineups: all 72 placements of one on-base and one power hitter | Model calculation |
| [lineup/synthetic/data/slot-rank.csv](lineup/synthetic/data/slot-rank.csv), [lineup/synthetic/data/slot-rank-check.csv](lineup/synthetic/data/slot-rank-check.csv) | Synthetic lineups: average rank by slot in drawn lineups, and the check of the fast search against exhaustive results | Model calculation |
| [lineup/players/2025/data/kbo-2025-lineup-dispersion.csv](lineup/players/2025/data/kbo-2025-lineup-dispersion.csv) | Spread of player skill by team (SD of skill, OBP and SLG; skill entropy and effective number of players) and best − worst gap | Model calculation |
| [lineup/players/2025/data/kbo-2025-player-solo-re.csv](lineup/players/2025/data/kbo-2025-player-solo-re.csv) | Player skill in the lineup experiment: expected runs per 9 of a lineup of nine copies of the player | Model calculation |
| [lineup/players/2025/data/uncertainty-lineup-gap.csv](lineup/players/2025/data/uncertainty-lineup-gap.csv), [lineup/players/2025/data/uncertainty-dispersion-corr.csv](lineup/players/2025/data/uncertainty-dispersion-corr.csv) | 95% intervals of best − worst (resampled plate appearances), and intervals, p-values and Holm correction of correlations with spread | Model calculation |
| [lineup/players/2025/data/samsung-2025-lineup-scale.csv](lineup/players/2025/data/samsung-2025-lineup-scale.csv), [lineup/players/2025/data/samsung-2025-lineup-scale-players.csv](lineup/players/2025/data/samsung-2025-lineup-scale-players.csv) | Productivity multipliers: best and worst lineups and player ranks by multiplier | Model calculation |
| [lineup/players/2025/data/samsung-2025-lineup-scale-league.csv](lineup/players/2025/data/samsung-2025-lineup-scale-league.csv), [lineup/players/2025/data/samsung-2025-lineup-scale-players-league.csv](lineup/players/2025/data/samsung-2025-lineup-scale-players-league.csv) | Productivity multipliers on the league-environment baseline: the same tables with the league average as ×1 | Model calculation |
| [lineup/players/2025/data/kbo-2025-lineup-scale-league.csv](lineup/players/2025/data/kbo-2025-lineup-scale-league.csv), [lineup/players/2025/data/kbo-2025-lineup-scale-league-rank.csv](lineup/players/2025/data/kbo-2025-lineup-scale-league-rank.csv) | Productivity multipliers on the league-environment baseline, 10 teams: best and worst lineups and productivity rank by slot for each team and multiplier | Model calculation |
| [lineup/players/2025/data/kbo-2025-lineup-innings.csv](lineup/players/2025/data/kbo-2025-lineup-innings.csv), [lineup/players/2025/data/kbo-2025-lineup-innings-rank.csv](lineup/players/2025/data/kbo-2025-lineup-innings-rank.csv), [lineup/players/2025/data/kbo-2025-lineup-innings-ace.csv](lineup/players/2025/data/kbo-2025-lineup-innings-ace.csv), [lineup/synthetic/data/slot-innings.csv](lineup/synthetic/data/slot-innings.csv) | Short games: best and worst orders, players by slot and the loss with the best batter fixed, by game length, and slot changes in synthetic lineups | Model calculation |
| [lineup/synthetic/data/amateur-env.csv](lineup/synthetic/data/amateur-env.csv), [lineup/synthetic/data/amateur-slot.csv](lineup/synthetic/data/amateur-slot.csv), [lineup/synthetic/data/amateur-ace.csv](lineup/synthetic/data/amateur-ace.csv), [lineup/synthetic/data/amateur-check.csv](lineup/synthetic/data/amateur-check.csv) | Amateur-style lineups: environments, slot of the best hitter and loss when fixed, ace-only lineups, exhaustive check | Model calculation |

### Model and validation

| File | Contents | Source |
| --- | --- | --- |
| [model/data/runner-rates-mlb.csv](model/data/runner-rates-mlb.csv) | sit-val default and measured baserunning values, MLB 2024 and 2025 | Computed from Retrosheet plate appearance records |
| [model/data/runner-actual-runs.csv](model/data/runner-actual-runs.csv) | Runs per plate appearance when the baserunning values and the handling of reaching on error are changed (MLB 2024 and 2025, KBO 2025) | Model calculation |

### Appendix

| File | Contents | Source |
| --- | --- | --- |
| [appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv](appendix/data/mlb-re24-actual-vs-sitval-2024-2025.csv) | Actual expected runs by state in the MLB 2024 and 2025 regular seasons (`actual_re`), the sit-val default-baserunning model fed the league batting of the same season (`sitval_default`) and plate appearances by state (`pa`) | Computed from Retrosheet plate appearance records |
| [appendix/data/bunt-by-batting-average.csv](appendix/data/bunt-by-batting-average.csv) | Results of the appendix bunt experiment (by batting average): results by environment and average, and the OPS of each step | Model calculation |

### How the data was made

- Actual expected runs use only plate appearances of innings 1\~8 and the top of the 9th (walk-offs and extra-inning tiebreakers excluded).
- Innings that did not end with 3 outs were also removed.
- In model inputs, hit-by-pitches are counted as walks and reaching on error as outs, and sacrifice bunts are removed.
- Collected on 2026-12-23\~24.
- Model values were recomputed with sit-val-core v0.1.1 on 2026-12-26.
- The information used here was obtained free of charge from and is copyrighted by Retrosheet. Interested parties may contact Retrosheet at "www.retrosheet.org".

## Analysis

```bash
python3 -m venv analysis/.venv && analysis/.venv/bin/pip install -r analysis/requirements.txt
```

- Scripts that use the sit-val engine need node and npm.
  - The engine version is pinned in `analysis/sitval/package.json` (currently v0.1.1).
  - On first run, `npm install` is done automatically in `analysis/sitval/`.
  - To upgrade, change the release address in `analysis/sitval/package.json`.
- Downloaded originals (Retrosheet) accumulate in `analysis/work/` (excluded from git).
  - To use another location, give the path in the `ANALYSIS_WORK` environment variable.
- Neither the originals nor the download scripts of the KBO record room records and NAVER Sports play-by-play text are published.
  - Player tables have only plate appearance result probabilities (seven decimals) and ranks, and league tables only league-average probabilities.
    - Publishing probabilities with this many digits lets the plate appearances of many players be estimated backwards.
    - With fewer digits, lineup values in the productivity multiplier experiment change by more than 0.0001 runs and the results cannot be reproduced.
  - `lineup/scripts/dispersion.py`, `lineup/scripts/uncertainty.py` and `lineup/scripts/distribution-stability.py`, which need plate appearances or the record room's OBP and SLG, and `analysis/build-kbo-inputs.py`, which makes the tables, run only with the originals in `analysis/work/kbo/`.
  - `lineup/scripts/runner-profiles.py`, which extracts new baserunning values, needs the play-by-play originals.
  - The other lineup and bunt scripts can be rerun from the tables in the repository alone.
- Scripts are in `scripts/` of the experiment folders (`bunt/scripts/`, `lineup/scripts/`, `model/scripts/`, `appendix/scripts/`), and code shared by several experiments in `analysis/`.
  - Paths and commands below are relative to the repository root (e.g. `analysis/.venv/bin/python bunt/scripts/by-ops.py`).
  - Shared code: `paths.py` (paths), `kbo.py` (reading KBO inputs), `sitval_engine.py` (engine calls), `stats.py` (confidence intervals, rank correlation, permutation tests, Holm correction, multinomial resampling; fixed random seed).
  - The environments, batter steps and bunt outcome distribution of the bunt experiment are in `bunt/scripts/envs.py`.
  - Calculations run with node (`.mjs`) share the engine package, so they are all in `analysis/sitval/`.

### Shared (`analysis/`)

| Script | What it does | Originals needed |
| --- | --- | --- |
| `analysis/fetch/fetch-retrosheet.py 1990 2026` | Retrosheet plate appearance records by year (about 270 MB) | None |
| `analysis/build-retrosheet-pa.py 1990 2026` | Builds the input (`work/retrosheet/pa.pkl`) of scripts whose source is Retrosheet | Retrosheet |
| `analysis/build-kbo-inputs.py` | Builds the published input tables (player probabilities and ranks, league-average probabilities) from KBO record room originals | KBO record room originals in `work/kbo/` (not published) |
| `analysis/check-reproduce.py [base commit]` | Reproducibility check: compares the CSVs in the repository with those of a base commit (default `HEAD`) and checks the column descriptions in `datapackage.json` | git |

### Bunt experiment (`bunt/scripts/`)

| Script | What it does | Originals needed |
| --- | --- | --- |
| `bunt/scripts/by-ops.py` | Bunt experiment: bunt gain or loss by batter productivity (OPS) in the real leagues and scoring environments (1\~10 runs per 9). Saves to `bunt/league/data/` and `bunt/runs/data/` | League-average probabilities and totals and the bunt outcome distribution in `data/`, sit-val |
| `bunt/scripts/amateur.py` | Bunt experiment: safe rate above which bunting pays, and environments of 1\~30 runs per 9 innings. Results go to `bunt/league/data/` and `bunt/runs/data/` | League average probabilities and totals in `data/`, the bunt outcome distribution, sit-val |
| `bunt/scripts/weak-defense.py` | Bunt experiment: safe rate with reaching on error added, and scoring-matched comparisons. Results go to `bunt/league/data/` | League average probabilities and bunt outcome distribution in `data/`, sit-val |
| `bunt/scripts/steal.py` | Bunt experiment: stealing then swinging compared with swinging away and bunting. Results go to `bunt/league/data/` | League average probabilities and bunt outcome distribution in `data/`, sit-val |
| `bunt/scripts/uncertainty.py` | 95% intervals and sensitivity of the bunt experiment (a little over a minute, fixed random seed). Saves to `bunt/uncertainty/data/` | League-average probabilities and totals and bunt outcome distribution in `data/`, league baserunning values, sit-val |
| `bunt/scripts/mlb-outcomes.py` | Outcome distribution of MLB bunted balls for the bunt experiment → `data/` | Retrosheet |

### Lineup experiment (`lineup/scripts/`)

| Script | What it does | Originals needed |
| --- | --- | --- |
| `lineup/scripts/extremes.py` | Lineup experiment: exhaustive 9! orders per team (about 2 minutes per team). Saves to `lineup/players/2025/data/` | Player table in `data/`, sit-val |
| `lineup/scripts/distribution.py [--reuse]` | Run distribution: keeps all 9! values per team and produces the distribution and slots by player (5\~20 minutes on 6 cores). Per-permutation values go to `work/lineup-distribution/`, the rest to `lineup/players/2025/data/`. `--reuse` reuses the saved per-permutation values | Player table in `data/`, results of `lineup/scripts/extremes.py` (for checking), sit-val |
| `lineup/scripts/distribution-stability.py` | Run distribution: resamples players' plate appearances and compares the best, PA, games and OPS orders (a little over a minute, fixed seed) | Results of `lineup/scripts/distribution.py`, sit-val, KBO record room originals in `work/kbo/` (not published) |
| `lineup/scripts/team-pages.py` | Builds the team pages and charts (`lineup/players/2025/<team>/`) from the result tables. Does no calculation | Tables in `lineup/players/2025/data/` |
| `lineup/scripts/rank.py` | Attaches team productivity ranks to best and worst lineups and averages by slot | Player table in `data/`, best and worst lineups and player skill (results of `lineup/scripts/dispersion.py`), sit-val |
| `lineup/scripts/slot.py` | Synthetic lineups: importance of each batting order slot (including on-base and power types, and OBP and SLG) → `lineup/synthetic/data/` | League-average rates and player table in `data/`, sit-val |
| `lineup/scripts/slot-rank.py` | Synthetic lineups: average rank by slot over 5,000 lineups (about 3 hours on 6 cores, fixed seed) → `lineup/synthetic/data/` | Player table in `data/`, results of `lineup/scripts/extremes.py` (for the check), sit-val |
| `lineup/scripts/amateur-order.py` | Amateur-style lineups: best order and slot of the best hitter in 12 environments (2\~3 hours on 6 cores, fixed seed) → `lineup/synthetic/data/` | Player table in `data/`, sit-val |
| `lineup/scripts/runner-profiles.py` | Player-specific baserunning: extracts league and player values from play-by-play text into `lineup/players/2025/data/` | 2025 play-by-play text in `work/kbo-relay/` (not published) |
| `lineup/scripts/runner.py` | Player-specific baserunning: best and worst lineups by team. Pass a sit-val bundle from `ccc1384` or later in `SITVAL_CORE` | The baserunning values above, sit-val |
| `lineup/scripts/dispersion.py` | Compares the spread of player skill by team with the best − worst gap | The two lineup results above, sit-val, KBO record room originals in `work/kbo/` (not published) |
| `lineup/scripts/uncertainty.py` | Confidence intervals, correlation tests and multiple-comparison correction (a little over a minute, fixed seed). Saves to `lineup/players/2025/data/` | Results of `lineup/scripts/extremes.py` and `lineup/scripts/dispersion.py`, sit-val, KBO record room originals in `work/kbo/` (not published) |
| `lineup/scripts/scale.py [league]` | Productivity multipliers: best and worst lineups of the nine Samsung players by multiplier. With `league`, the league average is ×1 | Player abilities in `data/`, sit-val |
| `lineup/scripts/scale-league.py` | Productivity multipliers on the league-environment baseline, 10 teams: exhaustive 9! for 10 teams × 5 multipliers (a little over an hour on 6 cores) | Player abilities in `data/`, sit-val |
| `lineup/scripts/innings.py` | Short games: all 9! orders per team over 1, 3, 5, 7 and 9 innings (about 8 minutes on 6 cores) | Player table in `data/`, results of `lineup/scripts/extremes.py` and `lineup/scripts/rank.py`, sit-val |

### Model and validation (`model/scripts/`)

| Script | What it does | Raw data needed |
| --- | --- | --- |
| `model/scripts/runner-actual.py` | Runs per plate appearance with measured baserunning values. Saves to `model/data/` | Retrosheet 2024 and 2025, inputs in `data/`, KBO league-wide baserunning values, sit-val |

### Appendix (`appendix/scripts/`)

| Script | What it does | Originals needed |
| --- | --- | --- |
| `appendix/scripts/re24-vs-sitval.py 2024 2025` | Appendix model validation: compares actual MLB RE24 with sit-val model RE24. Saves the result table to `appendix/data/` | Retrosheet, sit-val |
| `appendix/scripts/bunt-outcome-re.py` | Appendix first bunt experiment: recomputation with the bunt outcome distribution | Retrosheet, RE24 table in `appendix/data/` |
| `appendix/scripts/markov-kbo-re24.py [ground-ball share]` | Appendix model validation: model RE24 and runs per plate appearance with KBO 2025 input | League-average probabilities in `data/`, sit-val |
| `appendix/scripts/bunt-by-batting-average.py` | Appendix bunt experiment (by batting average): bunt gain or loss by environment and average. Saves to `appendix/data/` | League-average probabilities and totals and bunt outcome distribution in `data/`, sit-val |

### Charts and reproducibility check

- Charts: the charts in the documents are Vega-Lite files (`.vl.json`) in `charts/` of each experiment folder, and read the tables in `data/` of the same folder as they are.
  - The Japanese (`.ja.vl.json`) and English (`.en.vl.json`) charts are made from the Korean ones by `analysis/translate-charts.py`.
  - The site builder runs no code, so scripts put the values a chart needs (the ◆ positions, for example) into tables in advance.
- Reproducibility check: on every push that changes `analysis/`, the `scripts/` of an experiment folder or the tables (`data/`, `data/` of an experiment folder), `.github/workflows/reproduce.yml` reruns the quick calculations (bunt, bunt uncertainty, player ranks) and compares them with the committed tables using `analysis/check-reproduce.py`.
  - Tolerance is 1e-4 for deterministic calculations and 0.01 for resampling intervals.
  - To rerun the exhaustive lineup search too, run it manually in Actions with `full` turned on (about 2 hours).
  - Scripts needing record room, play-by-play or Retrosheet originals, and `lineup/scripts/runner.py`, are not run.
- The script of the 2026-12-23 bunt experiment (KBO 2025 input, a comparison changing only the #5 and #6 hitters of a nine-man lineup) no longer exists.
  - Its design is in [Bunt experiment: first experiment](appendix/번트-실험-초기.md).
  - Rerunning it would require changing `analysis/sitval/run.mjs` to accept abilities per batter.
