"""모션 그래픽 생성기.

    python3 -m demo.video.build_film      # demo/video/index.html을 다시 만든다

팀 계획(mission/guide/team-plan.md)의 작업 순서를 따라 미션 수행 과정과 결과를 보여 준다.
PR, 리뷰, 충돌 마커, 테스트 수는 GitHub 기록(demo/github.json)과 docs/의 문서, 실제 실행 결과에서 읽는다.
"""
import json
import pathlib
import re
import subprocess
import sys

from demo.player.build_player import count_tests, load_github, merged_order
from demo.player.script_text import ROLES
from tools.check_progress import summarize

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TARGET = HERE / "index.html"
SHOWCASE_PR = 19
FIRST_TEAM_MERGE = "0936886"  # 환경 준비 PR #1의 병합 커밋. 팀 작업은 이 다음부터다.
MARKERS = re.compile(r"<<<<<<< HEAD\n(.*?)\n=======\n(.*?)\n>>>>>>> origin/main", re.S)
TITLES = {10: "팀 설정", 15: "전략 규칙", 16: "브랜치 규칙", 17: "리뷰 규칙", 18: "충돌 #1 기록", 19: "math_utils", 20: "string_utils",
          21: "list_utils", 22: "snake_case", 23: "폴더 이름", 24: "date_utils", 25: "revert", 26: "제출 문서", 27: "아이디 정정"}


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def read_conflicts() -> list:
    """충돌 기록 두 건의 마커 안쪽 내용과, 지금 저장소에 남아 있는 해결 결과를 읽는다."""
    blocks = MARKERS.findall(read("docs/conflict-resolution.md"))
    if len(blocks) != 2:
        raise ValueError(f"충돌 기록의 마커가 2건이 아닙니다: {len(blocks)}건")
    rule = next(line for line in read("docs/CONTRIBUTING.md").splitlines() if line.startswith("- 형식: `feature/"))
    imports = next(line for line in read("tests/test_string_utils.py").splitlines() if line.startswith("from src."))
    return [{"ours": ours.split("\n"), "theirs": theirs.split("\n"), "result": result} for (ours, theirs), result in zip(blocks, (rule, imports))]


def direct_pushes(last_merge: str) -> int:
    """팀 작업 기간에 PR 병합이 아닌 방법으로 main에 들어간 커밋 수."""
    log = subprocess.run(["git", "log", "--first-parent", "--format=%s", f"{FIRST_TEAM_MERGE}..{last_merge}"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return sum(not line.startswith("Merge pull request #") for line in log.splitlines())


def build() -> dict:
    # 미션(T1~T12)의 PR만 다룬다. 이후에 병합한 PR이 github.json에 더해져도 영상은 그대로다.
    github = load_github()
    github = {**github, "prs": [item for item in github["prs"] if item["number"] in TITLES]}
    order = [{**item, "title": TITLES[item["n"]]} for item in merged_order(github)]
    if direct_pushes(order[-1]["commit"]):
        raise ValueError("PR을 거치지 않고 main에 들어간 커밋이 있습니다. 요약 장면의 문구를 확인하세요.")
    if not all(set(item["approved_by"]) - {item["author"]} for item in github["prs"]):
        raise ValueError("다른 팀원이 승인하지 않은 PR이 있습니다. 요약 장면의 문구를 확인하세요.")
    pr = next(item for item in github["prs"] if item["number"] == SHOWCASE_PR)
    members = summarize(github["prs"])
    return {
        "prs": order,
        "review": {"issue": pr["closes"][0], "pr": SHOWCASE_PR, "branch": pr["branch"], "merge": pr["merge_commit"],
                   "comment": re.sub(r"\s+", " ", pr["reviews"][0]["body"].split("\n\n")[-1]).split(". ")[0] + ".",
                   "reply": next(c["body"] for c in pr["comments"] if c["user"] == pr["author"]),
                   "approve": pr["reviews"][-1]["body"]},
        "members": [{"who": role, "merged": len(members[login]["merged"]), "reviewed": len(members[login]["reviewed"])} for login, role in ROLES.items()],
        "conflicts": read_conflicts(),
        "tests": count_tests(),
    }


def render(data: dict) -> str:
    html = (HERE / "film_template.html").read_text(encoding="utf-8")
    for mark, name in (("/*ENGINE*/", "film_engine.js"), ("/*SHOTS*/", "film_shots.js"), ("/*CUES*/", "film_cues.js")):
        html = html.replace(mark, (HERE / name).read_text(encoding="utf-8"))
    return html.replace("/*DATA*/{}", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))


def main() -> int:
    TARGET.write_text(render(build()), encoding="utf-8")
    print(f"{TARGET}: {TARGET.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
