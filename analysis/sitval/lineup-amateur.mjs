// 타순 실험(사회인형 타선): 득점 수준과 타자 사이 흩어짐을 정해 타선을 만들고, 최선 타순과
// 팀 1위 타자를 자리마다 고정했을 때의 가장 좋은 타순을 언덕 오르기(맞바꾸기 + 옮기기)로 찾는다. 전역 최선을 보장하지 않는다.
// 타자: OPS = m × exp(s·z - s²/2). m은 뽑은 순서(1~9번)의 9이닝 기대 득점이 target이 되게 타선마다 정한다.
// shift가 있으면 OPS는 그대로 두고 출루율을 균형형에서 shift만큼 옮긴다(장타율은 반대로). 만들 수 없으면 옮기는 양을 줄인다.
// 사용: node lineup-amateur.mjs 입력.json 출력.json
// 입력 JSON: {runner, league: 리그 평균 타자, seed, lineups: [{id, target, s, z: [9], shift: [9]|null}]}
// lineups에 orders가 있으면 탐색하지 않고 그 타순들의 값만 낸다: [{id, ops, obp, values}]
// 출력: [{id, abilities, ops, obp, solo, top, best: {value, order}, fixed: [자리별 {value, order}]}]
import { readFileSync, writeFileSync } from 'node:fs';
import { createOrderEvaluator } from '@underhand-lab/sit-val-core';

const [inFile, outFile] = process.argv.slice(2);
const inp = JSON.parse(readFileSync(inFile, 'utf8'));
const LG = inp.league;
const ON = ['bb', '1B', '2B', '3B', 'hr'], OUT = ['so', 'go', 'fo'], SHORT = ['bb', '1B'], LONG = ['2B', '3B', 'hr'];
const sum = (a, ks) => ks.reduce((t, k) => t + a[k], 0);
const obp = (a) => sum(a, ON);
const ops = (a) => obp(a) + (a['1B'] + 2 * a['2B'] + 3 * a['3B'] + 4 * a.hr) / (1 - a.bb);
const ORDER = [0, 1, 2, 3, 4, 5, 6, 7, 8];

function bisect(lo, hi, low, n = 40) {
  for (let i = 0; i < n; i++) { const mid = (lo + hi) / 2; if (low(mid)) lo = mid; else hi = mid; }
  return (lo + hi) / 2;
}
const fill = (on, onTotal) => ({ ...on, ...Object.fromEntries(OUT.map((k) => [k, LG[k] / sum(LG, OUT) * (1 - onTotal)])) });
const scale = (f) => fill(Object.fromEntries(ON.map((k) => [k, LG[k] * f])), f * sum(LG, ON));
const fit = (target) => scale(bisect(0.01, 1 / sum(LG, ON) - 1e-6, (f) => ops(scale(f)) < target));

/** 출루율 on, OPS target인 타자. 볼넷·1루타는 x배, 2루타·3루타·홈런은 y배. 만들 수 없으면 null */
function shaped(target, on) {
  const make = (x) => {
    const y = (on - x * sum(LG, SHORT)) / sum(LG, LONG);
    return fill(Object.fromEntries(ON.map((k) => [k, LG[k] * (SHORT.includes(k) ? x : y)])), on);
  };
  const hi = on / sum(LG, SHORT);
  if (on >= 1 || on <= 0 || !(ops(make(hi)) <= target && target <= ops(make(0)))) return null;
  return make(bisect(0, hi, (x) => ops(make(x)) > target));
}

function batter(target, shift) {
  const base = fit(target);
  for (let d = shift, i = 0; d && i < 8; d /= 2, i++) {
    const a = shaped(target, obp(base) + d);
    if (a) return a;
  }
  return base;
}

function build({ target, s, z, shift }) {
  const w = z.map((v) => Math.exp(s * v - s * s / 2));
  const make = (m) => w.map((v, i) => batter(m * v, shift ? shift[i] : 0));
  // OPS가 가장 높은 타자도 아웃이 남도록 m의 위를 정한다.
  const cap = ops(scale(0.95 / sum(LG, ON))) / Math.max(...w);
  const m = bisect(0.05, Math.min(cap, 3), (v) => createOrderEvaluator(make(v), inp.runner)(ORDER) < target, 22);
  return make(m);
}

let seed = inp.seed;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

/** order에서 자리 pin(-1이면 없음)을 그대로 두고 나머지를 바꾼 이웃 */
function neighbors(order, pin) {
  const free = order.filter((_, i) => i !== pin), n = free.length, out = [];
  const put = (a) => (pin < 0 ? a : [...a.slice(0, pin), order[pin], ...a.slice(pin)]);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    if (i < j) { const a = [...free]; [a[i], a[j]] = [a[j], a[i]]; out.push(put(a)); }
    if (Math.abs(i - j) > 1) { const b = [...free]; b.splice(j, 0, ...b.splice(i, 1)); out.push(put(b)); }
  }
  return out;
}

function climb(start, pin, f) {
  let order = start, value = f(order);
  for (;;) {
    let next = null;
    for (const c of neighbors(order, pin)) { const x = f(c); if (x > value + 1e-9) { value = x; next = c; } }
    if (!next) return { value, order };
    order = next;
  }
}

writeFileSync(outFile, JSON.stringify(inp.lineups.map((spec) => {
  const abilities = build(spec);
  if (spec.orders) {
    const value = createOrderEvaluator(abilities, inp.runner);
    return { id: spec.id, ops: abilities.map(ops), obp: abilities.map(obp), values: spec.orders.map((o) => value(o)) };
  }
  const solo = abilities.map((a) => createOrderEvaluator(Array(9).fill(a), inp.runner)(ORDER));
  const top = solo.indexOf(Math.max(...solo));
  const evaluate = createOrderEvaluator(abilities, inp.runner);
  const cache = new Map();
  const f = (o) => { const k = o.join(''); let v = cache.get(k); if (v === undefined) cache.set(k, v = evaluate(o)); return v; };
  const better = (a, b) => (b.value > a.value + 1e-9 ? b : a);
  let best = { value: -Infinity };
  for (let s = 0; s < 3; s++) best = better(best, climb(shuffle([...ORDER]), -1, f));
  const fixed = ORDER.map((slot) => {
    const warm = [...best.order];
    const at = warm.indexOf(top);
    [warm[at], warm[slot]] = [warm[slot], warm[at]];
    const random = shuffle(ORDER.filter((i) => i !== top));
    random.splice(slot, 0, top);
    return better(climb(warm, slot, f), climb(random, slot, f));
  });
  for (const x of fixed) best = better(best, x);
  return { id: spec.id, abilities, ops: abilities.map(ops), obp: abilities.map(obp), solo, top, best, fixed, evals: cache.size };
})));
