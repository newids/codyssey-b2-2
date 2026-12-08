"""팀원별·PR별 최소 기준(미션 4.3, 4.5, 4.6)을 GitHub 기록으로 점검한다.

사용:
  python3 -m tools.check_progress                    # origin 저장소를 점검
  python3 -m tools.check_progress --repo owner/name  # 저장소 지정
  python3 -m tools.check_progress --skip 1           # 점검에서 뺄 PR 번호(환경 준비 PR 등)

GitHub CLI(gh)로 로그인되어 있어야 한다. 읽기만 하고 아무것도 바꾸지 않는다.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
from typing import Dict, Iterable, List

MIN_MERGED_PRS = 2
MIN_REVIEWS = 2
MIN_REVIEW_REFLECTIONS = 1
MIN_COMMENT_LENGTH = 15
CLOSES = re.compile(r"\b(close[sd]?|fix(e[sd])?|resolve[sd]?)\s+#\d+", re.IGNORECASE)
TRIVIAL = re.compile(r"^(lgtm|looks good( to me)?|good|ok|okay|nice|좋아요|좋습니다|확인(했습니다)?|굿)[\s.!~👍]*$", re.IGNORECASE)
BODY_PARTS = ("what", "why", "how")


def is_substantive(text: str) -> bool:
    """'LGTM' 수준이 아닌, 내용이 있는 코멘트인지."""
    stripped = (text or "").strip()
    return len(stripped) >= MIN_COMMENT_LENGTH and not TRIVIAL.match(stripped)


def check_pr(pr: dict) -> Dict[str, bool]:
    """PR 1개의 기준 충족 여부. pr은 author/body/reviews/review_comments/comments를 가진 dict."""
    author = pr["author"]
    body = pr.get("body") or ""
    from_others = [c for c in pr["review_comments"] if c["user"] != author]
    review_bodies = [r for r in pr["reviews"] if r["user"] != author and is_substantive(r.get("body", ""))]
    author_replies = [c for c in pr["review_comments"] + pr["comments"] if c["user"] == author]
    return {
        "이슈 연동": bool(CLOSES.search(body)),
        "What/Why/How": all(part in body.lower() for part in BODY_PARTS),
        "실질 코멘트": any(is_substantive(c.get("body", "")) for c in from_others) or bool(review_bodies),
        "작성자 답글": bool(author_replies),
    }


def summarize(prs: Iterable[dict]) -> Dict[str, dict]:
    """팀원별 집계: 병합 PR 번호, 리뷰한 남의 PR 번호, 리뷰를 받고 답한 본인 PR 번호."""
    members: Dict[str, dict] = {}

    def entry(login: str) -> dict:
        return members.setdefault(login, {"merged": [], "reviewed": [], "reflected": []})

    for pr in prs:
        author = pr["author"]
        entry(author)["merged"].append(pr["number"])
        reviewers = {r["user"] for r in pr["reviews"]} | {c["user"] for c in pr["review_comments"]}
        for login in sorted(reviewers - {author}):
            entry(login)["reviewed"].append(pr["number"])
        checks = check_pr(pr)
        if checks["실질 코멘트"] and checks["작성자 답글"]:
            entry(author)["reflected"].append(pr["number"])
    return members


def member_passes(stats: dict) -> bool:
    return (len(stats["merged"]) >= MIN_MERGED_PRS and len(stats["reviewed"]) >= MIN_REVIEWS
            and len(stats["reflected"]) >= MIN_REVIEW_REFLECTIONS)


def _gh(path: str) -> list:
    items, page = [], 1
    while True:
        separator = "&" if "?" in path else "?"
        result = subprocess.run(["gh", "api", f"{path}{separator}per_page=100&page={page}"],
                                capture_output=True, text=True, check=True)
        batch = json.loads(result.stdout)
        if not isinstance(batch, list):
            return batch
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def _is_person(user: dict) -> bool:
    return bool(user) and user.get("type") == "User"


def _people(items: list) -> List[dict]:
    return [{"user": i["user"]["login"], "body": i.get("body") or ""} for i in items if _is_person(i.get("user"))]


def load_merged_prs(repo: str, skip: Iterable[int]) -> List[dict]:
    prs = []
    for raw in _gh(f"repos/{repo}/pulls?state=closed&base=main"):
        if not raw.get("merged_at") or raw["number"] in skip or not _is_person(raw.get("user")):
            continue
        number = raw["number"]
        prs.append({
            "number": number, "title": raw["title"], "author": raw["user"]["login"], "body": raw.get("body") or "",
            "reviews": _people(_gh(f"repos/{repo}/pulls/{number}/reviews")),
            "review_comments": _people(_gh(f"repos/{repo}/pulls/{number}/comments")),
            "comments": _people(_gh(f"repos/{repo}/issues/{number}/comments")),
        })
    return sorted(prs, key=lambda pr: pr["number"])


def _origin_repo() -> str:
    url = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True, check=True).stdout.strip()
    match = re.search(r"[:/]([^/:]+/[^/]+?)(\.git)?$", url)
    if not match:
        raise SystemExit(f"origin 주소에서 저장소 이름을 찾지 못했습니다: {url} (--repo owner/name 으로 지정)")
    return match.group(1)


def _mark(ok: bool) -> str:
    return "OK  " if ok else "부족"


def _count_in_files(pattern: str, paths: Iterable[str]) -> int:
    total = 0
    for name in paths:
        path = pathlib.Path(name)
        files = [path] if path.is_file() else sorted(path.glob("*.md")) if path.is_dir() else []
        total += sum(file.read_text(encoding="utf-8").count(pattern) for file in files)
    return total


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo")
    parser.add_argument("--skip", type=int, nargs="*", default=[])
    args = parser.parse_args(argv)
    repo = args.repo or _origin_repo()
    prs = load_merged_prs(repo, set(args.skip))
    members = summarize(prs)
    all_ok = True

    print(f"저장소: {repo} / 병합된 PR {len(prs)}개\n")
    print(f"== 팀원별 기준 (병합 PR {MIN_MERGED_PRS}+, 남의 PR 리뷰 {MIN_REVIEWS}+, 리뷰 반영 {MIN_REVIEW_REFLECTIONS}+) ==")
    for login, stats in sorted(members.items()):
        ok = member_passes(stats)
        all_ok &= ok
        numbers = {key: ", ".join(f"#{n}" for n in value) or "-" for key, value in stats.items()}
        print(f"{_mark(ok)} {login}: 병합 PR {numbers['merged']} / 리뷰한 PR {numbers['reviewed']} / 리뷰 받고 답한 PR {numbers['reflected']}")
    if len(members) < 3:
        all_ok = False
        print(f"부족 기록이 있는 팀원이 {len(members)}명입니다(3명 필요).")

    print("\n== PR별 기준 (이슈 연동, What/Why/How, 실질 코멘트, 작성자 답글) ==")
    for pr in prs:
        checks = check_pr(pr)
        missing = [name for name, ok in checks.items() if not ok]
        all_ok &= not missing
        print(f"{_mark(not missing)} #{pr['number']} {pr['title']} ({pr['author']})" + (f" → 없음: {', '.join(missing)}" if missing else ""))
    print("     (리뷰를 답글 없이 수정 커밋으로만 반영했다면 '작성자 답글'이 없다고 나온다. 답글에 반영 커밋을 적어 둔다.)")

    print("\n== main 보호 규칙 ==")
    try:
        protection = _gh(f"repos/{repo}/branches/main/protection")
        reviews = protection.get("required_pull_request_reviews") or {}
        approvals = reviews.get("required_approving_review_count", 0)
        admins = (protection.get("enforce_admins") or {}).get("enabled", False)
        all_ok &= approvals >= 1
        print(f"{_mark(approvals >= 1)} 필요한 승인 수: {approvals} / 관리자에게도 적용: {'예' if admins else '아니오'}")
    except subprocess.CalledProcessError:
        print("확인 불가: 보호 규칙이 없거나 조회 권한(관리자)이 없습니다. Settings → Branches 화면으로 확인하세요.")

    print("\n== 문서에 남은 빈칸 ==")
    todo = _count_in_files("TODO", ["SUBMISSION.md", "docs"])
    pending = _count_in_files("작성 예정", ["docs"])
    all_ok &= todo == 0 and pending == 0
    print(f"{_mark(todo == 0)} TODO {todo}개 (SUBMISSION.md, docs/)")
    print(f"{_mark(pending == 0)} '작성 예정' {pending}개 (docs/)")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
