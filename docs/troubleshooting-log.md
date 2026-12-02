# Troubleshooting Log

> 명령과 출력은 `scripts/demo_troubleshooting.sh` 리허설에서 실제로 나온 값이다.
> 팀 실습 후 `TODO`(PR 링크, 해시)를 실제 값으로 바꾼다. 재현: `scripts/demo_troubleshooting.sh`
>
> 고정 항목(모든 시나리오 공통): **참여자 → 상황(브랜치·파일·push 여부) → 명령/절차(실제 출력 포함) → 결과(+주의점) → 선택 이유(Why) → 관련 PR**

| 시나리오 | 수행·기록 | 역할 |
| --- | --- | --- |
| amend | kim | 수행·기록 / 검토 lee |
| reset --soft | lee | 수행·기록 / 검토 park |
| revert | choi | 수행·기록 / 검토 kim |
| stash | park | 수행·기록 / 검토 choi |

---

## 시나리오 1: `git commit --amend` — 최근 커밋 메시지 수정

### 참여자
- kim(수행·기록), lee(검토)

### 상황
- `feature/kim-math-utils`에서 오타 메시지로 커밋: `feat: add clmap`. 아직 push 전.

### 시도한 명령/절차
```bash
git log --oneline -1      # 2c69dc1 feat: add clmap
git commit --amend -m "feat: add clamp function to math utils"
git log --oneline -1      # 7acd00a feat: add clamp function to math utils
```

### 결과
- 메시지가 고쳐졌고 해시가 바뀌었다(`2c69dc1` → `7acd00a`). 기존 커밋을 새 커밋으로 **교체**한 것.
- 주의: 이미 push한 커밋을 amend하면 원격과 히스토리가 달라져 강제 푸시가 필요하다 → push 전에만 사용.

### 왜 이 방법을 선택했는가(Why)
- push 전 마지막 커밋 하나의 메시지만 틀렸으므로, 커밋을 하나 더 만드는 것보다 교체가 깔끔하다.

관련 PR: TODO

---

## 시나리오 2: `git reset --soft HEAD~1` — 로컬 커밋 취소 + 변경 유지

### 참여자
- lee(수행·기록), park(검토)

### 상황
- `feature/lee-string-utils`에서 관련 없는 두 변경(slugify 추가, README 오타 수정)을 한 커밋에 넣었다. push 전.

### 시도한 명령/절차
```bash
git reset --soft HEAD~1
git status --short
# M  README.md
# A  string_utils.py           ← 변경이 staged 상태로 그대로 남음
git restore --staged README.md
git commit -m "feat: add slugify to string utils"
git commit -am "docs: fix typo in readme"
```

### 결과
- 커밋 1개가 목적별 커밋 2개로 나뉘었다. 파일 내용은 하나도 잃지 않았다.
- 주의: `--hard`는 변경까지 지운다. 실수했다면 `git reflog`로 이전 해시를 찾아 복구.

### 왜 이 방법을 선택했는가(Why)
- `--soft`는 브랜치 포인터만 한 칸 뒤로 옮기고 변경은 staged로 둔다 → 다시 나눠 커밋하기에 가장 안전.
- push 전이라 히스토리를 바꿔도 다른 팀원에게 영향이 없다.

관련 PR: TODO

---

## 시나리오 3: `git revert` — 원격에 push된 커밋 취소

### 참여자
- choi(수행·기록), kim(검토)

### 상황
- 날짜 형식을 일-월 순으로 바꾼 커밋 `feat: change date format to day first`가 이미 `main`에 병합·push되었다. 팀원들이 pull한 뒤라 히스토리를 지울 수 없다.

### 시도한 명령/절차
```bash
git switch main && git pull
git switch -c feature/choi-revert-date-format
git revert --no-edit <잘못된-커밋-해시>      # 병합 커밋이면: git revert -m 1 <머지-해시>
git push -u origin feature/choi-revert-date-format
# PR 생성(Closes #11) → 리뷰 승인 → 병합
git log --oneline -3
# 9bce228 Revert "feat: change date format to day first"
# e7f3f92 feat: change date format to day first
```

### 결과
- 변경을 반대로 적용한 **새 커밋**이 생겼고, 원래 커밋도 히스토리에 남았다.
- `main`이 보호되어 있으므로 revert 커밋도 브랜치 → PR → 승인을 거쳤다.
- 주의: 되돌린 변경을 나중에 다시 넣으려면 revert 커밋을 다시 revert해야 한다. 병합 커밋은 `-m 1`로 기준 부모를 지정한다.

### 왜 이 방법을 선택했는가(Why)
- `reset`은 커밋을 히스토리에서 지우므로 강제 푸시가 필요하고, 이미 pull한 팀원의 저장소와 어긋난다.
- `revert`는 히스토리를 보존한 채 취소하므로 공유 브랜치에서 안전하다.

관련 PR: TODO

---

## 시나리오 4: `git stash` / `git stash pop` — 작업 보관 후 전환

### 참여자
- park(수행·기록), choi(검토)

### 상황
- `feature/park-list-utils`에서 `chunk` 작성 중, 다른 브랜치의 리뷰 요청을 급히 확인해야 했다. 미완성이라 커밋하기 애매했다.

### 시도한 명령/절차
```bash
git stash push -m "park: chunk 작성 중"
git stash list            # stash@{0}: On feature/park-list-utils: park: chunk 작성 중
git status --short        # (비어 있음)
git switch feature/lee-string-utils    # 리뷰 확인
git switch feature/park-list-utils
git stash pop             # 작업 복원, stash 목록에서 제거
```

### 결과
- 작업 트리를 깨끗하게 비운 뒤 브랜치를 전환했고, 돌아와서 작업을 그대로 복원했다.
- 주의: 새로 만든(untracked) 파일은 `git add` 하거나 `git stash -u`를 써야 함께 보관된다. pop 중 충돌이 나면 stash가 지워지지 않으므로 해결 후 `git stash drop`.

### 왜 이 방법을 선택했는가(Why)
- 미완성 코드를 "wip" 커밋으로 남기면 커밋 규칙 위반이고 히스토리가 지저분해진다.

관련 PR: TODO
