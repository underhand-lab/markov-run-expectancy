// sit-val-core 엔진으로 9명 모두 같은 리그 평균 타자인 타순의 RE24를 계산한다.
// 입력 JSON: {batter: 타격 합계(bb, 1B, 2B, 3B, hr, so, go, fo), runner: 주루값}
import { readFileSync } from 'node:fs';
import { calculateLineupRE, CpuMatrixCalculator } from '@underhand-lab/sit-val-core';

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const c = inp.batter;
const keys = ['bb', '1B', '2B', '3B', 'hr', 'so', 'go', 'fo'];
const pa = keys.reduce((s, k) => s + c[k], 0);
const ability = Object.fromEntries(keys.map((k) => [k, c[k] / pa]));
const r = await calculateLineupRE(Array(9).fill(ability), inp.runner, new CpuMatrixCalculator());
console.log(JSON.stringify({ re24: r.R[0], total_re: r.total_re, pa_vector: r.pa_vector }));
