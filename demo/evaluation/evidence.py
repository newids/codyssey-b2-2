"""평가 답변 영상에 나오는 값을 저장소의 기록과 문서에서 읽는다. 기록과 답변이 어긋나면 오류를 낸다."""
import json
import pathlib
import re
import subprocess

from demo.player.build_player import count_tests, load_github
from demo.player.script_text import ROLES
from tools.check_progress import check_pr, summarize
from tools.commit_lint import check_message

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RECORDED_AT = "42341fe"  # PR #29를 병합한 시점. 문서는 이때의 내용을 읽는다. 나중에 문서를 고쳐도 영상과 어긋나지 않는다
LAST_TEAM_PR = 27  # 팀 작업의 마지막 PR. 이후의 PR은 facts.json의 승인 기록으로만 다룬다
FIXES = {19: ("5be9e95", "average([])", "ZeroDivisionError"), 20: ("63f70bf", 'truncate("hello", 2)', "'hell...'"), 21: ("efb20b2", "chunk([1, 2], -1)", "[]")}
MESSAGES = ("update", "fix: bug fix", "feat: update", "fix: reject non positive size in chunk")
REBASE = {"before": ("9d82444", "f5f43e7", "42a821c"), "after": ("127a245", "01aa397")}


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def read_recorded(path: str) -> str:
    return git("show", f"{RECORDED_AT}:{path}")


def team_prs() -> list:
    return [pr for pr in load_github()["prs"] if pr["number"] <= LAST_TEAM_PR]


def members(prs: list) -> list:
    totals = summarize(prs)
    listed = {int(n) for n in re.findall(r"\(\.\./\.\./pull/(\d+)\)", read_recorded("SUBMISSION.md"))}
    return [{"who": role, "login": login, "merged": totals[login]["merged"], "reviewed": totals[login]["reviewed"],
             "unlisted": [n for n in totals[login]["merged"] if n not in listed]} for login, role in ROLES.items()]


def documents() -> dict:
    guide, conflicts, log = (read_recorded(f"docs/{name}.md") for name in ("CONTRIBUTING", "conflict-resolution", "troubleshooting-log"))
    parts = [re.findall(r"^### ([^\n(]+)", part, re.M) for part in conflicts.split("## 충돌 기록 #")[1:]]
    scenarios = [re.findall(r"^### ([^\n(]+)", part, re.M) for part in log.split("## 시나리오 ")[1:]]
    if len(parts) != 2 or parts[0] != parts[1]:
        raise ValueError("충돌 기록 두 건의 제목이 다릅니다. 1-8의 답변을 확인하세요.")
    if [bool(part) for part in scenarios] != [False, True, True, True] or "작성 예정" not in log:
        raise ValueError("트러블슈팅 로그의 구조가 바뀌었습니다. 1-7과 1-8의 답변을 확인하세요.")
    return {"guide": re.findall(r"^## \d\. (.+)$", guide, re.M), "conflict": parts[0],
            "log": [title for title in scenarios[2] if all(title in part for part in scenarios[1:])],
            "scenarios": [[cell.strip() for cell in row.split("|")[1:4]] for row in log.splitlines() if re.match(r"\| (amend|reset|revert|stash)", row)]}


def second_conflict() -> dict:
    ours, theirs = re.findall(r"<<<<<<< HEAD\n(.*?)\n=======\n(.*?)\n>>>>>>> origin/main", read_recorded("docs/conflict-resolution.md"), re.S)[1]
    result = next(line for line in read("tests/test_string_utils.py").splitlines() if line.startswith("from src."))
    return {"ours": ours, "theirs": theirs, "result": result}


def fixes(prs: list) -> list:
    """리뷰에서 지적된 입력과 지금 코드의 결과. 지금은 모두 ValueError가 나야 한다."""
    from src.toolkit import list_utils, math_utils, string_utils
    calls = {**vars(list_utils), **vars(math_utils), **vars(string_utils)}
    rows = []
    for number, (sha, call, before) in FIXES.items():
        name, _, rest = call.partition("(")
        try:
            calls[name](*json.loads(f"[{rest[:-1]}]"))
        except ValueError:
            author = next(pr["author"] for pr in prs if pr["number"] == number)
            rows.append({"pr": number, "sha": git("rev-parse", "--short=7", sha), "call": call, "before": before, "who": ROLES[author]})
        else:
            raise ValueError(f"{call}이 ValueError를 내지 않습니다. 1-5의 답변을 확인하세요.")
    return rows


def collect() -> dict:
    prs, facts = team_prs(), json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
    checks = {pr["number"]: check_pr(pr) for pr in prs}
    unapproved = [int(n) for n, names in facts["approved"].items() if not names]
    if any(not subject.startswith("Merge pull request #") for _, subject in facts["history"][1:]) or unapproved != [1, 29]:
        raise ValueError("main의 병합 기록이 답변과 다릅니다. 1-2의 답변을 확인하세요.")
    return {
        "history": [{"sha": sha, "n": int(re.search(r"#(\d+)", subject).group(1)) if "#" in subject else 0} for sha, subject in facts["history"]],
        "unapproved": unapproved,
        "roles": [{"who": who, "login": login, "role": facts["roles"][login].capitalize()} for login, who in ROLES.items()],
        "prs": [{"n": pr["number"], "who": ROLES[pr["author"]], "by": [ROLES[login] for login in pr["approved_by"]], "issue": (pr["closes"] or [0])[0],
                 "sha": pr["merge_commit"]} for pr in prs],
        "members": members(prs),
        "missing": {name: [n for n, check in checks.items() if not check[name]] for name in ("이슈 연동", "What/Why/How", "실질 코멘트")},
        "docs": documents(),
        "fixes": fixes(prs),
        "conflict": second_conflict(),
        "lint": [{"message": message, "error": (check_message(message) or [""])[0].split(":")[0]} for message in MESSAGES],
        "rebase": REBASE,
        "tests": sum(count for _, count in count_tests()),
    }


def numbers(data: dict, questions: int) -> dict:
    """자막의 {이름}에 채울 값"""
    people = {person["who"]: person for person in data["members"]}
    team = len(data["prs"])
    return {"questions": questions, "team": team, "merges": len(data["history"]) - 1, "linked": team - len(data["missing"]["이슈 연동"]),
            "solid": team - len(data["missing"]["실질 코멘트"]), "sections": len(data["docs"]["guide"]), "tests": data["tests"],
            **{who: len(person["merged"]) for who, person in people.items()}, **{f"r_{who}": len(person["reviewed"]) for who, person in people.items()}}
