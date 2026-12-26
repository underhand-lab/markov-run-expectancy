"""sit-val 엔진 호출 도우미. sitval/의 sit-val-core 패키지(버전은 sitval/package.json)로 sitval/run.mjs를 node로 실행한다.
처음 실행할 때 sitval/에서 npm install을 한다(node, npm 필요)."""
import json, subprocess, tempfile
from paths import HERE

SITVAL = HERE / 'sitval'
RUN = SITVAL / 'run.mjs'
DEFAULT_RUNNER = {"passedball": 0.03, "s_r1_r2_safe": 0.1, "s_r1_r2_out": 0.03, "s_r2_r3_safe": 0.004, "s_r2_r3_out": 0.001,
                  "1B_r2_home_safe": 0.4, "1B_r2_home_out": 0.05, "1B_r2_r3_safe": 0.55, "1B_r1_r3_safe": 0.3, "1B_r1_r3_out": 0.05,
                  "1B_r1_r2_safe": 0.65, "2B_r1_home_safe": 0.7, "2B_r1_home_out": 0.05, "2B_r1_r3_safe": 0.25,
                  "fo_r3_home_safe": 0.85, "fo_r3_home_out": 0.05, "fo_r3_r3_safe": 0.1, "go_r1_r2_out": 0.3, "go_b_r1_out": 0.3}

def install():
    lock, mods = SITVAL / 'package-lock.json', SITVAL / 'node_modules'
    if not mods.exists() or (lock.exists() and mods.stat().st_mtime < (SITVAL / 'package.json').stat().st_mtime):
        subprocess.check_call(['npm', 'install', '--no-audit', '--no-fund', '--silent'], cwd=SITVAL)

def run(batter: dict, runner: dict = DEFAULT_RUNNER) -> dict:
    """batter: bb, 1B, 2B, 3B, hr, so, go, fo 합계. 반환: re24(아웃*8 + 3루*4 + 2루*2 + 1루 순서 24개), runs_per_pa"""
    install()
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
        json.dump({'batter': batter, 'runner': runner}, f)
    r = json.loads(subprocess.check_output(['node', str(RUN), f.name]))
    r['runs_per_pa'] = r['total_re'] / sum(r['pa_vector'])
    return r


def node(script: str, payload: dict) -> object:
    """sitval/의 다른 실행 도우미(script)를 payload JSON으로 실행하고 결과 JSON을 돌려준다."""
    install()
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
        json.dump(payload, f)
    return json.loads(subprocess.check_output(['node', str(SITVAL / script), f.name]))

