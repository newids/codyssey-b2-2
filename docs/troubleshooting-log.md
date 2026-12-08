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

### 참여자
- 팀원2: ellysuh22 (수행·기록), 팀장(검토)

### 상황
- T10(PR #24)에서 일/월/연 형식 함수 `format_day_first`를 커밋 `35c474e`로 넣었다. 팀 규칙(날짜는 ISO 형식만)에 어긋난다.
- PR #24가 이미 `main`에 병합(`9a48cf7`)되었고 팀원들도 pull한 상태라, 기록을 지우는 `reset`은 쓸 수 없다.
- `main`은 보호되어 있어 직접 push할 수 없으므로 revert 커밋도 브랜치에서 만들어 PR로 넣는다.

### 시도한 명령/절차
1. 최신 `main`에서 새 브랜치를 만들고 되돌릴 커밋을 찾았다.

   ```text
   $ git switch main && git pull origin main
   $ git switch -c feature/member2-revert-day-first-format
   $ git log --oneline -4
   9a48cf7 Merge pull request #24 from newids/feature/member2-date-utils
   35c474e feat: add day first format function to date utils
   877755c feat: add days_between and is_weekend to date utils
   1145c9f Merge pull request #22 from newids/feature/member1-string-utils-snake-case
   ```
   - 되돌릴 대상은 병합 커밋 `9a48cf7`이 아니라 그 안의 일반 커밋 `35c474e`다. 병합 커밋 전체를 되돌려야 할 때만 `git revert -m 1 <병합 커밋>`을 쓴다.

2. 해당 커밋만 되돌리는 새 커밋을 만들었다.

   ```text
   $ git revert --no-edit 35c474e
   $ git log --oneline -3
   d06eb56 Revert "feat: add day first format function to date utils"
   9a48cf7 Merge pull request #24 from newids/feature/member2-date-utils
   35c474e feat: add day first format function to date utils
   ```

3. 함수가 사라졌는지, 테스트가 통과하는지 확인했다.

   ```text
   $ grep -c format_day_first src/toolkit/date_utils.py
   0
   $ python3 -m unittest discover -s tests -t .
   Ran 42 tests in 0.001s

   OK
   ```

### 결과
- 되돌린 커밋: `35c474e` → revert 커밋 `d06eb56`. `format_day_first` 함수와 테스트가 함께 빠졌고(테스트 43개 → 42개), 나머지 기능은 그대로다.
- 원래 커밋 `35c474e`는 히스토리에 그대로 남아 "언제 들어갔고 언제 취소됐는지"를 추적할 수 있다.

### 왜 이 방법을 선택했는가(Why)
- 이미 `main`에 병합되어 공유된 커밋을 `reset`으로 지우면 팀원들의 기록과 어긋나고 강제 푸시가 필요하다(팀 규칙상 금지).
- `revert`는 반대 내용의 새 커밋을 추가하므로 기록을 보존하면서 안전하게 취소할 수 있고, 일반 push와 PR로 넣을 수 있다.

### 주의할 점
- 공유된 커밋은 reset ❌, revert ✅.
- 병합 커밋 해시를 그냥 revert하면 "부모를 지정하라"는 오류가 난다. 일반 커밋을 고르거나 `-m 1`을 쓴다.
- 이 기록 PR에서 시나리오 4(stash) 내용이 시나리오 3 자리에 잘못 들어가 있던 것을 시나리오 4로 옮겼다.

### 관련 PR
- 되돌린 PR: #24 (T10) / revert PR: T11 `feature/member2-revert-day-first-format`

---

## 시나리오 4: `git stash` / `git stash pop` (작업 보관 후 전환)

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

