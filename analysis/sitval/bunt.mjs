// 번트 실험: 환경(리그)과 현재 타자의 타율에 따라 무사 1루 강공과 번트의 기대 득점·득점 확률을 비교한다.
// 입력 JSON: {runner, envs: [{name, counts}|{name, from, target}], tiers: [타율...], outcomes: [{outs, runner_1b, runner_2b, runner_3b, runs, share}]}
// - counts: 리그 타격 합계(bb, 1B, 2B, 3B, hr, so, go, fo)
// - from·target: from 환경의 평균 타자에서 볼넷·안타 비율을 같은 배수로 늘리거나 줄여, 9이닝 기대 득점이 target이 되게 만든다
// 타순: 1번 자리(현재 타자)만 타율별 타자, 나머지 8명은 그 환경의 평균 타자. 상태 가치는 이닝 끝까지의 값이다.
import { readFileSync } from 'node:fs';
import { createOrderEvaluator } from '@underhand-lab/sit-val-core';
import { solveInning, index } from './inning.mjs';

const KEYS = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo'];
const HITS = ['1B', '2B', '3B', 'hr'];
const OUTS = ['so', 'go', 'fo'];
const sum = (o, ks) => ks.reduce((s, k) => s + o[k], 0);

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const runner = inp.runner;

const normalize = (c) => { const t = sum(c, KEYS); return Object.fromEntries(KEYS.map((k) => [k, c[k] / t])); };
const gameRuns = (ability) => createOrderEvaluator(Array(9).fill(ability), runner)([0, 1, 2, 3, 4, 5, 6, 7, 8]);

// 볼넷·안타를 f배로 하고 아웃 세 종류는 비율을 지킨 채 나머지를 채운다.
function scale(base, f) {
  const on = KEYS.filter((k) => !OUTS.includes(k));
  const onTotal = sum(base, on) * f;
  if (onTotal >= 1) return null;
  const outTotal = sum(base, OUTS);
  return Object.fromEntries(KEYS.map((k) => [k, on.includes(k) ? base[k] * f : base[k] / outTotal * (1 - onTotal)]));
}

function fit(base, target) {
  let lo = 0.01, hi = 1 / sum(base, ['bb', ...HITS]) - 1e-6;
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2;
    if (gameRuns(scale(base, mid)) < target) lo = mid; else hi = mid;
  }
  return { ability: scale(base, (lo + hi) / 2), factor: (lo + hi) / 2 };
}

// 타율 avg인 타자: 환경 평균의 볼넷률·삼진률·안타 종류 비율·땅볼:뜬공을 지키고 타율(안타 / (타석 - 볼넷))만 바꾼다.
function tier(env, avg) {
  const hits = avg * (1 - env.bb);
  const rest = 1 - env.bb - env.so - hits;
  if (rest < 0) return null;
  const hitTotal = sum(env, HITS), bip = env.go + env.fo;
  const a = { bb: env.bb, so: env.so, go: rest * env.go / bip, fo: rest * env.fo / bip };
  for (const k of HITS) a[k] = hits * env[k] / hitTotal;
  return a;
}

const envs = {};
const results = [];
for (const e of inp.envs) {
  let ability, factor = 1;
  if (e.counts) ability = normalize(e.counts);
  else ({ ability, factor } = fit(envs[e.from].ability, e.target));
  envs[e.name] = { ability };
  const runs9 = gameRuns(ability);
  const envAvg = sum(ability, HITS) / (1 - ability.bb);
  for (const avg of inp.tiers) {
    const t = tier(ability, avg);
    if (!t) { results.push({ env: e.name, avg, error: '볼넷·삼진·안타 합이 1을 넘는다' }); continue; }
    const { re, score } = solveInning([t, ...Array(8).fill(ability)], runner);
    const swing = index(0, 0, 1, 0, 0), success = index(1, 1, 0, 1, 0);
    let mixRE = 0, mixScore = 0;
    for (const o of inp.outcomes) {
      const s = index(1, o.outs, o.runner_1b, o.runner_2b, o.runner_3b);
      mixRE += o.share * (o.runs + re[s]);
      mixScore += o.share * (o.runs > 0 ? 1 : score[s]);
    }
    results.push({
      env: e.name, env_runs9: runs9, env_factor: factor, env_avg: envAvg, env_obp: ability.bb + sum(ability, HITS),
      avg, obp: t.bb + sum(t, HITS),
      swing_re: re[swing], swing_score: score[swing],
      success_re: re[success], success_score: score[success],
      actual_re: mixRE, actual_score: mixScore,
    });
  }
}
console.log(JSON.stringify(results));
