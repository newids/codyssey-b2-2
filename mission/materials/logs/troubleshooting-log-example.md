# 작성 예시: Troubleshooting Log

> `scripts/rehearse_mission.sh` 예행연습에서 나온 명령과 출력으로 쓴 예시다.
> 실제 기록은 `docs/troubleshooting-log.md`에 쓴다. 해시, PR 링크, 출력은 실습에서 나온 값으로 바꾼다.

---

## 시나리오 1: `git commit --amend` (최근 커밋 메시지 수정)

### 참여자
- 팀장(수행·기록), 팀원1(검토: 문서의 명령으로 재현되는지 확인)

### 상황
- `feature/leader-team-setup`에서 오타가 든 메시지로 커밋했다: `chore: set team githb ids`. 아직 push 전이다.

### 시도한 명령/절차
```bash
git log --oneline -1      # b33d074 chore: set team githb ids
git commit --amend -m "chore: set team github ids"
git log --oneline -1      # 794d9ae chore: set team github ids
```

### 결과
- 메시지가 고쳐졌고 해시가 바뀌었다(`b33d074` → `794d9ae`). 기존 커밋을 새 커밋으로 **교체**한 것이다.
- 주의: 이미 push한 커밋을 amend하면 원격과 히스토리가 달라져 강제 푸시가 필요하다. push 전에만 쓴다.

### 왜 이 방법을 선택했는가(Why)
- push 전 마지막 커밋 하나의 메시지만 틀렸으므로, 커밋을 하나 더 만드는 것보다 교체가 깔끔하다.

관련 PR: #14(링크)

---

## 시나리오 2: `git reset --soft HEAD~1` (로컬 커밋 취소 + 변경 유지)

### 참여자
- 팀원1(수행·기록), 팀원2(검토)

### 상황
- `feature/member1-string-utils`에서 `git add .`으로 커밋하다가 메모 파일 `notes.txt`까지 커밋에 넣었다. 아직 push 전이다.

### 시도한 명령/절차
```bash
git reset --soft HEAD~1
git status --short
# A  notes.txt
# A  src/utils/string_utils.py
# A  tests/test_string_utils.py        ← 변경이 staged 상태로 그대로 남음
git restore --staged notes.txt && rm notes.txt
git commit -m "feat: add slugify and truncate to string utils"
git show --stat --oneline HEAD         # 파일 2개만 들어 있음
```

### 결과
- 커밋이 취소되고 변경은 모두 남았다. 메모 파일만 빼고 다시 커밋했다.
- 주의: `--hard`는 변경까지 지운다. 실수했다면 `git reflog`로 이전 해시를 찾아 복구한다.

### 왜 이 방법을 선택했는가(Why)
- `--soft`는 브랜치 포인터만 한 칸 뒤로 옮기고 변경은 staged로 둔다. 커밋을 다시 구성하기에 가장 안전하다.
- push 전이라 히스토리를 바꿔도 다른 팀원에게 영향이 없다. push한 뒤였다면 파일을 지우는 새 커밋을 올렸을 것이다.

관련 PR: #19(링크)

---

## 시나리오 3: `git revert` (원격에 push된 커밋 취소)

### 참여자
- 팀원2(수행·기록), 팀장(검토)

### 상황
- 일/월/연 형식 함수를 넣은 커밋 `2b322aa feat: add day first format function to date utils`가 PR #23으로 `main`에 병합되었다. 팀 규칙은 ISO 형식만 쓰는 것이다. 팀원들이 이미 pull한 뒤라 히스토리를 지울 수 없다.

### 시도한 명령/절차
```bash
git switch main && git pull origin main
git switch -c feature/member2-revert-day-first-format
git revert 2b322aa
git log --oneline -3
# 6730fcb Revert "feat: add day first format function to date utils"
# 9665545 Merge pull request #23 from team/feature/member2-date-utils
# 133ecaa Merge pull request #22 from team/feature/member1-string-utils-snake-case
grep -c format_day_first src/toolkit/date_utils.py     # 0
python3 -m unittest discover -s tests -t .             # OK
git push -u origin HEAD      # PR 생성 → 팀장 승인 → 병합
```

### 결과
- 변경을 반대로 적용한 **새 커밋**이 생겼고, 원래 커밋도 히스토리에 남았다.
- `main`이 보호되어 있으므로 revert 커밋도 브랜치 → PR → 승인을 거쳤다.
- 주의: 되돌린 변경을 나중에 다시 넣으려면 revert 커밋을 다시 revert해야 한다. 병합 커밋 전체를 되돌릴 때는 `git revert -m 1 <병합 커밋 해시>`로 기준 부모를 지정한다.

### 왜 이 방법을 선택했는가(Why)
- `reset`은 커밋을 히스토리에서 지우므로 강제 푸시가 필요하고, 이미 pull한 팀원의 저장소와 어긋난다. `main`은 강제 푸시가 막혀 있기도 하다.
- `revert`는 히스토리를 보존한 채 취소하므로 공유 브랜치에서 안전하다.

관련 PR: #24(링크)

---

## 시나리오 4: `git stash` / `git stash pop` (작업 보관 후 전환)

### 참여자
- 팀원2(수행·기록), 팀장(검토)

### 상황
- `feature/member2-list-utils`에서 `list_utils.py`만 만들고 테스트는 아직 넣지 않았는데, 팀원1의 PR 리뷰 요청을 먼저 확인해야 했다. 미완성이라 커밋하기 애매했다.

### 시도한 명령/절차
```bash
git status --short        # ?? src/utils/list_utils.py
git stash push -u -m "member2: list utils 작성 중"
git stash list            # stash@{0}: On feature/member2-list-utils: member2: list utils 작성 중
git status --short        # (비어 있음)
git fetch origin && git switch feature/member1-string-utils    # 리뷰할 브랜치 확인
git switch feature/member2-list-utils
git stash pop             # 작업 복원, stash 목록에서 제거
git status --short        # ?? src/utils/list_utils.py
```

### 결과
- 작업 트리를 비운 뒤 브랜치를 전환했고, 돌아와서 작업을 그대로 복원했다.
- 주의: 새로 만든(untracked) 파일은 `-u`를 붙여야 함께 보관된다. pop 중 충돌이 나면 stash가 지워지지 않으므로 해결 후 `git stash drop`을 실행한다.

### 왜 이 방법을 선택했는가(Why)
- 미완성 코드를 "wip" 커밋으로 남기면 커밋 규칙 위반이고 히스토리가 지저분해진다.

관련 PR: #20(링크)
