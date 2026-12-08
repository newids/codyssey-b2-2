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

(팀원1 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)

---

## 시나리오 3: `git revert` (원격에 push된 커밋 취소)

### 참여자
- 팀원2: ellysuh22 (수행·기록), 팀장(검토)

### 상황
- `feature/member2-list-utils`에서 `src/utils/list_utils.py`만 복사하고 테스트는 아직 넣지 않은 미완성 상태였다.
- 이때 팀원1의 T6 PR(#20) 리뷰 요청이 와서, 팀원1 브랜치로 옮겨 코드를 직접 실행해 봐야 했다.
- 미완성 코드를 커밋하기는 애매했다.

### 시도한 명령/절차
1. 작업을 서랍(stash)에 넣었다. 새 파일(`??`)이라 `-u`를 붙였다.

   ```text
   $ git stash push -u -m "member2: list utils 작성 중"
   Saved working directory and index state On feature/member2-list-utils: member2: list utils 작성 중
   $ git stash list
   stash@{0}: On feature/member2-list-utils: member2: list utils 작성 중
   $ git status --short
   (출력 없음)
   ```

2. 팀원1 브랜치로 옮겨 테스트와 버그를 직접 확인했다.

   ```text
   $ git fetch origin
    * [new branch]      feature/member1-string-utils -> origin/feature/member1-string-utils
   $ git switch feature/member1-string-utils
   branch 'feature/member1-string-utils' set up to track 'origin/feature/member1-string-utils'.
   Switched to a new branch 'feature/member1-string-utils'
   $ python3 -c "from src.utils.string_utils import truncate; print(truncate('hello', 2))"
   hell...
   ```
   - `max_len`(2)보다 긴 결과가 나와 PR #20에 Request changes로 리뷰했고, 팀원1이 ValueError로 고친 뒤 Approve했다.

3. 작업을 꺼냈다(`git stash pop`).

   ```text
   $ git stash pop
   Untracked files:
           src/utils/list_utils.py
   Dropped refs/stash@{0} (78f0ef78d6f36461373402e9eb563d135a56ebc9)
   $ git status --short
   ?? src/utils/list_utils.py
   ```

4. 실수: 내 브랜치로 돌아가기 전에 팀원1 브랜치에서 pop했다(`git status`에 `behind 1 ... can be fast-forwarded`가 보여 알아챘다). 커밋 전의 새 파일이라 브랜치를 옮기면 그대로 따라오므로 전환만 했다.

   ```text
   $ git switch feature/member2-list-utils
   Switched to branch 'feature/member2-list-utils'
   $ git status --short
   ?? src/utils/list_utils.py
   ```

### 결과
- 작업 트리를 비운 상태로 팀원1 브랜치에서 리뷰를 마쳤고, 돌아와서 `list_utils.py`를 그대로 복원했다.
- 팀원1 브랜치에는 아무것도 커밋되지 않았다.

### 왜 이 방법을 선택했는가(Why)
- 미완성 코드를 "wip" 같은 커밋으로 남기면 커밋 규칙 위반이고 히스토리가 지저분해진다.
- stash는 커밋 없이 작업을 잠시 치워 두고, 끝나면 그대로 되돌릴 수 있다.

### 주의할 점
- 새로 만든(untracked) 파일은 `-u`를 붙여야 함께 보관된다.
- `git stash pop`은 **지금 있는 브랜치**에 꺼낸다. pop 전에 `git branch --show-current`로 위치를 확인한다.
- stash는 내 컴퓨터에만 있고 push되지 않는다. pop 중 충돌이 나면 stash가 지워지지 않으므로 해결 후 `git stash drop`을 실행한다.

### 관련 PR
- 리뷰한 PR: #20 (팀원1 T6) / 기록 PR: T7 `feature/member2-list-utils`

---

## 시나리오 4: `git stash` / `git stash pop` (작업 보관 후 전환)

(팀원2 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)
