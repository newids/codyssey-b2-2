#!/usr/bin/env bash
# 과제 목표 1 시연: 브랜치 = 커밋을 가리키는 포인터
source "$(dirname "$0")/_demo_lib.sh"
new_sandbox
run "git init -q -b main repo && cd repo"
as leader "echo 'v1' > app.txt && git add app.txt && git commit -qm 'feat: add first app file'"

step "1. HEAD는 '지금 서 있는 브랜치'를 가리킨다"
run "cat .git/HEAD"
run "cat .git/refs/heads/main"
pause

step "2. 브랜치 생성 = 같은 해시를 담은 파일 하나 생성 (파일 복사 없음)"
run "git switch -qc feature/member1-demo"
run "cat .git/refs/heads/feature/member1-demo"
run "cat .git/HEAD"
pause

step "3. 커밋하면 현재 브랜치 포인터만 앞으로 이동"
as member1 "echo 'v2' >> app.txt && git commit -qam 'feat: append second line to app'"
run "echo main=\$(cat .git/refs/heads/main)"
run "echo feature=\$(cat .git/refs/heads/feature/member1-demo)"
run "git log --oneline --graph --all"
