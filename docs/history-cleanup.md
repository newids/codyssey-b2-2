# History Cleanup (보너스: `git rebase -i`)

> 작성 방법: 팀장이 작업 T5(`feature/leader-math-utils`)에서 push 전에 수행하고 같은 PR에 기록한다.
> 작성 예시: [mission/materials/logs/history-cleanup-example.md](../mission/materials/logs/history-cleanup-example.md)

## 정리 전

(팀장 작성 예정: `git log --oneline main..HEAD` 출력)

## 명령

(팀장 작성 예정)

## 정리 후

(팀장 작성 예정: `git log --oneline main..HEAD` 출력)

## 비교와 주의점

(팀장 작성 예정)

## 리베이스 안전 수칙

- 왜 위험한가: 리베이스는 커밋을 새로 만들어 해시를 바꾼다. 같은 브랜치를 받은 팀원의 히스토리와 어긋나 중복 커밋·충돌·작업 유실이 생긴다.
1. push 전이거나 나만 쓰는 브랜치에서만 한다. `main`과 공유 브랜치는 금지.
2. 리뷰가 시작된 뒤에는 하지 않는다(코멘트가 가리키던 커밋이 사라진다).
3. 꼭 push해야 하면 팀에 알리고 `--force` 대신 `--force-with-lease`를 쓴다.
4. 시작 전 `git branch backup/<이름>`으로 백업하고, 잘못되면 `git rebase --abort` 또는 `git reflog`로 복구한다.
