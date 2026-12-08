#!/usr/bin/env bash
# 과제 목표 4 / 요구사항 4.7 시연: 충돌 2종 (같은 hunk, 이름 변경 vs 내용 수정)
source "$(dirname "$0")/_demo_lib.sh"
new_sandbox
run "git init -q -b main repo && cd repo"
mkdir -p docs src/utils tests
cat > docs/CONTRIBUTING.md <<'MD'
# Contributing Guide

## 브랜치 네이밍 규칙
- 형식: feature/<topic>
MD
cat > src/utils/string_utils.py <<'PY'
def slugify(text):
    return "-".join(text.lower().split())
PY
cat > tests/test_string_utils.py <<'PY'
from src.utils.string_utils import slugify
PY
as leader "git add . && git commit -qm 'chore: add project skeleton for demo'"

replace() { # replace <파일> <찾을문자열> <바꿀문자열>  (macOS/Linux 공통)
  python3 - "$@" <<'PY'
import sys, pathlib
path, old, new = sys.argv[1:4]
p = pathlib.Path(path)
p.write_text(p.read_text().replace(old, new))
PY
}

step "충돌 #1: 같은 파일 같은 줄(hunk)을 서로 다르게 수정"
as member1 "git switch -qc feature/member1-branch-rule"
replace docs/CONTRIBUTING.md "feature/<topic>" "feature/<name>-<topic> (소문자, 하이픈)"
as member1 "git commit -qam 'docs: require member name in branch rule'"
as member2 "git switch -q main && git switch -qc feature/member2-branch-rule"
replace docs/CONTRIBUTING.md "feature/<topic>" "feature/<topic>-<issue번호>"
as member2 "git commit -qam 'docs: require issue number in branch rule'"
note "팀원1의 PR이 먼저 main에 병합됨"
as member1 "git switch -q main && git merge -q --no-ff feature/member1-branch-rule -m 'Merge pull request #3 from feature/member1-branch-rule'"
note "팀원2가 자기 브랜치에 최신 main을 merge → 충돌 (강제 푸시가 필요 없도록 rebase 대신 merge)"
pause
run "git switch -q feature/member2-branch-rule"
run "git merge main || true"
run "cat docs/CONTRIBUTING.md"
note "<<<<<<< HEAD ~ ======= : 내 브랜치(팀원2) / ======= ~ >>>>>>> main : 들어오는 쪽(팀원1)"
pause
note "해결 전략: keep both (이름 + 주제 + 이슈번호 모두 넣기). 두 작성자가 합의"
cat > docs/CONTRIBUTING.md <<'MD'
# Contributing Guide

## 브랜치 네이밍 규칙
- 형식: feature/<name>-<topic>-<issue번호> (소문자, 하이픈)
MD
run "grep -c '<<<<<<<' docs/CONTRIBUTING.md || true"
as member2 "git add docs/CONTRIBUTING.md && git commit -qm 'docs: resolve branch rule conflict by combining name and issue rules'"
run "git log --oneline --graph -6"
pause

step "충돌 #2 (비자명): 한쪽은 폴더 이름 변경, 다른 쪽은 내용 수정"
as leader "git switch -q main && git switch -qc feature/leader-rename-utils && git mv src/utils src/toolkit"
replace tests/test_string_utils.py "src.utils" "src.toolkit"
as leader "git commit -qam 'refactor: rename utils package to toolkit'"
as member1 "git switch -q main && git switch -qc feature/member1-snake-case"
printf '\n\ndef snake_case(text):\n    return "_".join(text.lower().split())\n' >> src/utils/string_utils.py
replace tests/test_string_utils.py "import slugify" "import slugify, snake_case"
as member1 "git commit -qam 'feat: add snake_case to string utils'"
as leader "git switch -q main && git merge -q --no-ff feature/leader-rename-utils -m 'Merge pull request #9 from feature/leader-rename-utils'"
pause
run "git switch -q feature/member1-snake-case"
run "git merge main || true"
run "git status --short"
note "string_utils.py: Git이 이름 변경을 감지해 src/toolkit/ 으로 옮겨 자동 병합"
note "test 파일 import 줄: 양쪽이 같은 줄을 다르게 고쳐서 충돌"
run "cat tests/test_string_utils.py"
pause
note "해결: 새 경로(toolkit) + 새 함수(snake_case) 둘 다 반영"
echo 'from src.toolkit.string_utils import slugify, snake_case' > tests/test_string_utils.py
run "ls src/utils 2>/dev/null || echo 'src/utils 없음 (이름 변경 반영됨)'"
run "grep -n snake_case src/toolkit/string_utils.py"
as member1 "git add tests/test_string_utils.py && git commit -qm 'fix: resolve rename conflict by importing snake_case from toolkit'"
run "git log --oneline --graph --all"
note "예방: 이름 변경 PR은 미리 공지하고, 병합 직후 모두 main을 merge 받는다"
