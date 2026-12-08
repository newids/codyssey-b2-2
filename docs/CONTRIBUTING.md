# Contributing Guide

> 분담 작성: 1·6·7절 팀장, 2·3절 팀원1, 4·5절 팀원2. 8절은 저장소를 준비할 때 넣은 공통 규칙이다.

## 1. 브랜치 전략 (GitHub Flow)

- main: 항상 배포 가능한 상태(우리 팀 기준: 테스트가 모두 통과). 직접 push 금지(보호 규칙), PR로만 병합.
- feature/*: 작업 1개 = Issue 1개 = 브랜치 1개 = PR 1개. 병합 후 삭제.
- 작업 단위를 나누는 기준(셋 다 만족해야 브랜치 1개):
  - 목적이 하나다. PR 제목을 <type>: <무엇을> 한 줄로 쓸 수 있다(그리고가 들어가면 나눈다).
  - 혼자 병합돼도 main이 깨지지 않는다. 다른 PR을 기다리지 않고 테스트가 통과한다.
  - 한 번에 리뷰할 수 있다. 담당 파일/섹션 1곳, 하루 안에 끝나는 크기.
- 우리 팀이 GitHub Flow를 선택한 이유:
  - 브랜치가 main과 feature/* 두 종류뿐이라 3명이 바로 익힐 수 있다.
  - 모든 변경이 PR을 거치므로 리뷰와 이슈 추적 기록이 한곳에 남는다.
  - 릴리스 주기가 없는 학습용 저장소에 develop/release 브랜치는 과하다.

## 2. 브랜치 네이밍 규칙

- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈). 이슈 번호는 브랜치 이름에 넣지 않고 PR 본문의 `Closes #n`으로 잇는다.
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

- 제목은 커밋 규칙과 같은 형식. 본문은 템플릿(`.github/PULL_REQUEST_TEMPLATE.md`)을 채운다.
- 본문 필수 항목: `Closes #이슈번호`, 변경 사항(What), 변경 이유(Why), 테스트/검증(How)
- 병합 조건: 승인 1명 이상 + 모든 리뷰 대화 Resolve + 충돌 없음
- 병합 방식: **Create a merge commit** (브랜치 흔적을 그래프에 남긴다). 병합은 작성자가 한다.
- 리뷰 반영은 새 커밋으로 올리고, 코멘트에 `abc1234에서 반영했습니다`라고 답글을 단다.

## 5. 코드 리뷰 규칙

- 리뷰어 배정(순환): 팀장의 PR은 팀원1, 팀원1의 PR은 팀원2, 팀원2의 PR은 팀장이 본다.
- 모든 PR에 **실질 코멘트 1개 이상**. "LGTM", "좋아요"만 남기고 승인하지 않는다.
- 실질 코멘트 = 파일·라인을 근거로 한 질문 / 대안 제안 / 리스크 지적 / 개선 제안
  - 좋은 예: "`list_utils.py` 12행: size가 0이면 어떤 오류가 나는지 테스트가 있나요?"
  - 나쁜 예: "LGTM"
- 작성자는 모든 코멘트에 답글(반영 커밋 또는 반영하지 않는 이유)을 단다.
- 24시간 안에 리뷰한다. 사람을 평가하지 않고 코드에 대해 말한다.

## 6. 충돌 대응 흐름

| 단계 | 누가 | 어떻게 |
| --- | --- | --- |
| 1. 발견 | PR 작성자 | PR에 "This branch has conflicts" 표시 또는 로컬 merge 실패 |
| 2. 공유 | PR 작성자 | 팀 채널에 파일명과 상대 PR을 알리고, 충돌 마커를 **해결 전에 복사**해 둔다 |
| 3. 해결 | PR 작성자 + 상대 작성자 | 내 브랜치에 최신 main을 **merge**(강제 푸시가 필요한 rebase 금지) → 마커 정리 → 테스트 → 커밋 |
| 4. 기록 | PR 작성자 | 같은 PR 안에서 `docs/conflict-resolution.md`에 템플릿대로 기록 |
| 5. 확인 | 리뷰어 | 해결 결과를 리뷰하고 승인 |

```bash
git switch feature/<이름>-<주제>
git fetch origin && git merge origin/main      # 충돌 발생
git status                                     # both modified 파일 확인
git diff > ../conflict.txt                     # 마커가 든 상태를 저장소 밖에 저장(기록 재료)
# 마커(<<<<<<< ======= >>>>>>>) 정리 후
python3 -m unittest discover -s tests -t .
git add <파일> && git commit                   # 병합 커밋 생성
git push                                       # 일반 push (force 아님)
```

### 같은 파일·같은 영역에서 충돌이 반복될 때

| 원인 | 예방 |
| --- | --- |
| 여러 명이 한 파일의 같은 섹션을 동시에 수정 | 파일·섹션 담당을 나눈다(CODEOWNERS, 모듈별 파일 분리) |
| 브랜치가 오래 살아 `main`과 멀어짐 | 작업 단위를 작게, 하루 한 번 `main`을 merge 받는다 |
| 이름 변경·포맷 정리 같은 넓은 변경이 기능 작업과 겹침 | 팀 채널에 먼저 공지하고 단독 PR로 먼저 병합한다 |
| 병합 순서를 정하지 않음 | 겹치는 PR은 순서를 정하고, 뒤 PR이 `main`을 merge 받는다 |

## 7. 긴급 핫픽스 (main에 문제가 생겼을 때)

보호 규칙을 끄거나 `main`에 직접 push하지 않는다. 평소와 같은 흐름을 가장 짧게 돈다.

1. 이슈 생성 후 팀 채널에 공유(무엇이 깨졌는지, 누가 고치는지)
2. 최신 `main`에서 `feature/<이름>-hotfix-<주제>` 분기
3. 최소 수정 + 문제를 재현하는 테스트 추가 (원인이 최근 커밋이면 `git revert`가 가장 빠르다)
4. PR 생성(`Closes #n`, 제목에 `fix:`), 리뷰어 1명이 즉시 리뷰·승인
5. 병합 → `main`에서 테스트로 확인(배포가 있다면 여기서 배포)
6. 진행 중인 모든 브랜치가 `main`을 merge 받는다

## 8. 금지 사항 (운영 안정성)

- `main` 포함 공유 브랜치에서 `reset`/`rebase`/`push --force` 금지
- 내 브랜치라도 리뷰가 시작된 뒤에는 팀 합의 없이 히스토리 재작성 금지
- 이미 push된 커밋 취소는 `git revert` 사용 (`docs/troubleshooting-log.md` 참고)
- 의미 없는 커밋 메시지가 이미 push되었다면: 공유 브랜치는 고치지 않고 그대로 둔다(PR 제목·본문으로 보완).
  혼자 쓰는 브랜치이고 리뷰 전일 때만 팀에 알린 뒤 `git rebase -i`(reword) + `git push --force-with-lease`.
  재발 방지는 commit-msg 훅과 PR 체크리스트의 `commit_lint --range`로 한다.
