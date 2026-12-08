"""커밋 메시지 컨벤션 검사기 (docs/CONTRIBUTING.md 규칙을 코드로 옮긴 것).

사용:
  python3 -m tools.commit_lint "feat: add clamp function"   # 메시지 직접 검사
  python3 -m tools.commit_lint --file .git/COMMIT_EDITMSG    # commit-msg 훅
  python3 -m tools.commit_lint --range origin/main..HEAD     # 브랜치 커밋 일괄 검사
"""
import argparse
import re
import subprocess
import sys
from typing import List

ALLOWED_TYPES = ("feat", "fix", "docs", "refactor", "test", "chore", "style", "perf", "ci", "revert")
HEADER = re.compile(r"^(?P<type>[a-z]+)(\([\w-]+\))?!?: (?P<subject>.+)$")
GIT_GENERATED = re.compile(r"^(Merge |Revert \")")
MEANINGLESS = {"update", "fix", "temp", "wip", "final", "bug fix", "edit file", "change", "modify", "test"}
MIN_SUBJECT_WORDS = 2


def _first_line(message: str) -> str:
    lines = [line for line in message.splitlines() if line.strip() and not line.startswith("#")]
    return lines[0].strip() if lines else ""


def check_message(message: str) -> List[str]:
    """규칙 위반 사유 목록을 돌려준다. 빈 목록이면 통과."""
    header = _first_line(message)
    if not header:
        return ["커밋 메시지가 비어 있습니다"]
    if GIT_GENERATED.match(header):
        return []
    if header.lower() in MEANINGLESS:
        return [f"의미 없는 메시지입니다: {header!r}"]
    match = HEADER.match(header)
    if not match:
        return [f"'<type>: <subject>' 형식이 아닙니다: {header!r}"]
    errors = []
    if match["type"] not in ALLOWED_TYPES:
        errors.append(f"허용되지 않은 type: {match['type']!r} (허용: {', '.join(ALLOWED_TYPES)})")
    subject = match["subject"].strip()
    if subject.lower() in MEANINGLESS:
        errors.append(f"무엇을 바꿨는지 드러나지 않습니다: {subject!r}")
    elif len(subject.split()) < MIN_SUBJECT_WORDS:
        errors.append(f"subject는 '동사 + 대상' {MIN_SUBJECT_WORDS}단어 이상이어야 합니다: {subject!r}")
    return errors


def _messages_in_range(rev_range: str) -> List[str]:
    result = subprocess.run(
        ["git", "log", "--format=%H%x00%B%x1e", rev_range],
        capture_output=True, text=True, check=True,
    )
    return [entry.strip() for entry in result.stdout.split("\x1e") if entry.strip()]


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("message", nargs="?")
    group.add_argument("--file")
    group.add_argument("--range", dest="rev_range")
    args = parser.parse_args(argv)

    if args.rev_range:
        targets = [tuple(entry.split("\x00", 1)) for entry in _messages_in_range(args.rev_range)]
    elif args.file:
        with open(args.file, encoding="utf-8") as handle:
            targets = [("(commit-msg)", handle.read())]
    else:
        targets = [("(argument)", args.message)]

    failed = 0
    for sha, message in targets:
        errors = check_message(message)
        status = "FAIL" if errors else "OK  "
        label = sha[:7] if len(sha) == 40 else sha
        print(f"{status} {label} {_first_line(message)}")
        for error in errors:
            print(f"       - {error}")
        failed += bool(errors)
    if failed:
        print(f"\n{failed}개 커밋이 컨벤션을 어겼습니다. docs/CONTRIBUTING.md를 확인하세요.", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
