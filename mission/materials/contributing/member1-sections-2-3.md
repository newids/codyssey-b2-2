<!-- 팀원1이 docs/CONTRIBUTING.md의 2·3절에 옮겨 적는 초안. 팀 회의에서 정한 내용과 다르면 고쳐서 쓴다. -->

## 2. 브랜치 네이밍 규칙

- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈)
- 이름은 `leader`, `member1`, `member2` 중 하나. 예: `feature/leader-math-utils`, `feature/member2-date-utils`
- 버그 수정도 `feature/`를 쓴다(브랜치 종류를 늘리지 않는다).

## 3. 커밋 메시지 컨벤션

형식: `<type>: <무엇을 어떻게>` (영어 소문자 동사로 시작, 2단어 이상)

| type | 용도 | 예 |
| --- | --- | --- |
| `feat` | 기능 추가 | `feat: add clamp function to math utils` |
| `fix` | 버그 수정 | `fix: handle empty list in average` |
| `docs` | 문서 | `docs: add review rules to contributing guide` |
| `refactor` | 동작 변화 없는 구조 변경 | `refactor: rename utils package to toolkit` |
| `test` | 테스트 | `test: add edge cases for chunk` |
| `chore` | 설정·기타 | `chore: set team github ids` |

금지(의미 없는 메시지):
- 대상을 알 수 없는 단어만: `update`, `fix`, `temp`, `wip`, `final`
- 무엇을/왜가 없는 문구: `bug fix`, `edit file`, `feat: update`

자동 검사: `git config core.hooksPath .githooks`를 한 번 실행하면 규칙을 어긴 커밋이 거부된다.
(검사기 코드: `tools/commit_lint.py`)
