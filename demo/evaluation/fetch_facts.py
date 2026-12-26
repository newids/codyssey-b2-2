"""github.json에 없는 저장소 설정과 승인 기록을 demo/evaluation/facts.json에 저장한다.

    python3 -m demo.evaluation.fetch_facts      # gh 로그인 필요. 읽기만 하고 GitHub은 바꾸지 않는다

영상은 이 파일만 읽으므로 나중에 PR이 더 병합되어도 내용이 바뀌지 않는다. UNTIL까지의 기록만 다룬다.
"""
import datetime
import json
import pathlib
import subprocess
import sys

REPO = "newids/codyssey-b2-2"
TARGET = pathlib.Path(__file__).with_name("facts.json")
UNTIL = "42341fe"  # PR #29의 병합 커밋. 영상이 다루는 main의 끝


def gh_json(*args: str):
    return json.loads(subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout)


def main_history() -> list:
    """main의 첫 부모 기록(병합 순서)을 오래된 것부터 읽는다."""
    log = subprocess.run(["git", "log", "--first-parent", "--reverse", "--format=%h%x09%s", UNTIL], capture_output=True, text=True, check=True).stdout
    return [line.split("\t", 1) for line in log.splitlines()]


def fetch() -> dict:
    settings = gh_json("api", f"repos/{REPO}")
    listed = gh_json("pr", "list", "-R", REPO, "--state", "merged", "--limit", "200", "--json", "number,reviews,author")
    history = main_history()
    numbers = {int(subject.split("#")[1].split()[0]) for _, subject in history if "#" in subject}
    return {
        "checked": datetime.date.today().isoformat(),
        "roles": {user["login"]: user["role_name"] for user in gh_json("api", f"repos/{REPO}/collaborators")},
        "merge": {key: settings[f"allow_{key}"] for key in ("merge_commit", "squash_merge", "rebase_merge")},
        "history": history,
        "approved": {str(pr["number"]): sorted({r["author"]["login"] for r in pr["reviews"] if r["state"] == "APPROVED"} - {pr["author"]["login"]})
                     for pr in sorted(listed, key=lambda item: item["number"]) if pr["number"] in numbers},
    }


def main() -> int:
    TARGET.write_text(json.dumps(fetch(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(TARGET)
    return 0


if __name__ == "__main__":
    sys.exit(main())
