// 9인 타순의 한 이닝 안 기대 득점과 득점 확률(1점 이상)을 상태마다 구한다.
// 상태 = (타석에 설 타자 번호 0~8, 아웃, 3루, 2루, 1루), 216개 + 이닝 종료 1개.
import { matrixBuilder, TransitionEngine } from '@underhand-lab/sit-val-core';

const N = 216;
export const stateManager = {
  size: () => N,
  nextB: (b) => (b + 1) % 9,
  getIndex: (b, out, b3, b2, b1) => (out >= 3 ? N : b * 24 + out * 8 + b3 * 4 + b2 * 2 + b1),
  reverseState: (i) => [Math.floor(i / 24), Math.floor((i % 24) / 8), (i >> 2) & 1, (i >> 1) & 1, i & 1],
};
export const index = (b, out, b1, b2, b3) => stateManager.getIndex(b % 9, out, b3, b2, b1);

/** 흡수 마르코프 연쇄를 반복법으로 푼다. re[i]: 이닝 끝까지 더 낼 득점의 기대값, score[i]: 1점 이상 낼 확률 */
export function solveInning(lineup, runner) {
  const { P, P_zero, R } = matrixBuilder(lineup, runner, stateManager, new TransitionEngine());
  const re = new Float64Array(N + 1);
  const none = new Float64Array(N + 1); // 득점 없이 이닝이 끝날 확률
  none[N] = 1;
  for (let iter = 0; iter < 2000; iter++) {
    let delta = 0;
    for (let i = 0; i < N; i++) {
      let r = R[i][0], z = 0;
      const row = P[i], rowZ = P_zero[i];
      for (let j = 0; j <= N; j++) {
        if (row[j]) r += row[j] * re[j];
        if (rowZ[j]) z += rowZ[j] * none[j];
      }
      delta = Math.max(delta, Math.abs(r - re[i]), Math.abs(z - none[i]));
      re[i] = r; none[i] = z;
    }
    if (delta < 1e-12) break;
  }
  return { re, score: Array.from(none, (z) => 1 - z) };
}
