# History Cleanup (보너스: `git rebase -i`)

> 리허설 출력(`scripts/demo_troubleshooting.sh` 마지막 단계). 실제 수행 후 TODO를 채운다.

- 수행: park / 브랜치: `feature/park-list-utils` (push 전, 개인 브랜치)

## 정리 전
```text
5f92e93 fix: handle zero size in chunk
e22e8ca feat: add chunk function to list utils
```

## 명령
```bash
git rebase -i HEAD~2
# 에디터에서
#   pick   e22e8ca feat: add chunk function to list utils
#   squash 5f92e93 fix: handle zero size in chunk
```

## 정리 후
```text
b697c16 feat: add chunk function to list utils
```

## 비교와 주의점
- 리뷰어가 보기에 "기능 추가 + 바로 고친 실수"가 하나의 의미 있는 커밋이 되었다.
- 해시가 모두 바뀐다 → 이미 push한 브랜치라면 강제 푸시가 필요하므로 팀 합의 없이 하지 않는다. `main`에서는 금지.
- 관련 PR: TODO
