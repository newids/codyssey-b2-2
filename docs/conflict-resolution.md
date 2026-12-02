# Conflict Resolution Log

> 아래 마커와 절차는 `scripts/demo_conflict.sh` 리허설에서 실제로 나온 출력이다.
> 팀 실습 후 `TODO` 항목(PR 링크, 커밋 해시)을 실제 값으로 바꾼다. 마커가 달라졌으면 실제 마커로 교체한다.
> 재현: `scripts/demo_conflict.sh` (임시 폴더에서 실행, 팀 저장소에 영향 없음)

## 해결할 때의 의사결정 기준 (두 기록 공통)

1. 양쪽 의도를 먼저 확인한다 — 마커만 보고 고르지 않고 상대 작성자에게 묻는다.
2. 의도가 양립하면 둘 다 반영(keep both), 배타적이면 팀 규칙·이슈의 완료 조건에 맞는 쪽을 고른다.
3. 충돌 표시가 없는 파일까지 확인한다 — 옛 이름·경로를 `grep`으로 찾고 테스트를 돌린다.
4. 해결은 merge 커밋으로 남기고(강제 푸시 없음), 리뷰어가 결과를 승인한다.

---

## 충돌 기록 #1 — 같은 hunk를 서로 다르게 수정 (비자명 조건 ①)

### 참여자
- 작성자(해결): park — PR TODO(#4 `feature/park-contributing-pr-review`)
- 상대: lee — PR TODO(#3 `feature/lee-contributing-branch-commit`)

### 상황(What happened)
- 두 사람이 같은 시점의 `main`에서 브랜치를 만들고 `docs/CONTRIBUTING.md`의 "브랜치 네이밍 규칙" 같은 줄을 각자 고쳤다.
  - lee: `feature/<name>-<topic> (소문자, 하이픈)` — 이름을 넣자
  - park: `feature/<topic>-<issue번호>` — 이슈 번호를 넣자
- lee PR이 먼저 병합된 뒤, park이 자기 브랜치에 `main`을 merge하자 충돌.

### 충돌 내용(Conflict markers)
```txt
## 브랜치 네이밍 규칙
<<<<<<< HEAD
- 형식: feature/<topic>-<issue번호>
=======
- 형식: feature/<name>-<topic> (소문자, 하이픈)
>>>>>>> main
```
- `<<<<<<< HEAD` ~ `=======`: 지금 내 브랜치(park)의 내용
- `=======` ~ `>>>>>>> main`: 병합해 들어오는 쪽(lee, main)의 내용

### 해결 과정(How)
- 전략: **keep both** — 두 규칙이 서로 배타적이지 않아 하나로 합침. 팀 채널에서 lee와 합의.
- 최종 규칙은 팀 회의에서 `feature/<이름>-<주제>`로 단순화(이슈 번호는 PR 본문 `Closes #`로 추적).
```bash
git switch feature/park-contributing-pr-review
git fetch origin && git merge origin/main     # CONFLICT (content)
# 마커 정리 → 합친 규칙 작성
grep -c '<<<<<<<' docs/CONTRIBUTING.md          # 0 확인
git add docs/CONTRIBUTING.md
git commit -m "docs: resolve branch rule conflict by combining name and issue rules"
git push
```

### 결과(Outcome)
- 병합 커밋: TODO(해시) / PR: TODO(링크). 리뷰어 choi 승인 후 병합.

### 배운 점(Learnings)
- 같은 문서 섹션을 동시에 고치면 거의 확실히 충돌한다 → 섹션 담당을 나누거나, 먼저 병합될 PR을 정해 둔다.
- 해결 전에 마커를 복사해 두지 않으면 기록할 내용이 사라진다.

---

## 충돌 기록 #2 — 폴더 이름 변경 vs 내용 수정 (비자명 조건 ②)

### 참여자
- 작성자(해결): lee — PR TODO(#10 `feature/lee-string-utils-slugify`)
- 상대: kim — PR TODO(#9 `feature/kim-rename-utils-package`)

### 상황(What happened)
- kim: `git mv src/utils src/toolkit` 후 테스트 import를 `src.toolkit`으로 수정.
- lee: 같은 시점에 `src/utils/string_utils.py`에 함수를 추가하고 테스트 import에 새 함수를 추가.
- kim PR이 먼저 병합된 뒤, lee가 `main`을 merge.

### 충돌 내용(Conflict markers)
```txt
$ git status --short
R  src/utils/string_utils.py -> src/toolkit/string_utils.py
UU tests/test_string_utils.py

<<<<<<< HEAD
from src.utils.string_utils import slugify, snake_case
=======
from src.toolkit.string_utils import slugify
>>>>>>> main
```
- `string_utils.py`: Git이 이름 변경을 감지해 lee의 수정을 **새 경로로 자동 이동**(충돌 아님).
- 테스트 import 줄: 경로(kim)와 함수 목록(lee)을 같은 줄에서 바꿔 충돌.
- 위험: 자동 병합된 파일만 보고 넘어가면, 옛 경로 `src.utils`를 import하는 코드가 남아 테스트가 깨진다.

### 해결 과정(How)
- 전략: **둘 다 반영** — 새 경로(`src.toolkit`) + 새 함수(`snake_case`).
```bash
git merge origin/main
# tests/test_string_utils.py → from src.toolkit.string_utils import slugify, snake_case
grep -rn "src.utils" src tests                # 옛 경로 잔존 여부 확인 → 없음
python3 -m unittest discover -s tests -t .    # 통과 확인
git add tests/test_string_utils.py
git commit -m "fix: resolve rename conflict by importing snake_case from toolkit"
```

### 결과(Outcome)
- 병합 커밋: TODO(해시) / PR: TODO(링크). 리뷰어 park 승인 후 병합.

### 배운 점(Learnings)
- 이름 변경 PR은 팀 채널에 먼저 공지하고, 병합 직후 모든 진행 중 브랜치가 `main`을 merge 받는다.
- 충돌 표시가 없는 파일도 `grep`과 테스트로 옛 경로 참조를 확인한다.
