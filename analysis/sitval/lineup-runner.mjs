// 타순 실험(선수별 주루): 구단마다 최선·최악 타순을 주루 조건별로 찾는다.
//   common : 모든 선수에게 같은 주루값(입력 runner)
//   player : 선수별 주루값(입력 players[].runner)
//   old    : 선수별 주루값을 이전 탐색(v0.1.1)으로 찾은 결과
// 정확 탐색(sit-val ccc1384의 optimizeLineup)은 SITVAL_CORE 환경 변수의 모듈에서, 비교용 이전 탐색은 설치된 v0.1.1에서 가져온다.
// 입력 JSON: {runner, teams: [{team, players: [{name, ability, runner}]}]}
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import * as v011 from '@underhand-lab/sit-val-core';

const exact = process.env.SITVAL_CORE ? await import(pathToFileURL(process.env.SITVAL_CORE).href) : v011;
const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const pb = inp.runner.passedball;
const out = [];
for (const t of inp.teams) {
  const lineup = t.players.map((p) => p.ability);
  const profiles = t.players.map((p) => p.runner);
  const names = (o) => o.map((i) => t.players[i].name);
  const playerRE = (o) => exact.calculateIndividualLineup(o.map((i) => lineup[i]), o.map((i) => profiles[i]), pb).total_re;
  const commonRE = exact.createOrderEvaluator(lineup, inp.runner);
  const row = { team: t.team };
  for (const goal of ['best', 'worst']) {
    const c = exact.optimizeLineup(lineup, inp.runner, goal);
    row[`common_${goal}`] = c.foundRE;
    row[`common_${goal}_order`] = names(c.order);
    row[`common_${goal}_under_player`] = playerRE(c.order);
    const t0 = performance.now();
    const p = exact.optimizeLineup(lineup, inp.runner, goal, profiles);
    row[`player_${goal}_sec`] = (performance.now() - t0) / 1000;
    row[`player_${goal}`] = p.foundRE;
    row[`player_${goal}_order`] = names(p.order);
    // 두 타자 맞바꾸기 36가지로 더 나은(나쁜) 타순이 없는지 확인한다.
    const sign = goal === 'best' ? 1 : -1;
    let swapGain = -Infinity;
    for (let i = 0; i < 9; i++) for (let j = i + 1; j < 9; j++) {
      const o = [...p.order];
      [o[i], o[j]] = [o[j], o[i]];
      swapGain = Math.max(swapGain, sign * (playerRE(o) - p.foundRE));
    }
    row[`player_${goal}_swap_gain`] = swapGain;
    // 이전 탐색(v0.1.1, 공통 주루로 10개 고른 뒤 선수별 주루로 다시 고름)
    const old = v011.optimizeLineup(lineup, inp.runner, goal, profiles);
    row[`old_${goal}`] = old.foundRE;
    row[`old_${goal}_order`] = names(old.order);
  }
  row.base_player = playerRE([0, 1, 2, 3, 4, 5, 6, 7, 8]);
  row.base_common = commonRE([0, 1, 2, 3, 4, 5, 6, 7, 8]);
  out.push(row);
  console.error(`${t.team} 완료 (${row.player_best_sec.toFixed(1)}s, ${row.player_worst_sec.toFixed(1)}s)`);
}
console.log(JSON.stringify(out));
