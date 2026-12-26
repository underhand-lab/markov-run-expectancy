// 주어진 타순들의 9이닝 기대 득점을 계산한다.
// 입력 JSON: {runner, teams: [{team, players: [{name, ability}], orders: [[이름 9개], ...]}]}
import { readFileSync } from 'node:fs';
import { createOrderEvaluator } from '@underhand-lab/sit-val-core';

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
console.log(JSON.stringify(inp.teams.map((t) => {
  const evaluate = createOrderEvaluator(t.players.map((p) => p.ability), inp.runner);
  const index = new Map(t.players.map((p, i) => [p.name, i]));
  return { team: t.team, values: t.orders.map((o) => evaluate(o.map((n) => index.get(n)))) };
})));
