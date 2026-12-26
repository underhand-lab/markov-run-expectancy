// 타순 실험: 9명의 타순 362,880가지를 모두 계산해 9이닝 기대 득점이 가장 높은 타순과 가장 낮은 타순을 찾는다.
// 비교용으로 sit-val 앱의 타순 찾기(optimizeLineup, 공통 주루)의 결과도 함께 낸다.
// 입력 JSON: {runner, teams: [{team, players: [{name, ability}]}]}  (players 순서 = 기준 타순)
// skip_app: true면 앱 타순 찾기 비교를 건너뛴다(app_* 값이 null).
import { readFileSync } from 'node:fs';
import { createOrderEvaluator, optimizeLineup } from '@underhand-lab/sit-val-core';

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const out = [];
for (const t of inp.teams) {
  const lineup = t.players.map((p) => p.ability);
  const evaluate = createOrderEvaluator(lineup, inp.runner);
  const order = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  const values = new Float64Array(362880);
  let best = { v: -Infinity }, worst = { v: Infinity }, n = 0;
  // Heap 알고리즘으로 모든 순열을 돈다.
  const c = new Array(9).fill(0);
  const visit = () => {
    const v = evaluate(order);
    values[n++] = v;
    if (v > best.v) best = { v, order: [...order] };
    if (v < worst.v) worst = { v, order: [...order] };
  };
  visit();
  for (let i = 0; i < 9;) {
    if (c[i] < i) {
      const j = i % 2 === 0 ? 0 : c[i];
      [order[j], order[i]] = [order[i], order[j]];
      visit();
      c[i]++; i = 0;
    } else { c[i] = 0; i++; }
  }
  const sorted = Array.from(values).sort((a, b) => a - b);
  const app = (goal) => optimizeLineup(lineup, inp.runner, goal);
  const none = { foundRE: null, order: [] };
  const appBest = inp.skip_app ? none : app('best'), appWorst = inp.skip_app ? none : app('worst');
  out.push({
    team: t.team, n,
    base: evaluate([0, 1, 2, 3, 4, 5, 6, 7, 8]),
    best: best.v, best_order: best.order.map((i) => t.players[i].name),
    worst: worst.v, worst_order: worst.order.map((i) => t.players[i].name),
    median: sorted[sorted.length >> 1],
    app_best: appBest.foundRE, app_best_order: appBest.order.map((i) => t.players[i].name),
    app_worst: appWorst.foundRE, app_worst_order: appWorst.order.map((i) => t.players[i].name),
  });
  console.error(`${t.team} 완료`);
}
console.log(JSON.stringify(out));
