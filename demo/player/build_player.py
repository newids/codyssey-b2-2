"""시연 재생기 생성기.

    python3 -m demo.player.build_player      # demo/player/index.html을 다시 만든다

시연 대본(mission/prep/demo-script.md)의 6단계를 한 화면에서 재생한다.
- 3~5단계: scripts/demo_*.sh를 실제로 실행해 명령마다 기록한 출력과 Git 상태(demo/trace.py)
- 1, 2단계: GitHub에서 받아 둔 기록(demo/github.json)
- 6단계: 이 저장소에서 실제로 실행한 테스트와 커밋 메시지 검사 결과
"""
import json
import pathlib
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, List, Tuple

from demo.player.script_text import ANSWERS, CUES, ROLE_NAMES, ROLES
from demo.trace import trace_all
from tools.check_progress import check_pr, summarize

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TARGET = HERE / "index.html"
QUESTIONS = ROOT / "mission" / "spec" / "B2-2-evaluation.md"
SHOWCASE_PR = 19  # 리뷰 반영을 보여 줄 PR (T5)
FEATURE = "feature/"
MISSION_TESTS = ("math_utils", "string_utils", "list_utils", "date_utils", "commit_lint", "check_progress")


def load_github() -> dict:
    return json.loads((HERE.parent / "github.json").read_text(encoding="utf-8"))


def short(ref: str) -> str:
    return ref.replace("refs/heads/", "").replace("refs/remotes/", "").replace(FEATURE, "")


# ---------------------------------------------------------------------------
# Git 상태 → 그래프
# ---------------------------------------------------------------------------
def lanes_of(events: List[dict]) -> Dict[str, str]:
    """커밋마다 처음 나타났을 때 서 있던 브랜치를 그 커밋의 줄로 삼는다."""
    lanes: Dict[str, str] = {}
    for event in events:
        state = event["state"]
        lanes = {**{c["id"]: short(state["head"]) for c in state["commits"]}, **lanes}
    return lanes


def graph(state: dict, lanes: Dict[str, str], before: dict) -> dict:
    """화면에 그릴 커밋과 이름표. before는 이 장면이 시작되기 전의 상태로, 지난 장면의 브랜치는 감춘다."""
    head = short(state["head"])
    old_refs, old_ids = set(before["refs"]), {c["id"] for c in before["commits"]}
    refs = {name: tip for name, tip in state["refs"].items() if name not in old_refs or short(name) in ("main", "origin/main", head)}
    tips = set(refs.values())
    commits = [c for c in state["commits"] if c["id"] not in old_ids or c["id"] in tips or c["id"] == before["refs"].get("refs/heads/main")]
    shown = {c["id"] for c in commits}
    return {
        "commits": [{"id": c["id"][:7], "lane": lanes[c["id"]], "who": c["who"], "subject": c["subject"],
                     "parents": [p[:7] for p in c["parents"] if p in shown], "cut": any(p not in shown for p in c["parents"])}
                    for c in commits],
        "refs": [{"name": short(name), "at": tip[:7]} for name, tip in refs.items()],
        "head": head,
        "merging": state["merging"],
    }


def trays(state: dict) -> dict:
    """git status --porcelain의 두 글자를 작업 폴더, 스테이지, 충돌로 나눈다."""
    work, stage, clash = [], [], []
    for line in state["status"]:
        index, tree, name = line[0], line[1], line[3:]
        if "U" in (index, tree):
            clash.append(name)
            continue
        if index not in " ?":
            stage.append(f"{index} {name}")
        if tree != " ":
            work.append(f"{tree} {name}")
    return {"work": work, "stage": stage, "clash": clash, "stash": [entry.split(": ", 2)[-1] for entry in state["stash"]]}


def pointers(state: dict) -> List[Tuple[str, str]]:
    heads = [(name, tip) for name, tip in state["refs"].items() if name.startswith("refs/heads/")]
    return [("HEAD", f"ref: refs/heads/{state['head']}")] + [(name, tip) for name, tip in sorted(heads, key=lambda r: r[0] != "refs/heads/main")]


SECTION_SPEAKERS = (("충돌 #1", "member2"), ("충돌 #2", "member1"), ("1. git commit --amend", "leader"), ("2. git reset", "member1"),
                    ("3. git revert", "member2"), ("4. git stash", "member2"))
EMPTY = {"commits": [], "refs": {}}


def script_frames(name: str, events: List[dict], panel: str) -> List[dict]:
    """명령 기록과 설명을 짝지어 화면 목록을 만든다. 스크립트가 바뀌어 짝이 어긋나면 오류를 낸다."""
    runs = [event for event in events if event["kind"] == "run"]
    cues = CUES[name]
    if len(runs) != len(cues):
        raise ValueError(f"{name}: 명령 {len(runs)}개, 설명 {len(cues)}개입니다. script_text.py를 맞춰 주세요.")
    lanes, frames, before, last, section = lanes_of(runs), [], EMPTY, EMPTY, ""
    pairs = iter(cues)
    for event in events:
        if event["kind"] == "step":
            section, before = event["text"], last
        if event["kind"] != "run":
            continue
        needle, cap, say, at, key = next(pairs)
        if needle not in event["text"]:
            raise ValueError(f"{name}: 설명 {needle!r}과 명령이 다릅니다: {event['text']}")
        last = event["state"]
        file = "tests/test_string_utils.py" if "#2" in section else "docs/CONTRIBUTING.md"
        frames.append({
            "scene": "git", "panel": panel, "section": section, "cmd": event["text"], "out": event["out"],
            "who": event["who"] if event["who"] in ROLE_NAMES else "", "cap": cap, "say": say, "at": at, "key": key,
            "graph": graph(last, lanes, before), "tree": trays(last),
            "file": {"name": file, "text": last["files"].get(file, "")}, "ptr": pointers(last),
        })
    return frames


# ---------------------------------------------------------------------------
# 1, 2단계: GitHub 기록
# ---------------------------------------------------------------------------
def page(scene: str, key: str, screen: str, url: str, cap: str, say: str, **data) -> dict:
    return {"scene": scene, "key": key, "screen": screen, "url": url, "cap": cap, "say": say, "who": "", "at": "", **data}


def merged_order(github: dict) -> List[dict]:
    prs = sorted(github["prs"], key=lambda pr: pr["merged_at"])
    return [{"n": pr["number"], "who": ROLES[pr["author"]], "branch": pr["branch"].replace(FEATURE, ""), "commit": pr["merge_commit"]} for pr in prs]


def rule_frames(github: dict) -> List[dict]:
    base, rules = f"https://github.com/{github['repo']}", github["protection"]
    team = [
        {"who": "leader", "id": "newids", "made": "math_utils", "did": "저장소 설정, 폴더 이름 변경"},
        {"who": "member1", "id": "hyun02063185-AX-beginner", "made": "string_utils", "did": "제출 문서 정리"},
        {"who": "member2", "id": "ellysuh22", "made": "list_utils, date_utils", "did": "PR과 리뷰 규칙"},
    ]
    checks = [["PR 없이 main에 push", "막음"], ["병합에 필요한 승인", f"{rules['approvals']}명"],
              ["관리자에게도 적용", "예" if rules["admins"] else "아니오"],
              ["강제 푸시", "허용" if rules["force_push"] else "막음"], ["대화를 모두 해결해야 병합", "예" if rules["resolve"] else "아니오"]]
    sections = [["1. 브랜치 전략", "leader"], ["2. 브랜치 이름", "member1"], ["3. 커밋 메시지", "member1"], ["4. PR 규칙", "member2"],
                ["5. 코드 리뷰", "member2"], ["6. 충돌 해결 흐름", "leader"], ["7. 핫픽스", "leader"]]
    order = merged_order(github)
    return [
        page("team", "team", "저장소 첫 화면", base, "세 사람이 저장소 하나에서 함께 작업했습니다.",
             "3명이 GitHub Flow로 작업했고, 결과물은 팀원별 유틸 함수 모음입니다.", team=team),
        page("rules", "rules", "Settings → Branches", f"{base}/settings/branches", "main은 보호되어 있어 PR로만 바꿀 수 있습니다.",
             "main은 직접 push가 막혀 있고, PR과 승인 1명이 필요합니다. 관리자인 저도 예외가 아닙니다.", rules=checks),
        page("sections", "sections", "docs/CONTRIBUTING.md", f"{base}/blob/main/docs/CONTRIBUTING.md", "협업 규칙도 세 사람이 절을 나눠 썼습니다.",
             "1·6·7절은 제가, 2·3절은 팀원1이, 4·5절은 팀원2가 각자 PR로 썼습니다.", sections=sections),
        page("merges", "merges", "Insights → Network", f"{base}/network", f"main에는 PR {len(order)}개가 차례로 병합됐습니다.",
             "작업마다 이슈와 브랜치를 만드는 것이 기준이었습니다. 브랜치 이름만 봐도 누가 무엇을 했는지 보입니다.", merges=order),
    ]


def review_frames(github: dict) -> List[dict]:
    base = f"https://github.com/{github['repo']}"
    pr = next(item for item in github["prs"] if item["number"] == SHOWCASE_PR)
    issue, link = pr["closes"][0], f"{base}/pull/{SHOWCASE_PR}"
    comment, approval = pr["reviews"][0]["body"], pr["reviews"][-1]["body"]
    reply = next(c["body"] for c in pr["comments"] if c["user"] == pr["author"])
    fix = re.match(r"[0-9a-f]{7}", reply).group(0)
    steps = [
        {"label": f"Issue #{issue}", "who": "leader", "text": github["issues"][str(issue)]},
        {"label": f"PR #{SHOWCASE_PR}", "who": "leader", "text": f"Closes #{issue}\nWhat · Why · How"},
        {"label": "리뷰", "who": "member1", "text": re.sub(r"\s+", " ", comment.split("\n\n")[-1])},
        {"label": f"수정 {fix}", "who": "leader", "text": reply},
        {"label": "승인", "who": "member1", "text": approval},
        {"label": f"병합 {pr['merge_commit']}", "who": "leader", "text": f"Issue #{issue}도 함께 닫혔습니다."},
    ]
    talk = [
        ("issue", "할 일을 이슈로 먼저 적었습니다.", "작업 하나가 이슈 하나입니다. 최신 main에서 브랜치를 만들어 시작했습니다."),
        ("body", "PR 본문에 이슈 번호와 변경 이유를 적었습니다.", "PR 템플릿에 Closes, What, Why, How 칸이 미리 들어 있습니다."),
        ("comment", "팀원1이 빈 목록에서 나는 오류를 찾았습니다.", "코멘트는 파일과 동작을 근거로 남깁니다. LGTM만 쓰고 승인하지 않습니다."),
        ("fix", "지적받은 부분을 새 커밋으로 고쳤습니다.", "반영한 커밋 해시를 답글에 적어 리뷰와 수정을 잇습니다."),
        ("approve", "팀원1이 고친 내용을 확인하고 승인했습니다.", "승인을 받아야 병합할 수 있어 혼자 결정하지 않습니다."),
        ("closed", "병합하자 이슈가 자동으로 닫혔습니다.", "이슈, PR, 커밋이 이어져 이 코드가 왜 있는지 거슬러 찾을 수 있습니다."),
    ]
    frames = [page("pr", key, f"PR #{SHOWCASE_PR}" if i else f"Issue #{issue}", link if i else f"{base}/issues/{issue}", cap, say, steps=steps, now=i)
              for i, (key, cap, say) in enumerate(talk)]
    members = summarize(github["prs"])
    rows = [{"who": role, **{k: [n for n in members[login][k]] for k in ("merged", "reviewed", "reflected")}} for login, role in ROLES.items()]
    if not all(check_pr(pr)["이슈 연동"] for pr in github["prs"] if pr["number"] <= 26):
        raise ValueError("이슈와 이어지지 않은 PR이 있습니다.")
    return frames + [page("members", "members", "SUBMISSION.md", f"{base}/blob/main/SUBMISSION.md", "세 사람 모두 PR과 리뷰 기준을 채웠습니다.",
                          "팀원별 PR과 리뷰는 SUBMISSION.md에서 바로 찾을 수 있습니다.", rows=rows)]


# ---------------------------------------------------------------------------
# 6단계: 이 저장소에서 실행한 결과
# ---------------------------------------------------------------------------
def execute(*args: str) -> str:
    result = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
    return (result.stdout + result.stderr).strip()


def count_tests() -> List[Tuple[str, int]]:
    """미션 결과물의 테스트를 실제로 실행하고 파일별 개수를 돌려준다. 하나라도 실패하면 오류를 낸다."""
    counts = []
    with ThreadPoolExecutor(max_workers=len(MISSION_TESTS)) as pool:
        outputs = list(pool.map(lambda name: execute("-m", "unittest", f"tests.test_{name}"), MISSION_TESTS))
    for name, out in zip(MISSION_TESTS, outputs):
        if not out.endswith("OK"):
            raise RuntimeError(f"tests/test_{name}.py가 실패했습니다.\n{out}")
        counts.append((name, int(re.search(r"Ran (\d+) test", out).group(1))))
    return counts


def result_frames() -> List[dict]:
    tests = count_tests()
    total = sum(n for _, n in tests)
    bad, good = "fix: bug fix", "feat: add clamp function to math utils"
    tree = (ROOT / "docs" / "git-log-graph.txt").read_text(encoding="utf-8")
    names = " ".join(f"tests.test_{name}" for name, _ in tests)

    def frame(scene, key, cmd, out, cap, say, **data):
        return {"scene": scene, "key": key, "cmd": cmd, "out": out, "cap": cap, "say": say, "who": "", "at": "", "section": "", **data}

    return [
        frame("tests", "tests", f"python3 -m unittest {names}", f"Ran {total} tests\n\nOK", f"미션 결과물의 테스트 {total}개가 모두 통과합니다.",
              "main은 항상 테스트가 통과하는 상태로 둡니다. 우리 팀이 정한 '배포 가능'의 기준입니다.", tests=tests),
        frame("lint", "lintfail", f'python3 -m tools.commit_lint "{bad}"', execute("-m", "tools.commit_lint", bad), "무엇을 고쳤는지 알 수 없는 메시지는 거부합니다.",
              "커밋 규칙을 문서에만 두지 않고 commit-msg 훅으로 검사했습니다.", lint=[[bad, False]]),
        frame("lint", "lintok", f'python3 -m tools.commit_lint "{good}"', execute("-m", "tools.commit_lint", good), "종류와 대상을 적은 메시지는 통과합니다.",
              "로그만 읽어도 무엇을 바꿨는지 알 수 있습니다.", lint=[[bad, False], [good, True]]),
        frame("merges", "history", "head -30 docs/git-log-graph.txt", "\n".join(tree.splitlines()[:30]), "모든 변경이 PR을 거쳐 main에 모였습니다.",
              "세 사람의 브랜치가 갈라졌다가 main에서 다시 만난 기록입니다.", merges=merged_order(load_github())),
    ]


# ---------------------------------------------------------------------------
def read_questions(frames: List[dict]) -> List[dict]:
    """평가 문서의 질문에 답변자와 이동할 단계를 붙인다."""
    texts, group, number = {}, 0, 0
    for line in QUESTIONS.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"\*\*항목 (\d)\*\*", line.strip())
        if heading:
            group, number = int(heading.group(1)), 0
        elif line.startswith("- "):
            number += 1
            clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line[2:].strip()).replace("&lt;", "<").replace("&gt;", ">")
            texts[f"{group}-{number}"] = clean
    if list(texts) != [answer[0] for answer in ANSWERS]:
        raise ValueError("평가 문서의 질문과 script_text.py의 ANSWERS가 다릅니다.")
    where = {frame["key"]: i for i, frame in enumerate(frames) if frame["key"]}
    return [{"id": qid, "q": texts[qid], "who": who, "a": gist, "to": where[key]} for qid, who, gist, key in ANSWERS]


def speaker_of(frame: dict, chapter_speaker: str) -> str:
    """시연 대본에서 그 부분을 맡은 사람. 충돌과 트러블슈팅은 절마다 다르다."""
    section = frame.get("section", "")
    return next((who for mark, who in SECTION_SPEAKERS if section.startswith(mark)), chapter_speaker)


def build() -> dict:
    github = load_github()
    traces = trace_all(CUES)
    parts = [
        ("저장소와 규칙", "leader", rule_frames(github)),
        ("Issue → PR → 리뷰", "leader", review_frames(github)),
        ("브랜치 포인터", "member1", script_frames("demo_branch_pointer", traces["demo_branch_pointer"], "ptr")),
        ("충돌 2종", "member2", script_frames("demo_conflict", traces["demo_conflict"], "file")),
        ("트러블슈팅", "leader", script_frames("demo_troubleshooting", traces["demo_troubleshooting"], "tree")),
        ("결과물과 커밋 규칙", "member1", result_frames()),
    ]
    chapters, frames = [], []
    for number, (title, speaker, items) in enumerate(parts, 1):
        chapters.append({"n": number, "title": title, "at": len(frames), "count": len(items)})
        frames.extend({**item, "ch": number - 1, "speaker": speaker_of(item, speaker)} for item in items)
    return {"chapters": chapters, "frames": frames, "questions": read_questions(frames), "roles": ROLE_NAMES}


def render(data: dict) -> str:
    template = (HERE / "template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return template.replace("/*DATA*/{}", payload)


def main() -> int:
    data = build()
    TARGET.write_text(render(data), encoding="utf-8")
    print(f"{TARGET}: {len(data['chapters'])}단계, 화면 {len(data['frames'])}개, 평가 질문 {len(data['questions'])}개")
    return 0


if __name__ == "__main__":
    sys.exit(main())
