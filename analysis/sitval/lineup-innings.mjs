// 타순 실험(짧은 경기): 타순의 1·3·5·7·9이닝 기대 득점을 한 번에 구한다.
// sit-val-core의 createOrderEvaluator는 9이닝이 고정이라, 같은 방식(타석마다 이닝별 상태 분포를 밀어 간다)으로 다시 쓰고
// 이닝마다 득점을 따로 모은다. N이닝 기대 득점은 1~N회 득점의 합이다.
// 입력 JSON: {runner, players: [{ability}], orders?: [[타자 번호 9개]...]}
//   orders가 있으면 그 타순들의 값만 낸다: {values: [[이닝 수별 값]...]}
//   없으면 9명의 타순 362,880가지를 모두 계산해 이닝 수별 최선·최악 타순과 (타자, 자리)마다의 가장 높은 값을 낸다.
import { readFileSync } from 'node:fs';
import { matrixBuilder, TransitionEngine } from '@underhand-lab/sit-val-core';

const INNINGS = [1, 3, 5, 7, 9];
const LAST = 9, STATES = 24, STRIDE = STATES + 1;
const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));

const oneBatter = {
  size: () => STATES,
  nextB: () => 0,
  getIndex: (_, out, b3, b2, b1) => out * 8 + b3 * 4 + b2 * 2 + b1,
  reverseState: (i) => [0, i >> 3, (i >> 2) & 1, (i >> 1) & 1, i & 1],
};
const engine = new TransitionEngine();
const batters = inp.players.map(({ ability }) => {
  const { P, R } = matrixBuilder([ability], inp.runner, oneBatter, engine);
  const edges = P.slice(0, STATES).flatMap((row, from) => row.flatMap((p, to) => (p > 0 ? [from, to, p] : [])));
  return { edges: Float64Array.from(edges), rewards: Float64Array.from(R, ([r]) => r) };
});

let current = new Float64Array(STRIDE * (LAST + 1));
let next = new Float64Array(current.length);
const byInning = new Float64Array(LAST);

function evaluate(order) {
  current.fill(0);
  byInning.fill(0);
  current[0] = 1;
  for (let plate = 0; plate < 5000; plate++) {
    const { edges, rewards } = batters[order[plate % 9]];
    next.fill(0);
    let remaining = 0;
    const lastInning = Math.min(LAST - 1, Math.floor(plate / 3));
    for (let inning = 0; inning <= lastInning; inning++) {
      const base = inning * STRIDE;
      let mass = 0, runs = 0;
      for (let s = 0; s < STATES; s++) {
        mass += current[base + s];
        runs += current[base + s] * rewards[s];
      }
      byInning[inning] += runs;
      if (mass < 1e-13) continue;
      remaining += mass;
      for (let k = 0; k < edges.length; k += 3) {
        const to = edges[k + 1] === STATES ? base + STRIDE : base + edges[k + 1];
        next[to] += current[base + edges[k]] * edges[k + 2];
      }
    }
    [current, next] = [next, current];
    if (remaining < 1e-10) {
      let total = 0, inning = 0;
      return INNINGS.map((n) => { while (inning < n) total += byInning[inning++]; return total; });
    }
  }
  throw new Error('아웃 확률이 너무 낮아 타순을 비교할 수 없습니다.');
}

if (inp.orders) {
  console.log(JSON.stringify({ values: inp.orders.map(evaluate) }));
} else {
  const best = INNINGS.map(() => ({ value: -Infinity })), worst = INNINGS.map(() => ({ value: Infinity }));
  // fixed[이닝 수][타자][자리]: 그 타자를 그 자리에 둔 타순 가운데 가장 높은 값
  const fixed = INNINGS.map(() => Array.from({ length: 9 }, () => Array(9).fill(-Infinity)));
  const order = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  let n = 0;
  const visit = () => {
    const v = evaluate(order);
    n++;
    for (let h = 0; h < INNINGS.length; h++) {
      if (v[h] > best[h].value + 1e-9) best[h] = { value: v[h], order: [...order] };
      if (v[h] < worst[h].value - 1e-9) worst[h] = { value: v[h], order: [...order] };
      for (let s = 0; s < 9; s++) if (v[h] > fixed[h][order[s]][s]) fixed[h][order[s]][s] = v[h];
    }
  };
  // Heap 알고리즘
  const c = new Array(9).fill(0);
  visit();
  for (let i = 0; i < 9;) {
    if (c[i] < i) {
      const j = i % 2 === 0 ? 0 : c[i];
      [order[j], order[i]] = [order[i], order[j]];
      visit();
      c[i]++; i = 0;
    } else { c[i] = 0; i++; }
  }
  console.log(JSON.stringify({ n, innings: INNINGS, best, worst, fixed, fullBest: evaluate(best.at(-1).order) }));
}
