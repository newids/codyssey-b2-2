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

## 리베이스 안전 수칙
- 왜 위험한가: 리베이스는 커밋을 새로 만들어 해시를 바꾼다. 같은 브랜치를 받은 팀원의 히스토리와 어긋나 중복 커밋·충돌·작업 유실이 생긴다.
1. push 전이거나 나만 쓰는 브랜치에서만 한다. `main`과 공유 브랜치는 금지.
2. 리뷰가 시작된 뒤에는 하지 않는다(코멘트가 가리키던 커밋이 사라진다).
3. 꼭 push해야 하면 팀에 알리고 `--force` 대신 `--force-with-lease`를 쓴다.
4. 시작 전 `git branch backup/<이름>`으로 백업하고, 잘못되면 `git rebase --abort` 또는 `git reflog`로 복구한다.
