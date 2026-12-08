#!/usr/bin/env bash
# 과제 목표 5 / 요구사항 4.8 시연: amend, reset --soft, revert, stash (+보너스 rebase -i)
source "$(dirname "$0")/_demo_lib.sh"
new_sandbox
run "git init -q --bare -b main remote.git && git clone -q remote.git repo 2>/dev/null && cd repo"
git symbolic-ref HEAD refs/heads/main
as leader "echo '# demo' > README.md && git add . && git commit -qm 'chore: add readme for demo' && git push -q origin main"

step "1. git commit --amend : 최근 커밋 메시지 수정 (push 전)"
as leader "git switch -qc feature/leader-math-utils && echo 'def clamp(): ...' > math_utils.py && git add . && git commit -qm 'feat: add clmap'"
run "git log --oneline -1"
as leader "git commit -q --amend -m 'feat: add clamp function to math utils'"
run "git log --oneline -1"
note "해시가 바뀜 = 새 커밋으로 교체됨. 이미 push한 커밋에는 쓰지 않는다"
pause

step "2. git reset --soft HEAD~1 : 커밋 취소, 변경은 staged 상태로 유지"
as member1 "git switch -q main && git switch -qc feature/member1-string-utils && echo 'def slugify(): ...' > string_utils.py && echo 'typo fix' >> README.md && git add . && git commit -qm 'feat: add slugify and fix readme typo'"
note "관련 없는 두 변경이 한 커밋에 섞임 → 둘로 나누고 싶다"
run "git reset --soft HEAD~1"
run "git status --short"
as member1 "git restore --staged README.md && git commit -qm 'feat: add slugify to string utils'"
as member1 "git commit -qam 'docs: fix typo in readme'"
run "git log --oneline -3"
pause

step "3. git revert : 이미 push된 커밋 취소 (히스토리 보존)"
as member2 "git switch -q main && echo 'DATE_FORMAT = \"%d/%m\"' > date_utils.py && git add . && git commit -qm 'feat: change date format to day first' && git push -q origin main"
note "팀원이 이미 pull했을 수 있음 → reset + 강제 푸시 금지, revert 사용"
as member2 "git revert --no-edit HEAD"
run "git push -q origin main && git log --oneline -3"
note "실제 팀 저장소는 main이 보호되어 있으므로 revert 커밋도 브랜치에서 만들어 PR로 병합한다"
pause

step "4. git stash / git stash pop : 작업 보관 후 브랜치 전환"
as member2 "git switch -qc feature/member2-list-utils && echo 'def chunk(): ...  # 작성 중' > list_utils.py && git add list_utils.py"
note "작업 중 급한 리뷰 요청이 옴 → 미완성이라 커밋하기 애매함"
run "git stash push -m 'member2: chunk 작성 중'"
run "git stash list && git status --short && echo '(작업 트리 깨끗함)'"
run "git switch -q feature/member1-string-utils && git log --oneline -1 && git switch -q feature/member2-list-utils"
run "git stash pop && git status --short"
pause

step "보너스: git rebase -i 로 개인 브랜치 커밋 squash (push 전)"
as member2 "git commit -qm 'feat: add chunk function to list utils' && echo '# size 0 처리' >> list_utils.py && git commit -qam 'fix: handle zero size in chunk'"
run "git log --oneline -3"
note "시연에서는 에디터 대신 GIT_SEQUENCE_EDITOR로 두 번째 pick을 squash로 바꿈"
as member2 "GIT_SEQUENCE_EDITOR=\"sed -i.bak '2s/^pick/squash/'\" GIT_EDITOR=true git rebase -q -i HEAD~2"
run "git log --oneline -2"
note "공유 브랜치(main)나 이미 리뷰 중인 PR 브랜치에서는 팀 합의 없이 하지 않는다"
