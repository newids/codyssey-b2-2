# Contributing Guide

> 분담 작성: 브랜치·커밋 규칙(lee), PR·리뷰 규칙(park), 충돌 대응 흐름(choi), 문서 뼈대(kim)

## 1. 브랜치 전략 (GitHub Flow)

- `main`: 항상 테스트가 통과하는 상태. 직접 push 금지(보호 규칙), PR로만 병합.
- `feature/*`: 작업 1개 = Issue 1개 = 브랜치 1개 = PR 1개. 병합 후 삭제.
- 우리 팀이 GitHub Flow를 선택한 이유:
  1. 브랜치가 두 종류뿐이라 4명이 바로 익힐 수 있다.
  2. 모든 변경이 PR을 거치므로 리뷰와 이슈 추적 기록이 한곳에 남는다.
  3. 릴리스 주기가 없는 학습용 저장소에 develop/release 브랜치는 과하다.

## 2. 브랜치 네이밍 규칙 (작성: lee)

- 형식: `feature/<이름>-<주제>` — 소문자, 단어는 하이픈
- 예: `feature/kim-math-utils`, `feature/choi-revert-date-format`
- 버그 수정도 `feature/`를 쓴다(브랜치 종류를 늘리지 않는다).

## 3. 커밋 메시지 컨벤션 (작성: lee)

형식: `<type>: <무엇을 어떻게>` (영어 소문자 동사로 시작, 2단어 이상)

| type | 용도 | 예 |
| --- | --- | --- |
| `feat` | 기능 추가 | `feat: add clamp function to math utils` |
| `fix` | 버그 수정 | `fix: handle empty list in average` |
| `docs` | 문서 | `docs: add review rules to contributing guide` |
| `refactor` | 동작 변화 없는 구조 변경 | `refactor: rename utils package to toolkit` |
| `test` | 테스트 | `test: add edge cases for chunk` |
| `chore` | 설정·기타 | `chore: add pr template` |

금지(의미 없는 메시지):
- 대상을 알 수 없는 단어만: `update`, `fix`, `temp`, `wip`, `final`
- 무엇을/왜가 없는 문구: `bug fix`, `edit file`, `feat: update`

자동 검사: `git config core.hooksPath .githooks` 를 한 번 실행하면 규칙을 어긴 커밋이 거부된다.
(검사기 코드: `tools/commit_lint.py`)

## 4. PR 규칙 (작성: park)

- 제목은 커밋 규칙과 같은 형식. 본문은 템플릿(`.github/PULL_REQUEST_TEMPLATE.md`)을 채운다.
- 본문 필수 항목: `Closes #이슈번호`, 변경 사항(What), 변경 이유(Why), 테스트/검증(How)
- 병합 조건: 승인 1명 이상 + 모든 리뷰 대화 Resolve + 충돌 없음
- 병합 방식: **Create a merge commit** (브랜치 흔적을 그래프에 남긴다). 병합은 작성자가 한다.
- 리뷰 반영은 새 커밋으로 올리고, 코멘트에 `abc1234에서 반영했습니다`라고 답글을 단다.

## 5. 코드 리뷰 규칙 (작성: park)

- 리뷰어 배정(순환): kim→lee, lee→park, park→choi, choi→kim (작성자→1차 리뷰어)
- 모든 PR에 **실질 코멘트 1개 이상**. "LGTM", "좋아요"만 남기고 승인하지 않는다.
- 실질 코멘트 = 파일·라인을 근거로 한 질문 / 대안 제안 / 리스크 지적 / 개선 제안
  - 좋은 예: "`list_utils.py` 12행: size가 0이면 무한 루프가 아니라 ValueError가 나는지 테스트가 있나요?"
  - 나쁜 예: "LGTM 👍"
- 작성자는 모든 코멘트에 답글(반영 커밋 또는 반영하지 않는 이유)을 단다.
- 24시간 안에 리뷰한다. 사람을 평가하지 말고 코드에 대해 말한다.

## 6. 충돌 대응 흐름 (작성: choi)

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
# 마커(<<<<<<< ======= >>>>>>>) 정리 후
python3 -m unittest discover -s tests -t .
git add <파일> && git commit                   # 병합 커밋 생성
git push                                       # 일반 push (force 아님)
```

## 7. 금지 사항 (운영 안정성)

- `main` 포함 공유 브랜치에서 `reset`/`rebase`/`push --force` 금지
- 내 브랜치라도 리뷰가 시작된 뒤에는 팀 합의 없이 히스토리 재작성 금지
- 이미 push된 커밋 취소는 `git revert` 사용 (`docs/troubleshooting-log.md` 참고)
