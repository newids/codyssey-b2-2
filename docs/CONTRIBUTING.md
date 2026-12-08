# Contributing Guide

> 분담 작성: 1·6·7절 팀장, 2·3절 팀원1, 4·5절 팀원2. 8절은 저장소를 준비할 때 넣은 공통 규칙이다.

## 1. 브랜치 전략 (GitHub Flow)

(팀장 작성 예정)

## 2. 브랜치 네이밍 규칙

- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈)
- 이름은 `leader`, `member1`, `member2` 중 하나를 사용한다.
  - 예: `feature/leader-math-utils`, `feature/member2-date-utils`
- 버그 수정도 `feature/`를 사용한다. 브랜치 종류를 늘리지 않는다.

## 3. 커밋 메시지 컨벤션

형식: `<type>: <무엇을 어떻게>` (영어 소문자 동사로 시작, 2단어 이상)

| type | 용도 | 예시 |
| --- | --- | --- |
| `feat` | 기능 추가 | `feat: add clamp function to math utils` |
| `fix` | 버그 수정 | `fix: handle empty list in average` |
| `docs` | 문서 작성 및 수정 | `docs: add review rules to contributing guide` |
| `refactor` | 동작 변화 없는 구조 변경 | `refactor: rename utils package to toolkit` |
| `test` | 테스트 추가 및 수정 | `test: add edge cases for chunk` |
| `chore` | 설정 및 기타 작업 | `chore: set team github ids` |

### 금지 사항

- 변경 대상을 알 수 없는 단어: `update`, `fix`, `temp`, `wip`, `final`
- 구체적인 변경 내용이 없는 문구: `bug fix`, `edit file`, `feat: update`

### 자동 검사

`git config core.hooksPath .githooks`를 한 번 실행하면 규칙을 위반한 커밋 메시지를 자동으로 검사하고 거부한다.

- 검사기 코드: `tools/commit_lint.py`

## 4. PR 규칙

(팀원2 작성 예정)

## 5. 코드 리뷰 규칙

(팀원2 작성 예정)

## 6. 충돌 대응 흐름

(팀장 작성 예정)

## 7. 긴급 핫픽스 (main에 문제가 생겼을 때)

(팀장 작성 예정)

## 8. 금지 사항 (운영 안정성)

- `main` 포함 공유 브랜치에서 `reset`/`rebase`/`push --force` 금지
- 내 브랜치라도 리뷰가 시작된 뒤에는 팀 합의 없이 히스토리 재작성 금지
- 이미 push된 커밋 취소는 `git revert` 사용 (`docs/troubleshooting-log.md` 참고)
- 의미 없는 커밋 메시지가 이미 push되었다면: 공유 브랜치는 고치지 않고 그대로 둔다(PR 제목·본문으로 보완).
  혼자 쓰는 브랜치이고 리뷰 전일 때만 팀에 알린 뒤 `git rebase -i`(reword) + `git push --force-with-lease`.
  재발 방지는 commit-msg 훅과 PR 체크리스트의 `commit_lint --range`로 한다.
