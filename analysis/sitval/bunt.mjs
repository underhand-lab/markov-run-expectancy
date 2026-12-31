// 번트 실험: 환경(리그)과 현재 타자의 타율에 따라 무사 1루 강공과 번트의 기대 득점·득점 확률을 비교한다.
// 입력 JSON: {runner, envs: [{name, counts}|{name, from, target}], tiers: [타율...] 또는 scales: [배수...] + scale_base: 환경 이름,
//             outcomes: [{outs, runner_1b, runner_2b, runner_3b, runs, share}]}
// steal: true면 현재 타자 타석에서 무사 2루(steal_ok)와 1사 주자 없음(steal_out)의 값도 낸다(도루 후 강공).
// scales를 쓸 때 scale_base를 빼면 환경마다 그 환경의 평균 타자가 기준이다.
// error(from·target 환경에서도 쓴다): 인플레이 아웃(go, fo) 가운데 이 비율을 실책 출루로 보고 단타(1B)에 더한다.
// 번트 결과는 넷이다: success(항상 성공, 1사 2루), safe(전원 생존, 항상 무사 1·2루. 수비가 타자를 잡지 못하는 경우), nofail(outcomes에서 번트 실패를 빼고 남은 비율을 다시 100%로), actual(outcomes 그대로)
// 번트 실패: 아웃이 늘었는데 득점도 없고 2·3루 주자도 없는 결과(1루 주자가 진루하지 못했거나 병살)
// - tiers: 타율별 타자(그 환경 평균의 볼넷률·삼진률·안타 종류 비율을 지키고 타율만 바꿈)
// - scales: scale_base 환경 평균 타자의 볼넷·안타 비율을 배수만큼 늘리거나 줄인 타자. 모든 환경에서 같은 타자다
// - counts: 리그 타격 합계(bb, 1B, 2B, 3B, hr, so, go, fo)
// - from·target: from 환경의 평균 타자에서 볼넷·안타 비율을 같은 배수로 늘리거나 줄여, 9이닝 기대 득점이 target이 되게 만든다
// 타순: 1번 자리(현재 타자)만 타율별(배수별) 타자, 나머지 8명은 그 환경의 평균 타자. 상태 가치는 이닝 끝까지의 값이다.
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

// 인플레이 아웃의 e를 실책 출루(단타)로 바꾼다.
const withError = (a, e) => (e ? { ...a, '1B': a['1B'] + e * (a.go + a.fo), go: a.go * (1 - e), fo: a.fo * (1 - e) } : a);

function fit(base, target, error) {
  let lo = 0.01, hi = 1 / sum(base, ['bb', ...HITS]) - 1e-6;
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2;
    if (gameRuns(withError(scale(base, mid), error)) < target) lo = mid; else hi = mid;
  }
  return { ability: withError(scale(base, (lo + hi) / 2), error), factor: (lo + hi) / 2 };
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
  if (e.counts) ability = withError(normalize(e.counts), e.error);
  else ({ ability, factor } = fit(envs[e.from].ability, e.target, e.error));
  envs[e.name] = { ability };
  const runs9 = gameRuns(ability);
  const envAvg = sum(ability, HITS) / (1 - ability.bb);
  const envTb = ability['1B'] + 2 * ability['2B'] + 3 * ability['3B'] + 4 * ability.hr;
  const envOps = ability.bb + sum(ability, HITS) + envTb / (1 - ability.bb);
  const levels = inp.scales
    ? inp.scales.map((k) => ({ key: { k }, t: scale(inp.scale_base ? envs[inp.scale_base].ability : ability, k) }))
    : inp.tiers.map((avg) => ({ key: { avg }, t: tier(ability, avg) }));
  for (const { key, t } of levels) {
    if (!t) { results.push({ env: e.name, ...key, error: '볼넷·삼진·안타 합이 1을 넘는다' }); continue; }
    const tb = t['1B'] + 2 * t['2B'] + 3 * t['3B'] + 4 * t.hr;
    const { re, score } = solveInning([t, ...Array(8).fill(ability)], runner);
    const swing = index(0, 0, 1, 0, 0), success = index(1, 1, 0, 1, 0), safe = index(1, 0, 1, 1, 0);
    let mixRE = 0, mixScore = 0, okRE = 0, okScore = 0, okShare = 0;
    for (const o of inp.outcomes) {
      const s = index(1, o.outs, o.runner_1b, o.runner_2b, o.runner_3b);
      const r = o.share * (o.runs + re[s]), p = o.share * (o.runs > 0 ? 1 : score[s]);
      mixRE += r;
      mixScore += p;
      if (o.outs > 0 && !o.runs && !o.runner_2b && !o.runner_3b) continue;
      okRE += r;
      okScore += p;
      okShare += o.share;
    }
    results.push({
      env: e.name, env_runs9: runs9, env_factor: factor, env_avg: envAvg, env_obp: ability.bb + sum(ability, HITS), env_ops: envOps,
      ...key, avg: sum(t, HITS) / (1 - t.bb), obp: t.bb + sum(t, HITS), slg: tb / (1 - t.bb), ops: t.bb + sum(t, HITS) + tb / (1 - t.bb),
      swing_re: re[swing], swing_score: score[swing],
      success_re: re[success], success_score: score[success],
      safe_re: re[safe], safe_score: score[safe],
      nofail_re: okShare ? okRE / okShare : null, nofail_score: okShare ? okScore / okShare : null,
      actual_re: mixRE, actual_score: mixScore,
      ...(inp.steal ? {
        steal_ok_re: re[index(0, 0, 0, 1, 0)], steal_ok_score: score[index(0, 0, 0, 1, 0)],
        steal_out_re: re[index(0, 1, 0, 0, 0)], steal_out_score: score[index(0, 1, 0, 0, 0)],
      } : {}),
    });
  }
}
console.log(JSON.stringify(results));
