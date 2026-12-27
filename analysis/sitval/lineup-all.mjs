// 타순 실험(득점 분포): 9명의 타순 362,880가지 값을 모두 배정밀도 그대로 파일에 쓴다.
// 순서는 입력 선수 번호(0~8)의 사전순이다(파이썬 itertools.permutations(range(9))와 같다).
// 입력 JSON: {runner, players: [{name, ability}], out: 결과 파일 경로(리틀 엔디언 float64)}
import { readFileSync, writeFileSync } from 'node:fs';
import { createOrderEvaluator } from '@underhand-lab/sit-val-core';

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const evaluate = createOrderEvaluator(inp.players.map((p) => p.ability), inp.runner);
const values = new Float64Array(362880);
const order = [], used = new Array(9).fill(false);
let n = 0;
const visit = () => {
  if (order.length === 9) { values[n++] = evaluate(order); return; }
  for (let i = 0; i < 9; i++) {
    if (used[i]) continue;
    used[i] = true; order.push(i);
    visit();
    order.pop(); used[i] = false;
  }
};
visit();
writeFileSync(inp.out, Buffer.from(values.buffer));
console.log(JSON.stringify({ n }));
