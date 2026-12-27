// 타순 실험(득점 분포)의 엔진 수치 오차 확인: 같은 타순을 두 방법으로 계산한다.
//   sweep : createOrderEvaluator(타석마다 확률을 밀어 가며 더한다. 남은 확률 1e-10에서 멈춘다)
//   solve : calculateIndividualLineup(선형 방정식을 푼다). 모든 선수에게 같은 주루값을 준다
// 입력 JSON: {runner, teams: [{team, players: [{name, ability}], orders: [[선수 번호 0~8], ...]}]}
import { readFileSync } from 'node:fs';
import { createOrderEvaluator, calculateIndividualLineup } from '@underhand-lab/sit-val-core';

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const profiles = Array(9).fill(inp.runner);
console.log(JSON.stringify(inp.teams.map((t) => {
  const lineup = t.players.map((p) => p.ability);
  const evaluate = createOrderEvaluator(lineup, inp.runner);
  return {
    team: t.team,
    sweep: t.orders.map((o) => evaluate(o)),
    solve: t.orders.map((o) => calculateIndividualLineup(o.map((i) => lineup[i]), profiles, inp.runner.passedball).total_re),
  };
})));
