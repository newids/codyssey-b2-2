# History Cleanup (보너스: `git rebase -i`)

- 수행: 팀장 / 브랜치: `feature/leader-math-utils` (push 전, 개인 브랜치)

## 정리 전
```text
0b22b03 test: add math utils tests
faf0b60 fix: clarify average docstring wording
a0617a4 feat: add clamp and average to math utils
```

## 명령
```bash
git branch backup/leader-math-utils
git rebase -i main
# 에디터에서 두 번째 줄을 fixup으로 바꿈
#   pick   a0617a4 feat: add clamp and average to math utils
#   fixup  faf0b60 fix: clarify average docstring wording
#   pick   0b22b03 test: add math utils tests
42a821c (HEAD -> feature/leader-math-utils) test: add math utils tests
f5f43e7 fix: clarify average docstring wording
9d82444 feat: add clamp and average to math utils
```

## 정리 후
```text
01aa397 (HEAD -> feature/leader-math-utils) test: add math utils tests
127a245 feat: add clamp and average to math utils
```

## 비교와 주의점
- "기능 추가"와 "바로 고친 문구"가 하나의 커밋이 되어, 리뷰어가 볼 커밋이 3개에서 2개로 줄었다.
- 손대지 않은 `test:` 커밋까지 해시가 모두 바뀌었다(`0b22b03` → `f835ab5`). 이미 push한 브랜치였다면 강제 푸시가 필요했을 것이다.

## 리베이스 안전 수칙

- 왜 위험한가: 리베이스는 커밋을 새로 만들어 해시를 바꾼다. 같은 브랜치를 받은 팀원의 히스토리와 어긋나 중복 커밋·충돌·작업 유실이 생긴다.
1. push 전이거나 나만 쓰는 브랜치에서만 한다. `main`과 공유 브랜치는 금지.
2. 리뷰가 시작된 뒤에는 하지 않는다(코멘트가 가리키던 커밋이 사라진다).
3. 꼭 push해야 하면 팀에 알리고 `--force` 대신 `--force-with-lease`를 쓴다.
4. 시작 전 `git branch backup/<이름>`으로 백업하고, 잘못되면 `git rebase --abort` 또는 `git reflog`로 복구한다.
