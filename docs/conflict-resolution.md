# Conflict Resolution Log

> 작성 방법: 충돌을 해결한 사람이 해결한 PR 안에서 자기 기록을 채운다. 마커는 실제로 나온 것을 붙인다.
> 작성 예시: [mission/materials/logs/conflict-resolution-example.md](../mission/materials/logs/conflict-resolution-example.md)

## 해결할 때의 의사결정 기준 (두 기록 공통)

1. 양쪽 의도를 먼저 확인한다. 마커만 보고 고르지 않고 상대 작성자에게 묻는다.
2. 의도가 양립하면 둘 다 반영(keep both), 배타적이면 팀 규칙·이슈의 완료 조건에 맞는 쪽을 고른다.
3. 충돌 표시가 없는 파일까지 확인한다. 옛 이름·경로를 `grep`으로 찾고 테스트를 돌린다.
4. 해결은 merge 커밋으로 남기고(강제 푸시 없음), 리뷰어가 결과를 승인한다.

---

## 충돌 기록 #1: 같은 hunk를 서로 다르게 수정

### 참여자
- 작성자(해결·기록): 팀원2 (ellysuh22), PR #17 `feature/member2-contributing-pr-review`
- 상대(의도 설명·합의): 팀원1, PR #16 `feature/member1-contributing-branch-commit`
- 검토: 팀장(PR #17 리뷰어)

### 상황(What happened)
- T1 병합 직후 같은 `main`에서 브랜치를 만들고, 두 사람이 `docs/CONTRIBUTING.md` 2절의 "형식" 줄을 각자 고쳤다.
  - 팀원1: `feature/<이름>-<주제>` (누구 작업인지 보이게)
  - 팀원2: `feature/<주제>-<이슈번호>` (이슈와 이어지게)
- PR #15(팀장), #16(팀원1)이 먼저 병합된 뒤 PR #17에 "This branch has conflicts that must be resolved"가 떴다.
- 같은 파일의 1·3·6·7절은 서로 다른 부분이라 Git이 자동으로 병합했다.

### 충돌 내용(Conflict markers)
```txt
<<<<<<< HEAD
- 형식: `feature/<주제>-<이슈번호>` (이슈 번호로 PR과 이슈를 잇는다)
=======
- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈)
- 이름은 `leader`, `member1`, `member2` 중 하나를 사용한다.
  - 예: `feature/leader-math-utils`, `feature/member2-date-utils`
- 버그 수정도 `feature/`를 사용한다. 브랜치 종류를 늘리지 않는다.
>>>>>>> origin/main
```
- `<<<<<<< HEAD` ~ `=======`: 내 브랜치(팀원2)의 내용
- `=======` ~ `>>>>>>> origin/main`: 병합해 들어오는 main(팀원1의 변경)의 내용

### 해결 과정(How)
- 전략: **한쪽 형식 선택 + 다른 쪽 의도 반영(keep both)**. 팀원1에게 메시지로 합의안을 보내고 확인받았다.
- 이유: 이미 만든 브랜치가 모두 `feature/<이름>-<주제>` 형식이다. 이슈와 잇는 목적은 PR 본문의 `Closes #n`으로 채워지므로, 그 사실을 문장으로 더했다.
```bash
git fetch origin
git merge origin/main            # CONFLICT (content): Merge conflict in docs/CONTRIBUTING.md
git status --short               # UU docs/CONTRIBUTING.md
# 마커 3줄과 두 안을 지우고 2절 형식 줄을 다음으로 정리:
#   - 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈). 이슈 번호는 브랜치 이름에 넣지 않고 PR 본문의 `Closes #n`으로 잇는다.
git add docs/CONTRIBUTING.md
git commit                       # 병합 커밋 db50fc2 (부모: 730d439, ae69308)
git push                         # 일반 push, 강제 푸시 없음
```

### 결과(Outcome)
- 병합 커밋 `db50fc2`로 해결, 마커 0개 확인. PR #17의 충돌 경고가 사라지고 "Able to merge" 상태가 됐다.
- 팀원1의 형식 4줄은 그대로 두고 첫 줄에 이슈 연결 문장 1개만 추가했다.

### 배운 점(Learnings)
- 같은 문서의 같은 줄을 동시에 고치면 충돌한다. 담당 절이 아닌 곳을 고칠 때는 먼저 알린다.
- 해결 전에 마커를 저장해 두지 않으면 기록할 원문이 사라진다. `git diff > ../conflict-1.txt`처럼 저장소 밖에 먼저 남긴다.
- 병합 커밋 메시지는 기본값(`Merge remote-tracking branch ...`)을 그대로 두는 편이 히스토리에서 알아보기 쉽다. 이번에는 직접 적은 메시지(`docs: chaged ...`, 오타 포함)로 남았고, 이미 push한 커밋이라 강제 푸시 없이 그대로 두었다.

---

## 충돌 기록 #2: 폴더 이름 변경 vs 내용 수정

### 참여자
- 작성자(해결·기록): 팀원1, PR #22 `feature/member1-string-utils-snake-case`
- 상대(의도 설명): 팀장, PR #21 `feature/leader-rename-utils-package`
- 검토: 팀원2(리뷰어)

### 상황(What happened)
- 팀장: `git mv src/utils src/toolkit` 후 테스트와 README의 경로를 `src.toolkit`으로 고쳤다.
- 팀원1: 같은 시점의 `main`에서 `src/utils/string_utils.py`에 `snake_case`를 추가하고, 테스트의 import 줄에 `snake_case`를 넣었다.
- 팀장의 PR이 먼저 병합된 뒤, 팀원1이 `main`을 merge했다.

### 충돌 내용(Conflict markers)
```txt
$ git status --short
M  README.md
R  src/utils/__init__.py -> src/toolkit/__init__.py
R  src/utils/list_utils.py -> src/toolkit/list_utils.py
R  src/utils/math_utils.py -> src/toolkit/math_utils.py
R  src/utils/string_utils.py -> src/toolkit/string_utils.py
M  tests/test_list_utils.py
M  tests/test_math_utils.py
UU tests/test_string_utils.py

<<<<<<< HEAD
from src.utils.string_utils import slugify, snake_case, truncate
=======
from src.toolkit.string_utils import slugify, truncate
>>>>>>> origin/main
```
- `string_utils.py`: Git이 이름 변경을 감지해 팀원1의 수정(`snake_case` 추가)을 **새 경로로 옮겨 자동 병합**했다. 충돌 표시가 없다.
- 테스트의 import 줄: 경로(팀장)와 함수 목록(팀원1)을 같은 줄에서 바꿔 충돌했다.
- 위험: 어느 한쪽을 그대로 고르면 테스트가 깨진다. HEAD 쪽은 없어진 경로를 import하고, main 쪽은 `snake_case`를 import하지 않는다.

### 해결 과정(How)
- 전략: **keep both**. 새 경로(`src.toolkit`)와 새 함수(`snake_case`)를 한 줄에 합쳤다. 팀장에게 새 경로를 써야 함을 확인했다.
```bash
git fetch origin && git merge origin/main      # CONFLICT (content): Merge conflict in tests/test_string_utils.py
git status --short > ../conflict-2.txt && git diff >> ../conflict-2.txt
# tests/test_string_utils.py → from src.toolkit.string_utils import slugify, snake_case, truncate
grep -rn "src[./]utils" src tests README.md    # 옛 경로 참조 없음
python3 -m unittest discover -s tests -t .     # OK
git add tests/test_string_utils.py && git commit
git push
```

### 결과(Outcome)
- 병합 커밋: `5d6e7f8`(링크) / PR: #22(링크). 리뷰어 팀원2가 옛 경로 참조가 없는지 확인하고 승인한 뒤 병합했다.

### 배운 점(Learnings)
- 이름 변경 PR은 팀 채널에 먼저 알리고, 병합 직후 진행 중인 브랜치가 모두 `main`을 merge 받는다.
- 충돌 표시가 없는 파일도 `grep`과 테스트로 옛 경로 참조를 확인한다. Git이 자동으로 합쳤다고 해서 동작이 맞는 것은 아니다.
