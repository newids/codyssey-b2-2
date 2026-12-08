# 작성 예시: History Cleanup (보너스: `git rebase -i`)

> `scripts/rehearse_mission.sh` 예행연습에서 나온 출력으로 쓴 예시다. 실제 기록은 `docs/history-cleanup.md`에 쓴다.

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
```

## 정리 후
```text
f835ab5 test: add math utils tests
a4c0fcd feat: add clamp and average to math utils
```

## 비교와 주의점
- "기능 추가"와 "바로 고친 문구"가 하나의 커밋이 되어, 리뷰어가 볼 커밋이 3개에서 2개로 줄었다.
- 손대지 않은 `test:` 커밋까지 해시가 모두 바뀌었다(`0b22b03` → `f835ab5`). 이미 push한 브랜치였다면 강제 푸시가 필요했을 것이다.
- 관련 PR: #18(링크)
