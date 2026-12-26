// 선수 실력: 그 선수 9명으로만 짠 타선의 9이닝 기대 득점. 주루는 모든 선수가 같은 값(입력 runner)이다.
// 입력 JSON: {runner, players: [{team, name, ability}]}
import { readFileSync } from 'node:fs';
import { createOrderEvaluator } from '@underhand-lab/sit-val-core';

const inp = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const ORDER = [0, 1, 2, 3, 4, 5, 6, 7, 8];
console.log(JSON.stringify(inp.players.map((p) => ({ team: p.team, name: p.name, solo: createOrderEvaluator(Array(9).fill(p.ability), inp.runner)(ORDER) }))));
