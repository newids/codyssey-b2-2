# 평가 대비 답변

> `B2-2 평가항목.md`가 비어 있어, 원문의 **과제 목표 6개 + 기능 요구사항 4.1~4.10 + 보너스**를 평가 기준으로 보고 작성했다.
> 평가항목이 공개되면 항목 번호에 맞춰 이 표를 재배치한다.

## A. 과제 목표 (구두 설명)

### Q1. 브랜치는 내부적으로 어떻게 동작하나? 왜 나눠서 작업하나?
- 브랜치는 **특정 커밋을 가리키는 포인터**다. `.git/refs/heads/main` 파일에 커밋 해시 한 줄이 들어 있다.
- `HEAD`는 현재 브랜치를 가리키고, 커밋하면 현재 브랜치 포인터만 새 커밋으로 이동한다.
- 나누는 이유: 미완성 작업을 `main`과 격리해 main을 깨지 않고, 여러 명이 동시에 작업하기 위해서.
- 증거: `scripts/demo_branch_pointer.sh` — 새 브랜치 파일에 main과 같은 해시가 들어 있음.

### Q2. GitHub Flow란? 왜 필요한가?
- `main`은 항상 동작 가능하게 두고, 작업마다 `feature/*` 브랜치 → PR → 리뷰 → main 병합하는 단순한 전략.
- 필요한 이유: 누가 무엇을 바꾸는지 PR 단위로 보이고, 검토 없이 main이 깨지는 일을 막는다. 브랜치가 두 종류라 작은 팀이 바로 쓸 수 있다.
- 증거: README·CONTRIBUTING의 선택 이유 3줄, 보호 규칙.

### Q3. PR의 목적과 코드 리뷰의 가치는?
- PR: 병합 전에 변경을 설명(What/Why/How)하고 검토받는 관문. 이슈와 연결해 추적.
- 리뷰 가치: 버그 조기 발견, 지식 공유, 결정 이유 기록, 코드 품질 기준 통일.
- 증거: 각 PR의 라인 코멘트 → 반영 커밋 → 답글 흐름.

### Q4. 충돌은 왜 생기고 마커는 무슨 뜻인가?
- 공통 조상 이후 두 브랜치가 **같은 파일의 같은 부분**을 다르게 고치면 Git이 자동으로 고를 수 없어 발생.
- `<<<<<<< HEAD`~`=======`: 현재 내 브랜치 / `=======`~`>>>>>>> 브랜치명`: 병합해 들어오는 쪽.
- 해결: 마커 지우고 최종 내용 작성 → `git add` → `git commit`. 포기는 `git merge --abort`.
- 증거: `docs/conflict-resolution.md` 2건, `scripts/demo_conflict.sh`.

### Q5. reset, revert, stash 차이와 사용 시점?
- **reset**: 브랜치 포인터를 과거로 옮김. 히스토리가 바뀌므로 **push 전 로컬 커밋**에만. `--soft`는 변경을 staged로 유지.
- **revert**: 취소하는 **새 커밋**을 만듦. 히스토리 보존 → **이미 push된 커밋** 취소에 사용.
- **stash**: 커밋하지 않은 변경을 임시 보관 → 급히 브랜치를 바꿀 때.
- 한 줄: 공유된 커밋은 revert, 나만 가진 커밋은 reset.

### Q6. 문제 발생 시 재현 가능하게 기록하는 방법은?
- 상황(어느 브랜치/파일/무슨 일) → 실행한 명령 → 결과 → 주의점과 선택 이유, 그리고 PR·커밋 링크.
- 충돌 마커는 해결 전에 복사. 우리는 기록에 더해 `scripts/demo_*.sh`로 같은 상황을 실제로 다시 만들 수 있게 했다.

## B. 요구사항 충족 여부 (증빙 위치)

| # | 요구사항 | 답변 / 증빙 |
| --- | --- | --- |
| 4.1 | 팀·저장소·폴더·보호 규칙 | 4인, 옵션 B. `README.md` `docs/` `src/` `team/` 존재. 보호 규칙은 `scripts/setup_github.sh`로 적용(승인 1, 관리자 포함, force push 금지) + Settings 화면 |
| 4.2 | GitHub Flow, 네이밍, 이유 3줄 | `docs/CONTRIBUTING.md` 1~2절, README |
| 4.3 | Issue ↔ PR 연동 | PR 본문 `Closes #n`(템플릿에 고정), `SUBMISSION.md` 팀원별 Issue/PR 열 |
| 4.4 | 커밋 컨벤션, 의미 없는 메시지 금지 | CONTRIBUTING 3절 + `tools/commit_lint.py`(테스트 10개)와 commit-msg 훅으로 자동 차단 |
| 4.5 | 팀원별 PR 2 / 리뷰 2 / 반영 1 | 12개 PR(1인 3개), 순환 리뷰 배정(1인 3개 리뷰). `SUBMISSION.md` 표 |
| 4.6 | 실질 코멘트 1+, 상호작용 1+ | CONTRIBUTING 5절 기준. 각 PR의 라인 코멘트와 답글 |
| 4.7 | 충돌 2회, 비자명 1회 이상 | #1 같은 hunk, #2 이름 변경 vs 수정 — **둘 다 비자명**. `docs/conflict-resolution.md` |
| 4.8 | 트러블슈팅 4종 + 팀원 참여 | amend(kim) reset(lee) revert(choi) stash(park), 이름·역할 표기. `docs/troubleshooting-log.md` |
| 4.9 | CONTRIBUTING 분담 작성 | 절마다 작성자 표기, PR 2~4로 나눠 작성(커밋 작성자로 확인) |
| 4.10 | 결과물(A) + 팀원별 기여 커밋 | `src/utils/` 4모듈 × 2함수, docstring 예시, 테스트 32개. 각자 자기 모듈 PR |
| 보너스 | rebase -i, CODEOWNERS | `docs/history-cleanup.md`, `.github/CODEOWNERS` |
| 제약 | 강제 푸시·공유 브랜치 재작성 금지 | 충돌은 rebase 대신 merge로 해결, revert도 PR 경유, 보호 규칙에서 force push 차단 |

## C. 꼬리 질문 대비

| 질문 | 답 |
| --- | --- |
| 충돌 해결에 왜 rebase가 아니라 merge? | rebase는 이미 push한 브랜치의 해시를 바꿔 강제 푸시가 필요하다. merge는 일반 push로 끝난다 |
| 왜 squash merge를 안 썼나? | 팀원별 커밋과 브랜치 흔적이 그래프에 남아야 기여도·충돌 해결이 증빙된다 |
| `git pull`은 무엇인가? | `git fetch` + `git merge`(설정에 따라 rebase) |
| `reset --soft/--mixed/--hard` 차이? | 변경을 각각 staged 유지 / unstaged 유지 / 삭제 |
| 실수로 `reset --hard` 했다면? | `git reflog`에서 이전 해시를 찾아 `git reset --hard <해시>` 또는 새 브랜치로 복구 |
| 병합 커밋을 revert하려면? | `git revert -m 1 <머지해시>` — 1번 부모(main 쪽)를 기준으로 되돌림 |
| `Closes #n`이 안 닫혔다면? | 기본 브랜치로 가는 PR 본문에 있어야 한다. 제목이나 다른 브랜치 대상 PR이면 동작 안 함 |
| amend를 push 후에 하면? | 원격과 히스토리가 갈라져 push가 거부된다 → 강제 푸시 필요 → 공유 브랜치에선 금지 |
| stash에 새 파일이 안 들어갔다면? | untracked 파일은 기본 제외. `git stash -u` |
| 관리자는 보호 규칙을 우회할 수 있나? | 기본은 가능. 그래서 `enforce_admins`(Do not allow bypassing)를 켰다 |
| 커밋 규칙을 어떻게 지키게 했나? | 문서 + `tools/commit_lint.py` commit-msg 훅. `--range`로 브랜치 전체 점검도 가능 |
