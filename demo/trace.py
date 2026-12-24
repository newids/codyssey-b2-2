"""scripts/demo_*.sh를 실제로 실행하고 명령마다 Git 상태를 기록한다.

스크립트 사본을 임시 폴더에서 실행하므로 팀 저장소와 원본 스크립트는 바뀌지 않는다.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, Iterable, List

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "scripts"


def trace(name: str) -> List[dict]:
    """scripts/<name>.sh의 기록을 순서대로 돌려준다."""
    with tempfile.TemporaryDirectory() as folder:
        root = pathlib.Path(folder)
        shutil.copy(SCRIPTS / f"{name}.sh", root / f"{name}.sh")
        shutil.copy(SCRIPTS / "_demo_lib.sh", root / "_real_lib.sh")
        shutil.copy(HERE / "trace_lib.sh", root / "_demo_lib.sh")
        log = root / "events.jsonl"
        # GIT_DIR 같은 변수가 남아 있으면(훅, git rebase -x) 연습용 명령이 진짜 저장소에 실행되므로 모두 뺀다
        clean = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env = {**clean, "TMPDIR": folder, "TRACE_LOG": str(log), "TRACE_OUTPUT": str(root / "output.txt"),
               "TRACE_SNAPSHOT": str(HERE / "trace_snapshot.py"), "LC_ALL": "C.UTF-8", "DEMO_PAUSE": "0",
               "PATH": os.pathsep.join([str(pathlib.Path(sys.executable).parent), os.environ["PATH"]])}
        result = subprocess.run(["bash", str(root / f"{name}.sh")], env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if result.returncode != 0:
            raise RuntimeError(f"{name}.sh 실행에 실패했습니다: {result.stderr.strip()}")
        return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]


def trace_all(names: Iterable[str]) -> Dict[str, List[dict]]:
    names = list(names)
    with ThreadPoolExecutor(max_workers=len(names)) as pool:
        return dict(zip(names, pool.map(trace, names)))
