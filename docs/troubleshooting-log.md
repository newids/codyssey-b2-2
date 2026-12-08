# Troubleshooting Log

> 작성 방법: 시나리오를 수행한 사람이 그 작업의 PR 안에서 자기 기록을 채우고, 리뷰어가 문서만 보고 재현되는지 검토한다.
> 작성 예시: [mission/materials/logs/troubleshooting-log-example.md](../mission/materials/logs/troubleshooting-log-example.md)
>
> 고정 항목(모든 시나리오 공통): **참여자 → 상황(브랜치·파일·push 여부) → 명령/절차(실제 출력 포함) → 결과(+주의점) → 선택 이유(Why) → 관련 PR**

| 시나리오 | 수행·기록 | 검토(재현 확인) | 작업 |
| --- | --- | --- | --- |
| amend | 팀장 | 팀원1 | T1 |
| reset --soft | 팀원1 | 팀원2 | T6 |
| revert | 팀원2 | 팀장 | T11 |
| stash | 팀원2 | 팀장 | T7 |

---

## 시나리오 1: `git commit --amend` (최근 커밋 메시지 수정)

(팀장 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)

git commit 명령 수행 중 message에 오타가 발생하여 amend 옵션으로 수정하였음.

```
git commit -am "chore: set team githb ids"
git log --oneline -1
git commit --amend -m "chore: set team github ids"
```
메시지가 고쳐졌고 해시가 바뀌었다(b33d074 → 794d9ae). 기존 커밋을 새 커밋으로 교체한 것이다.
 주의: 이미 push한 커밋을 amend하면 원격과 히스토리가 달라져 강제 푸시가 필요하다. push 전에만 쓴다.
왜 이 방법을 선택했는가(Why)
 push 전 마지막 커밋 하나의 메시지만 틀렸으므로, 커밋을 하나 더 만드는 것보다 교체가 깔끔하다.
```
b7ae12e (HEAD -> feature/leader-team-setup) chore: set team githb ids
0e5a92e (HEAD -> feature/leader-team-setup) chore: set team github ids
```
---

## 시나리오 2: `git reset --soft HEAD~1` (로컬 커밋 취소 + 변경 유지)

### 참여자
- 팀원1: hyun02063185-AX-beginner (실습 및 해결 과정 기록)

### 상황
- `feature/member1-string-utils` 브랜치에서 `slugify`, `truncate` 함수를 구현하고 테스트 코드를 작성하였다.
- `git add .` 명령어를 사용하면서 작업 확인용 임시 파일인 `notes.txt`가 커밋에 함께 포함되었다.
- 아직 원격 저장소에 push하지 않은 상태에서 불필요한 파일을 제외하고 다시 커밋해야 하는 상황이다.

### 시도한 명령/절차

1. 최근 커밋과 포함된 파일을 확인하였다.

   ```bash
   git log --oneline -2
   git show --stat --oneline HEAD
   ```

2. 최근 커밋을 취소하되 변경 사항은 스테이징 영역에 유지하였다.

   ```bash
   git reset --soft HEAD~1
   git status --short
   ```

3. `git status --short` 실행 결과

   ```text
   A  notes.txt
   A  src/utils/string_utils.py
   A  tests/test_string_utils.py
   ```

4. 임시 파일을 스테이징 영역에서 제외하고 삭제하였다.

   ```bash
   git restore --staged notes.txt
   rm notes.txt
   ```

5. 필요한 파일만 다시 커밋하였다.

   ```bash
   git commit -m "feat: add slugify and truncate to string utils"
   ```

6. 최종 커밋에 포함된 파일을 확인하였다.

   ```bash
   git show --stat --oneline HEAD
   ```

### 결과
- 최근 커밋을 취소하면서도 기존 소스 코드의 변경 사항을 유지할 수 있었다.
- 불필요한 `notes.txt`를 제외하고 필요한 파일만 다시 커밋하였다.
- 소스 코드의 손실 없이 잘못된 커밋을 정리하였다.

### 왜 이 방법을 선택했는가(Why)
- 아직 원격 저장소에 push하지 않은 개인 브랜치의 커밋이므로 `reset`을 사용해도 다른 팀원의 작업에 영향을 주지 않는다.
- `--soft` 옵션은 HEAD를 이전 커밋으로 이동시키면서 스테이징 영역과 작업 디렉터리의 변경 사항을 유지한다.
- 기존 변경 사항을 다시 작성하거나 스테이징할 필요 없이 불필요한 파일만 제외할 수 있다.

### 주의할 점
- 이미 원격 저장소에 공유된 커밋은 팀원과 합의 없이 reset하지 않는다.
- 공유된 커밋을 취소해야 하는 경우에는 기존 이력을 보존하는 `git revert`를 우선 고려한다.
- `git add .` 실행 후에는 `git status`를 통해 커밋에 포함될 파일을 확인한다.


---

## 시나리오 3: `git revert` (원격에 push된 커밋 취소)

(팀원2 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)

---

## 시나리오 4: `git stash` / `git stash pop` (작업 보관 후 전환)

(팀원2 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)
