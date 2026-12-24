"""GitHub 기록을 demo/github.json에 저장한다. 재생기와 영상은 이 파일만 읽으므로 인터넷 없이 다시 만들 수 있다.

    python3 -m demo.fetch_github      # gh 로그인 필요. 읽기만 하고 GitHub은 바꾸지 않는다

환경 준비 PR(#1)은 팀 작업이 아니므로 뺀다. 기준 판정은 tools/check_progress.py를 그대로 쓴다.
"""
import json
import pathlib
import subprocess
import sys

from tools.check_progress import load_merged_prs

REPO = "newids/codyssey-b2-2"
SETUP_PR = 1
TARGET = pathlib.Path(__file__).with_name("github.json")
FIELDS = "number,mergedAt,mergeCommit,headRefName,closingIssuesReferences,reviews"


def _gh_json(*args: str):
    result = subprocess.run(["gh", *args], capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


def _extra(pr: dict) -> dict:
    return {
        "merged_at": pr["mergedAt"],
        "merge_commit": pr["mergeCommit"]["oid"][:7],
        "branch": pr["headRefName"],
        "approved_by": sorted({r["author"]["login"] for r in pr["reviews"] if r["state"] == "APPROVED"}),
        "closes": [issue["number"] for issue in pr["closingIssuesReferences"]],
    }


def _protection() -> dict:
    raw = _gh_json("api", f"repos/{REPO}/branches/main/protection")
    return {
        "approvals": raw["required_pull_request_reviews"]["required_approving_review_count"],
        "admins": raw["enforce_admins"]["enabled"],
        "force_push": raw["allow_force_pushes"]["enabled"],
        "resolve": raw["required_conversation_resolution"]["enabled"],
    }


def fetch() -> dict:
    listed = _gh_json("pr", "list", "-R", REPO, "--state", "merged", "--limit", "200", "--json", FIELDS)
    extras = {pr["number"]: _extra(pr) for pr in listed}
    prs = [{**pr, **extras[pr["number"]]} for pr in load_merged_prs(REPO, {SETUP_PR})]
    issues = _gh_json("issue", "list", "-R", REPO, "--state", "all", "--limit", "200", "--json", "number,title")
    return {"repo": REPO, "protection": _protection(), "issues": {str(i["number"]): i["title"] for i in issues}, "prs": prs}


def main() -> int:
    data = fetch()
    TARGET.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{TARGET}: 병합된 PR {len(data['prs'])}개")
    return 0


if __name__ == "__main__":
    sys.exit(main())
