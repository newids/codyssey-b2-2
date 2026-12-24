"""trace_lib.sh가 명령마다 부른다. 현재 폴더의 Git 상태를 JSON 한 줄로 출력한다."""
import json
import pathlib
import subprocess
import sys

WATCHED = ("docs/CONTRIBUTING.md", "tests/test_string_utils.py")


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    return result.stdout.rstrip("\n") if result.returncode == 0 else ""


def snapshot() -> dict:
    lines = git("log", "--all", "--topo-order", "--reverse", "--format=%H%x00%P%x00%an%x00%s", "--exclude=refs/stash").splitlines()
    commits = [dict(zip(("id", "parents", "who", "subject"), line.split("\0"))) for line in lines]
    refs = [line.split(" ") for line in git("for-each-ref", "--format=%(refname) %(objectname)", "refs/heads", "refs/remotes").splitlines()]
    stash_ids = set(git("log", "-g", "--format=%H %P", "refs/stash").split()) if git("rev-parse", "-q", "--verify", "refs/stash") else set()
    reachable = set(git("rev-list", "--branches", "--remotes").split())
    return {
        "commits": [{**c, "parents": c["parents"].split()} for c in commits if c["id"] in reachable or c["id"] not in stash_ids],
        "refs": dict(refs),
        "head": git("symbolic-ref", "-q", "--short", "HEAD"),
        "status": git("status", "--porcelain").splitlines(),
        "stash": git("stash", "list").splitlines(),
        "merging": bool(git("rev-parse", "-q", "--verify", "MERGE_HEAD")),
        "files": {name: pathlib.Path(name).read_text(encoding="utf-8") for name in WATCHED if pathlib.Path(name).exists()},
    }


def main(kind: str, value: str, output: str = "", who: str = "") -> None:
    event = {"kind": kind, "text": value}
    if kind == "run":
        event = {**event, "who": who, "out": pathlib.Path(output).read_text(encoding="utf-8").rstrip("\n"), "state": snapshot()}
    print(json.dumps(event, ensure_ascii=False))


if __name__ == "__main__":
    main(*sys.argv[1:])
