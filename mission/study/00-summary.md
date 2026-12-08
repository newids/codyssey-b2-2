# 요약 노트: Git 협업 핵심

주제별 자세한 설명은 01~04 문서에 있다. 이 문서는 평가 직전에 다시 보는 용도다.

## 1. 브랜치 = 커밋을 가리키는 포인터

- 브랜치는 `.git/refs/heads/<이름>` 파일 하나이고, 안에는 커밋 해시 한 줄만 있다.
- `HEAD`는 "지금 서 있는 브랜치"를 가리킨다 (`ref: refs/heads/main`).
- 커밋하면 **현재 브랜치 포인터만** 새 커밋으로 이동한다. 다른 브랜치는 그대로.
- 그래서 브랜치 생성은 파일 복사가 아니라 41바이트 파일 생성 → 거의 공짜.
- 나누는 이유: 미완성 작업이 `main`을 깨지 않게 **격리**, 여러 명이 서로 기다리지 않고 **병렬** 작업.

```text
        main                      main
         ↓                         ↓
  A ← B ← C          →     A ← B ← C ← D
         ↑                              ↑
     feature                         feature (커밋 후 이동)
```
확인: `scripts/demo_branch_pointer.sh` · 자세히: [01](01-branch-and-github-flow.md)

## 2. GitHub Flow

1. `main`은 항상 동작하는 상태
2. 작업마다 `main`에서 `feature/*` 생성
3. 커밋·push → PR 열기 → 리뷰 → 승인
4. `main`에 병합 → 브랜치 삭제

| 비교 | GitHub Flow | Git Flow |
| --- | --- | --- |
| 브랜치 | main + feature | main, develop, feature, release, hotfix |
| 맞는 곳 | 작은 팀, 수시 배포 | 정해진 릴리스 주기, 여러 버전 유지 |

## 3. PR과 코드 리뷰

- PR = "이 브랜치를 main에 합쳐 주세요"라는 요청 + 토론 공간.
- 가치: ① 병합 전 버그 발견 ② 지식 공유(혼자만 아는 코드 방지) ③ 왜 바꿨는지 기록 ④ `Closes #n`으로 이슈 추적
- 좋은 리뷰: 라인 근거 + 질문/대안/리스크. "LGTM"만은 리뷰가 아니다.
- 보호 규칙(직접 push 금지, 승인 1명)이 이 과정을 **강제**한다.

## 4. 충돌과 마커

- 두 브랜치가 공통 조상 이후 **같은 파일의 같은 부분**을 다르게 고치면, Git은 어느 쪽이 맞는지 판단할 수 없어 사람에게 넘긴다.
- 다른 부분을 고쳤으면 자동 병합된다(충돌 아님).

```text
<<<<<<< HEAD          ← 여기부터: 지금 내 브랜치 내용
내 변경
=======               ← 구분선
상대 변경
>>>>>>> main          ← 여기까지: 병합해 들어오는 브랜치 내용
```
- 해결 = 마커 3종을 지우고 올바른 최종 내용 작성 → `git add` → `git commit`.
- 비자명 충돌: 같은 hunk 충돌, 또는 이름 변경 vs 내용 수정(자동 병합돼도 옛 경로 참조가 남아 깨질 수 있음).
- 포기: `git merge --abort`
- 확인: `scripts/demo_conflict.sh`

## 5. reset / revert / stash

| 명령 | 하는 일 | 히스토리 | 언제 |
| --- | --- | --- | --- |
| `commit --amend` | 마지막 커밋을 새 커밋으로 교체 | 바뀜 | push 전 메시지·누락 파일 수정 |
| `reset --soft HEAD~1` | 포인터만 1칸 뒤로, 변경은 staged 유지 | 바뀜 | push 전 커밋 다시 하기 |
| `reset --mixed`(기본) | 포인터 뒤로, 변경은 unstaged | 바뀜 | |
| `reset --hard` | 포인터 뒤로, 변경 삭제 | 바뀜 | 위험. `reflog`로만 복구 |
| `revert <해시>` | 반대 변경을 담은 **새 커밋** 생성 | 보존 | **이미 push된** 커밋 취소 |
| `stash` / `stash pop` | 커밋 안 한 변경을 임시 보관 / 복원 | 무관 | 급히 브랜치 전환 |

한 줄 원칙: **공유된 커밋은 revert, 나만 가진 커밋은 reset/amend.**
확인: `scripts/demo_troubleshooting.sh`

## 6. 재현 가능한 기록

- 기록 4요소: **상황 → 명령/절차 → 결과 → 주의점(왜 이 방법)**
- 충돌 마커는 해결 **전에** 복사해 둔다.
- 다른 사람이 문서만 보고 같은 상황을 다시 만들 수 있어야 한다 → 이 저장소는 `scripts/demo_*.sh`로 실제 재현까지 가능.

## 자주 쓰는 명령

```bash
git log --oneline --graph --all     # 히스토리 그림
git reflog                          # HEAD 이동 기록 (사라진 커밋 찾기)
git merge --abort                   # 병합 중단
git restore --staged <파일>         # stage 취소
git switch -c <브랜치>              # 생성 + 전환
```
