// 타순 실험(가상 타선): 9! 전수 계산 대신 맞바꾸기 + 옮기기 언덕 오르기로 최선·최악 타순을 찾는다.
// 무작위 출발점 STARTS개에서 시작해, 두 자리를 맞바꾸거나 한 타자를 다른 자리로 옮긴 타순 중 가장 나아지는 것으로 옮겨 가다가
// 더 나아지지 않으면 멈춘다. 전역 최선을 보장하지 않는다(10개 구단 전수 결과와의 대조는 lineup/scripts/slot-rank.py).
// 출발점의 난수는 시드를 고정해, 같은 입력 파일이면 결과가 같다.
// 사용: node lineup-search.mjs 입력.json 출력.json
// 입력 JSON: {runner, teams: [{team, players: [{name, ability}]}]}
import { readFileSync, writeFileSync } from 'node:fs';
import { createOrderEvaluator } from '@underhand-lab/sit-val-core';

const STARTS = 4;
let seed = 12345;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;

function neighbors(o) {
  const out = [];
  for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) {
    if (i < j) { const a = [...o]; [a[i], a[j]] = [a[j], a[i]]; out.push(a); }
    if (Math.abs(i - j) > 1) { const b = [...o]; b.splice(j, 0, ...b.splice(i, 1)); out.push(b); }
  }
  return out;
}

// sign: +1 최선, -1 최악
function search(evaluate, sign) {
  const cache = new Map();
  const f = (o) => { const k = o.join(''); let v = cache.get(k); if (v === undefined) cache.set(k, v = sign * evaluate(o)); return v; };
  let best = { v: -Infinity };
  for (let s = 0; s < STARTS; s++) {
    let cur = [0, 1, 2, 3, 4, 5, 6, 7, 8];
    for (let i = 8; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [cur[i], cur[j]] = [cur[j], cur[i]]; }
    let v = f(cur);
    for (;;) {
      let next = null;
      for (const c of neighbors(cur)) { const x = f(c); if (x > v + 1e-12) { v = x; next = c; } }
      if (!next) break;
      cur = next;
    }
    if (v > best.v) best = { v, order: cur };
  }
  return { value: sign * best.v, order: best.order, evals: cache.size };
}

const [inFile, outFile] = process.argv.slice(2);
const inp = JSON.parse(readFileSync(inFile, 'utf8'));
writeFileSync(outFile, JSON.stringify(inp.teams.map((t) => {
  const evaluate = createOrderEvaluator(t.players.map((p) => p.ability), inp.runner);
  return { team: t.team, best: search(evaluate, 1), worst: search(evaluate, -1) };
})));
