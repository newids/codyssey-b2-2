#!/usr/bin/env bash
# 팀장이 작업 T1에서 1회 실행: 문서의 <leader-id> <member1-id> <member2-id>를 실제 GitHub 아이디로 바꾼다.
# 사용: scripts/set_team_ids.sh <팀장-id> <팀원1-id> <팀원2-id>      (@ 없이 아이디만)
set -euo pipefail
[ $# -eq 3 ] || { echo "사용법: $0 <팀장-id> <팀원1-id> <팀원2-id>" >&2; exit 1; }
cd "$(git rev-parse --show-toplevel)"
python3 - "$@" <<'PY'
import pathlib, sys
ids = dict(zip(("<leader-id>", "<member1-id>", "<member2-id>"), (i.lstrip("@") for i in sys.argv[1:4])))
for name in ("README.md", "SUBMISSION.md", "team/README.md", ".github/CODEOWNERS"):
    path = pathlib.Path(name)
    text = path.read_text(encoding="utf-8")
    new = text
    for placeholder, github_id in ids.items():
        new = new.replace(placeholder, github_id)
    if new != text:
        path.write_text(new, encoding="utf-8")
        print(f"수정: {name}")
PY
git --no-pager diff --stat
