# B2-2 미션 수행 계획 및 가이드

`B2-2.md`(미션 원문)를 요구사항 단위로 분해하고, 팀이 그대로 따라 할 수 있는 순서로 정리한 문서다.
원문과 이 문서가 다르게 읽히면 원문이 우선한다.

- 저장소: `newids/codyssey-b2-2` (개인 저장소, Public → 원문의 **옵션 B**)
- 현재 상태: `main`에 `Initial commit` 1개, `README.md`만 있음. 보호 규칙·이슈·PR 없음.

---

## 0. 먼저 정해야 할 것 (킥오프 30분)

아래 5가지는 팀이 모여야 정할 수 있다. 괄호 안은 이 가이드가 가정한 기본값이다.

| # | 결정 사항 | 기본값(권장) | 이유 |
| --- | --- | --- | --- |
| 1 | 팀 인원과 영문 표기 | 4명, `kim` `lee` `park` `choi` | 브랜치 이름과 문서에 계속 쓰인다 |
| 2 | 저장소 형태 | 옵션 B (현재 저장소에 Collaborator 초대) | 이미 Public 개인 저장소가 있다 |
| 3 | 간단한 결과물 | (A) Python 유틸 함수 모음 | 과정이 Python이고, 충돌 실습 재료로 쓰기 좋다 |
| 4 | 병합 방식 | Create a merge commit | 원문 예시 그래프와 같은 모양이 나오고, 팀원별 커밋이 그대로 남는다 |
| 5 | 충돌 해결 방식 | feature 브랜치에 `main`을 merge | 강제 푸시가 필요 없다(제약 사항 "운영 안정성") |

> 저장소가 Private이면 무료 플랜에서 브랜치 보호 규칙이 적용되지 않는다. **Public을 유지한다.**

---

## 1. 요구사항 한눈에 보기

### 1.1 팀원 1명이 채워야 하는 최소 기준

| 항목 | 기준 | 원문 | 증빙 위치 |
| --- | --- | --- | --- |
| PR 생성 및 병합 | 2개 이상 | 4.5 | `SUBMISSION.md` PR 링크 |
| 코드 리뷰 작성 | 2개 이상 (남의 PR) | 4.5 | PR의 Review 기록 |
| 리뷰 반영 | 내 PR에서 1회 이상 | 4.5 | 리뷰 코멘트 → 수정 커밋 → 답글 |
| 트러블슈팅 기록 참여 | 시나리오 1개 이상, 이름·역할 표기 | 4.8 | `docs/troubleshooting-log.md` |
| 결과물 기여 커밋 | 1건 이상 | 4.10 | `src/` 커밋 |
| Issue 생성 | 작업마다 1개, PR과 연결 | 4.3 | `Closes #n` |

### 1.2 팀 전체가 채워야 하는 기준

| 항목 | 기준 | 원문 |
| --- | --- | --- |
| 브랜치 보호 | 직접 push 금지, PR 병합만, 승인 1명 | 4.1 |
| 폴더 구성 | `README.md`, `docs/`, `src/`, `team/` | 4.1 |
| GitHub Flow 선택 이유 | 3줄 이내 | 4.2 |
| 모든 PR | What/Why/How + `Closes #n` + 실질 코멘트 1개 + 상호작용 1회 | 4.5, 4.6 |
| 충돌 해결 | 2회 이상, 그중 1회는 비자명 충돌 | 4.7 |
| 트러블슈팅 | amend / reset --soft / revert / stash 4종 모두 | 4.8 |
| 문서 | `CONTRIBUTING.md`, `conflict-resolution.md`, `troubleshooting-log.md`, `SUBMISSION.md` | 2, 4.9 |
| 히스토리 증빙 | `git log --oneline --graph --all` 결과 | 2 |

### 1.3 놓치기 쉬운 지점

1. **리뷰 품질 기준은 "PR마다"다.** 팀원별 리뷰 2개를 채워도, 실질 코멘트가 없는 PR이 하나라도 있으면 4.6을 어긴다.
2. **본인 PR은 승인할 수 없다.** 3명 팀이면 리뷰어가 2명뿐이라 리뷰 배정표가 필요하다(3.3절).
3. **관리자는 보호 규칙을 우회할 수 있다.** 저장소 주인이 실수로 `main`에 push하지 않도록 우회 금지 옵션을 켠다(2.2절).
4. **`Closes #n`은 기본 브랜치로 가는 PR에서만 이슈를 닫는다.** 제목이 아니라 본문에 쓴다.
5. **스쿼시 병합을 쓰면 그래프가 한 줄이 된다.** 원문 예시와 달라지고 브랜치 흔적이 사라진다.
6. **`revert` 시나리오도 PR을 거쳐야 한다.** `main`이 보호되어 있으므로 되돌림 커밋도 브랜치에서 만들어 PR로 넣는다.
7. **충돌은 "기록"이 남아야 한다.** 해결 전에 충돌 마커를 복사해 두지 않으면 문서에 쓸 내용이 없다.
8. **문서도 분담이 요구된다.** `CONTRIBUTING.md`는 "팀원이 분담하여 작성"이라고 명시되어 있다(4.9).

---

## 2. 1단계: 저장소 준비 (저장소 주인, 1시간)

### 2.1 팀원 초대

Settings → Collaborators → Add people. 권한은 Write면 충분하다.

```bash
gh api -X PUT repos/newids/codyssey-b2-2/collaborators/<github-id> -f permission=push
```

### 2.2 `main` 브랜치 보호

Settings → Branches → Add branch ruleset(또는 classic rule), 대상 `main`.

| 설정 | 값 | 대응 요구사항 |
| --- | --- | --- |
| Require a pull request before merging | 켬 | PR 병합만 허용 |
| Required approvals | 1 | 최소 1명 승인 |
| Require conversation resolution before merging | 켬 | 리뷰 상호작용을 강제 |
| Do not allow bypassing the above settings | 켬 | 관리자도 직접 push 금지 |
| Allow force pushes / Allow deletions | 끔 | 히스토리 재작성 방지 |
| Require review from Code Owners | 보너스 수행 시 켬 | CODEOWNERS |

명령으로 하려면:

```bash
gh api -X PUT repos/newids/codyssey-b2-2/branches/main/protection --input - <<'EOF'
{
  "required_status_checks": null,
  "enforce_admins": true,
  "required_pull_request_reviews": { "required_approving_review_count": 1 },
  "restrictions": null,
  "required_conversation_resolution": true,
  "allow_force_pushes": false,
  "allow_deletions": false
}
EOF
```

설정 후 **보호가 실제로 동작하는지 확인하고 화면을 캡처해 둔다**(증빙용).

```bash
git commit --allow-empty -m "test: verify main branch protection" && git push origin main
# 거부(remote rejected)되어야 정상. 확인 후 로컬 커밋은 버린다.
git reset --hard origin/main
```

### 2.3 병합 방식 고정

Settings → General → Pull Requests에서 **Allow merge commits만 켜고** squash, rebase는 끈다.
"Automatically delete head branches"는 켠다.

### 2.4 뼈대는 첫 번째 PR로 넣는다

보호 규칙을 먼저 걸었으므로 뼈대도 PR로 들어간다. 이것이 저장소 주인의 PR 1개가 된다.

```text
.
├── README.md
├── SUBMISSION.md
├── .github/
│   ├── pull_request_template.md
│   ├── ISSUE_TEMPLATE/task.md
│   └── CODEOWNERS            (보너스)
├── docs/
│   ├── CONTRIBUTING.md
│   ├── conflict-resolution.md
│   └── troubleshooting-log.md
├── src/
│   └── utils/__init__.py
├── tests/
└── team/
```

`.github/pull_request_template.md`를 넣어 두면 What/Why/How와 `Closes #`가 모든 PR에 자동으로 들어간다.

```markdown
## 연결 이슈
- Closes #

## 변경 사항(What)
-

## 변경 이유(Why)
-

## 테스트/검증(How)
- [ ] 로컬 실행/간단 테스트
- [ ] 충돌 가능성 체크(필요 시)
```

`B2-2.md`와 이 가이드를 저장소에 올릴지는 팀이 정한다. 올린다면 `docs/` 아래가 아니라 루트에 두어 제출 문서와 섞이지 않게 한다.

---

## 3. 2단계: 규칙과 작업 배분

### 3.1 팀 규칙 초안 (`docs/CONTRIBUTING.md`에 들어갈 내용)

| 규칙 | 초안 |
| --- | --- |
| 브랜치 이름 | `feature/<이름>-<주제>` 예: `feature/kim-math-utils`. 소문자, 하이픈 |
| 커밋 메시지 | `<type>: <무엇을 어떻게>` 예: `feat: add clamp function to math utils` |
| type | `feat` `fix` `docs` `refactor` `test` `chore` |
| 금지 | `update`, `fix`, `temp`, `wip`, `final`, `bug fix`, `edit file`처럼 대상이 없는 메시지 |
| PR | 본문에 What/Why/How와 `Closes #n`. 승인 1명 이상, 대화 모두 resolve 후 작성자가 병합 |
| 리뷰 | 파일·라인을 짚은 코멘트 1개 이상. "LGTM"만 남기고 승인하지 않는다 |
| 충돌 | 발견한 사람이 팀 채널에 공유 → 두 작성자가 함께 해결 → PR 작성자가 `conflict-resolution.md`에 기록 |

GitHub Flow 선택 이유(3줄 이내, 그대로 써도 된다):

```text
1. 브랜치가 main과 feature/* 두 종류뿐이라 3~5명 팀이 바로 익힐 수 있다.
2. 모든 변경이 PR을 거치므로 리뷰와 이슈 추적이 한곳에 남는다.
3. 릴리스 주기가 없는 학습용 저장소에 develop/release 브랜치는 과하다.
```

### 3.2 PR 배분 (4명 기준, 총 12개)

팀원마다 **결과물 PR 1개 + 문서 PR 1개**를 기본으로 하고, 충돌·트러블슈팅 실습을 그 위에 얹는다.

| 순서 | 담당 | 브랜치 | 내용 | 얹는 실습 |
| --- | --- | --- | --- | --- |
| 1 | kim | `feature/kim-project-skeleton` | 폴더 뼈대, 템플릿 | |
| 2 | lee | `feature/lee-contributing-branch-commit` | CONTRIBUTING: 브랜치·커밋 규칙, GitHub Flow 이유 | |
| 3 | park | `feature/park-contributing-pr-review` | CONTRIBUTING: PR·리뷰 규칙 | **충돌 #1**(2번과 같은 파일) |
| 4 | choi | `feature/choi-contributing-conflict-flow` | CONTRIBUTING: 충돌 대응 흐름 | |
| 5 | kim | `feature/kim-math-utils` | `src/utils/math_utils.py` | amend |
| 6 | lee | `feature/lee-string-utils` | `src/utils/string_utils.py` | reset --soft |
| 7 | park | `feature/park-list-utils` | `src/utils/list_utils.py` | stash |
| 8 | choi | `feature/choi-date-utils` | `src/utils/date_utils.py` | |
| 9 | kim | `feature/kim-rename-utils-package` | `src/utils/` → `src/toolkit/` 이름 변경 | **충돌 #2**(비자명) |
| 10 | lee | `feature/lee-string-utils-slugify` | `string_utils.py`에 함수 추가 | 충돌 #2의 상대 |
| 11 | choi | `feature/choi-revert-date-format` | 잘못 병합된 변경 되돌리기 | revert |
| 12 | park | `feature/park-submission-index` | `SUBMISSION.md`, git log 증빙 | |

3명 팀이면 8번과 4번을 다른 사람에게 합치고, 5명 팀이면 유틸 PR과 README 정리 PR을 하나씩 추가한다.

충돌·트러블슈팅 기록(`docs/conflict-resolution.md`, `docs/troubleshooting-log.md`)은 **실습이 일어난 PR 안에서 같이 수정**한다. 따로 문서 PR을 만들면 그 PR끼리 또 충돌한다.

### 3.3 리뷰 배정

순환 배정으로 모두가 리뷰 2개 이상을 받게 한다. PR `n`번의 리뷰어는 작성자 다음 사람이다.

| 작성자 | 리뷰어(1차) | 리뷰어(2차, 선택) |
| --- | --- | --- |
| kim | lee | park |
| lee | park | choi |
| park | choi | kim |
| choi | kim | lee |

작성자마다 PR이 3개이므로 리뷰어도 3개를 리뷰하게 되어 기준(2개)을 넘는다.

### 3.4 이슈 만들기

작업을 시작하기 전에 3.2 표의 12개를 모두 Issue로 만든다. 번호가 정해져야 브랜치와 PR 본문을 쓸 수 있다.

```bash
gh issue create --title "feat: add math utils (clamp, average)" \
  --body "## 할 일
- src/utils/math_utils.py 추가
- docstring에 사용 예시 작성

## 완료 조건
- tests/test_math_utils.py 통과" \
  --assignee @me --label enhancement
```

---

## 4. 3단계: 기본 작업 사이클 (모든 PR 공통)

```bash
# 1) 최신 main에서 브랜치 생성
git switch main && git pull origin main
git switch -c feature/kim-math-utils

# 2) 작업 후 커밋
git add src/utils/math_utils.py tests/test_math_utils.py
git commit -m "feat: add clamp and average to math utils"

# 3) 원격에 올리고 PR 생성
git push -u origin feature/kim-math-utils
gh pr create --base main --title "feat: add math utils" --reviewer <리뷰어-id>
#   본문은 템플릿이 열린다. "Closes #5"를 채운다.

# 4) 리뷰 반영
git commit -m "fix: raise ValueError when average receives empty list"
git push
#   리뷰 코멘트에 "abc1234에서 반영했습니다"라고 답글 → Resolve conversation

# 5) 승인 후 병합, 로컬 정리
gh pr merge --merge --delete-branch
git switch main && git pull origin main
```

### 4.1 리뷰어가 할 일

Files changed 탭에서 **라인에 직접** 코멘트를 달고, "Request changes" 또는 "Comment"로 제출한다. 수정이 올라오면 다시 보고 "Approve"한다.

실질 코멘트 예시:

| 유형 | 예시 |
| --- | --- |
| 질문 | "`math_utils.py` 12행: 빈 리스트가 들어오면 ZeroDivisionError가 납니다. 의도한 동작인가요?" |
| 대안 제안 | "`sum(xs) / len(xs)` 대신 `statistics.fmean`을 쓰면 부동소수 오차가 줄어듭니다." |
| 리스크 지적 | "`clamp`에서 `lo > hi`일 때 검증이 없어 조용히 틀린 값을 돌려줍니다." |
| 개선 제안 | "docstring 예시에 음수 케이스를 하나 더 넣으면 경계 동작이 분명해집니다." |

### 4.2 리뷰 반영 증빙 3종

각자 본인 PR 하나에서 아래 세 가지가 모두 보이게 한다.

1. 리뷰어의 라인 코멘트
2. 그 코멘트를 반영한 **추가 커밋**(amend하지 않는다. 커밋이 남아야 증빙이 된다)
3. 작성자의 답글과 Resolve

반영하지 않기로 했다면 이유를 답글로 남긴다. 이것도 상호작용으로 인정된다.

### 4.3 유틸 함수 최소 형태

```python
def clamp(value: float, lo: float, hi: float) -> float:
    """value를 [lo, hi] 범위로 제한한다.

    >>> clamp(15, 0, 10)
    10
    >>> clamp(-3, 0, 10)
    0
    """
    if lo > hi:
        raise ValueError(f"lo({lo})가 hi({hi})보다 클 수 없습니다")
    return max(lo, min(value, hi))
```

docstring 예시가 "간단 사용 예시" 요건을 채운다. PR의 How 항목에는 아래 명령과 결과를 적는다.

```bash
python -m doctest -v src/utils/math_utils.py
python -m pytest tests/
```

---

## 5. 4단계: 충돌 해결 실습 (2회)

두 번 모두 같은 절차를 따른다. **마커를 지우기 전에 복사해 두는 것**이 핵심이다.

```bash
git switch feature/<내-브랜치>
git fetch origin
git merge origin/main              # CONFLICT 발생
git status                         # 충돌 파일 확인
git diff > /tmp/conflict-n.txt     # 마커가 든 상태를 저장 (문서에 붙일 재료)
# 파일을 열어 마커 3종을 정리하고 내용을 합친다
git add <파일>
git commit                         # 기본 메시지 "Merge remote-tracking branch ..."를 유지
git push
```

충돌 마커 읽는 법:

```text
<<<<<<< HEAD              ← 지금 내가 서 있는 브랜치(feature)의 내용
...
=======                   ← 경계선
...
>>>>>>> origin/main       ← 가져오려는 쪽(main)의 내용
```

### 5.1 충돌 #1: 같은 hunk를 서로 다르게 수정 (비자명 조건 ①)

- 재료: `docs/CONTRIBUTING.md`의 "PR 규칙" 아래 같은 줄
- lee(PR 2번)와 park(PR 3번)이 **같은 시점의 `main`에서** 브랜치를 만든다.
- 두 사람이 같은 줄을 각자 다르게 고친다.

```text
main        : - 병합 조건: (작성 예정)
lee 브랜치  : - 병합 조건: 리뷰어 1명 승인 후 작성자가 병합한다.
park 브랜치 : - 병합 조건: 승인 1명 + 모든 대화 resolve 후 병합한다.
```

- lee의 PR을 먼저 병합한다. park의 PR에 "This branch has conflicts"가 뜬다.
- park이 위 절차로 해결한다. 전략은 두 문장을 합치는 **keep both(재작성)**.

### 5.2 충돌 #2: 이름 변경 vs 내용 수정 (비자명 조건 ②)

- kim(PR 9번): `git mv src/utils src/toolkit`으로 패키지 이름을 바꾸고 import 경로를 고친다.
- lee(PR 10번): 같은 시점의 `main`에서 `src/utils/string_utils.py`에 `slugify`를 추가한다.
- kim의 PR을 먼저 병합한 뒤, lee가 `git merge origin/main`을 실행한다.

결과는 두 가지 중 하나다. 어느 쪽이든 기록할 가치가 있다.

| 결과 | 무슨 일이 일어나는가 | 기록할 내용 |
| --- | --- | --- |
| Git이 이름 변경을 추적함 | 충돌 없이 `slugify`가 `src/toolkit/string_utils.py`로 따라간다. 그러나 lee가 새로 쓴 테스트의 `from utils...` import는 그대로라 **테스트가 깨진다** | "충돌은 없었지만 병합 후 이슈 발생". 원문이 말한 "리베이스/머지 시 이슈 유발"에 해당 |
| 추적하지 못함 | `CONFLICT (modify/delete)` 또는 `(rename/delete)` | `git status` 출력, 어느 파일을 살렸는지 |

확실하게 충돌을 보고 싶으면 kim이 이름 변경과 함께 `string_utils.py` 내용도 절반 이상 고친다. 유사도가 50% 아래로 떨어지면 Git이 이름 변경으로 인식하지 못한다.

해결 후 `python -m pytest`가 통과하는지 확인하고, 그 출력을 문서에 붙인다.

### 5.3 기록

`docs/conflict-resolution.md`에 원문 템플릿 그대로 작성한다: 참여자 / 상황 / 충돌 내용(저장해 둔 마커) / 해결 과정(전략과 명령) / 결과(PR·커밋 링크) / 배운 점.

GitHub 웹의 "Resolve conflicts" 버튼은 쓰지 않는다. 명령과 마커 기록이 남지 않고, rename 충돌은 웹에서 해결할 수 없다.

---

## 6. 5단계: 트러블슈팅 실습 (4종)

4종 모두 **자기 feature 브랜치에서** 실습한다. 실습 전후로 `git log --oneline -3`을 찍어 문서에 붙이면 재현 가능한 기록이 된다.

### 6.1 `git commit --amend`: 최근 커밋 메시지 수정

```bash
git commit -m "feat: add clmap function"        # 오타
git log --oneline -1                             # 수정 전 해시 기록
git commit --amend -m "feat: add clamp function to math utils"
git log --oneline -1                             # 해시가 바뀐 것을 확인
```

- 주의: **push하기 전에만** 쓴다. amend는 새 커밋을 만들기 때문에 이미 올린 커밋에 쓰면 강제 푸시가 필요해진다.

### 6.2 `git reset --soft HEAD~1`: 커밋 취소, 변경 유지

```bash
# 상황: 관련 없는 두 변경을 한 커밋에 넣어 버림
git commit -am "feat: add reverse_words and fix README typo"
git reset --soft HEAD~1
git status                       # 변경이 staged 상태로 남아 있음
git restore --staged README.md
git commit -m "feat: add reverse_words to string utils"
git add README.md && git commit -m "docs: fix typo in README usage section"
```

- 주의: 로컬 커밋에만 쓴다. `--soft`(staged 유지), `--mixed`(작업 폴더에만 유지), `--hard`(변경 삭제)의 차이를 문서에 한 줄로 적는다.

### 6.3 `git revert`: 원격에 push된 커밋 취소

`main`에 이미 병합된 잘못된 변경을 되돌린다. 실습용으로 8번 PR(date utils)에 일부러 잘못된 날짜 포맷을 넣어 둔다.

```bash
git switch main && git pull origin main
git switch -c feature/choi-revert-date-format
git log --oneline -5                       # 되돌릴 커밋 해시 확인
git revert <잘못된-커밋-해시>              # 일반 커밋
# 병합 커밋 전체를 되돌릴 때: git revert -m 1 <머지-커밋-해시>
git push -u origin feature/choi-revert-date-format
gh pr create --title "revert: restore ISO date format in date utils"
```

- 왜 reset이 아닌가: 팀원들이 이미 받아 간 히스토리를 지우면 모두의 로컬이 어긋난다. revert는 "취소하는 새 커밋"을 더할 뿐이라 히스토리가 보존된다. 게다가 `main`은 강제 푸시가 막혀 있다.

### 6.4 `git stash` / `git stash pop`: 작업 보관 후 전환

```bash
# 상황: list_utils 작업 중인데 급한 리뷰 요청이 옴
git status                                  # 커밋하지 않은 변경 있음
git stash push -u -m "wip: chunk function half done"
git switch main && git pull origin main
gh pr checkout <리뷰할-PR-번호>             # 리뷰 수행
git switch feature/park-list-utils
git stash list
git stash pop
```

- 주의: `-u`가 없으면 새로 만든 파일은 보관되지 않는다. `pop`에서 충돌이 나면 stash가 지워지지 않으므로 해결 후 `git stash drop`을 직접 실행한다.

### 6.5 기록과 참여 배분

`docs/troubleshooting-log.md`에 원문 템플릿대로 쓴다: 참여자 / 상황 / 시도한 명령 / 결과와 주의점 / 왜 이 방법을 선택했는가.

| 시나리오 | 수행(명령 실행) | 기록·검증(문서 작성, 재현 확인) |
| --- | --- | --- |
| amend | kim | lee |
| reset --soft | lee | park |
| stash | park | choi |
| revert | choi | kim |

참여자 항목에 `kim(수행), lee(기록·재현 검증)`처럼 역할까지 적는다. 원문이 "이름/역할이 문서에 드러나야 함"을 요구한다.

---

## 7. 6단계: 보너스 (선택)

### 7.1 `git rebase -i`로 히스토리 정리

**PR을 열기 전, push하지 않은 개인 브랜치에서** 한다. 그러면 강제 푸시가 필요 없다.

```bash
git log --oneline main..HEAD > /tmp/before.txt
git rebase -i main
#  pick   a1b2c3d feat: add chunk function
#  squash d4e5f6a fix: handle size zero in chunk
#  reword 9f8e7d6 test: add chunk tests
git log --oneline main..HEAD > /tmp/after.txt
```

전/후 로그를 `docs/troubleshooting-log.md` 끝이나 `docs/history-cleanup.md`에 나란히 붙인다.
이미 push한 브랜치라면 팀에 알린 뒤 `git push --force-with-lease`를 쓴다(`--force`는 쓰지 않는다).

### 7.2 CODEOWNERS

```text
# .github/CODEOWNERS
/docs/                    @lee-id @park-id
/src/toolkit/math_utils.py    @kim-id
/src/toolkit/string_utils.py  @lee-id
/.github/                 @kim-id
```

보호 규칙에서 "Require review from Code Owners"를 켜면 해당 파일을 고친 PR에 책임자가 자동으로 리뷰어로 지정된다. 본인이 유일한 책임자인 파일을 본인이 고치면 승인해 줄 사람이 없으므로, 경로마다 2명 이상을 적는다.

---

## 8. 7단계: 제출 준비

### 8.1 히스토리 증빙

```bash
git switch main && git pull origin main && git fetch --all --prune
git log --oneline --graph --all > docs/git-log.txt
```

이 파일과 `SUBMISSION.md`를 마지막 PR(12번)로 넣는다. 그 PR 자체는 로그에 빠지므로, 병합 후 스크린샷을 한 장 찍어 두면 충분하다.

### 8.2 `SUBMISSION.md` 채우기

원문 예시 구조에 Issue 링크와 증빙 링크를 더한다.

```markdown
## Member PRs
- kim
  - Issue/PR: #1 → PR #13, #5 → PR #17, #9 → PR #21
  - 리뷰한 PR: #16, #20, #23
  - 리뷰 반영: PR #17 (코멘트 링크 → 반영 커밋 링크)
  - 트러블슈팅: amend(수행), revert(기록)

## Evidence
- 충돌 #1: PR #15, 충돌 #2: PR #22
- 브랜치 보호 설정 스크린샷: docs/images/branch-protection.png
- git log: docs/git-log.txt
```

팀원별 PR·리뷰 수는 아래 명령으로 확인한다.

```bash
gh pr list --state merged --limit 50 --json number,title,author \
  --jq '.[] | "\(.author.login)\t#\(.number)\t\(.title)"' | sort
gh pr list --state merged --limit 50 --json number,reviews \
  --jq '.[] | "#\(.number)\t\([.reviews[].author.login] | unique | join(","))"'
```

### 8.3 최종 점검표

- [ ] `main` 보호: 직접 push 거부, 승인 1명 필요, 관리자 우회 금지
- [ ] `README.md`, `docs/`, `src/`, `team/` 존재
- [ ] GitHub Flow 선택 이유 3줄 이내
- [ ] `CONTRIBUTING.md`에 5개 항목(브랜치, 커밋, PR, 리뷰, 충돌 흐름) 모두 있음
- [ ] 모든 작업에 Issue가 있고, 모든 PR 본문에 `Closes #n`
- [ ] 모든 PR 본문에 What/Why/How
- [ ] 모든 PR에 실질 코멘트 1개 이상 + 답글 또는 수정 반영
- [ ] 의미 없는 커밋 메시지 없음 (`git log --oneline | grep -iE '^\w+ (update|fix|temp|wip|final)$'`)
- [ ] 팀원 전원: 병합된 PR 2개, 리뷰 2개, 리뷰 반영 1회
- [ ] 팀원 전원: `src/`에 커밋 1건 이상, 함수마다 사용 예시
- [ ] 충돌 기록 2건, 그중 1건은 비자명 충돌
- [ ] 트러블슈팅 4종 기록, 팀원 전원의 이름과 역할 표기
- [ ] `SUBMISSION.md`에서 팀원별 Issue/PR을 바로 찾을 수 있음
- [ ] `git log --oneline --graph --all` 결과 첨부
- [ ] `main`에서 `python -m pytest` 통과 ("깨지지 않는 상태")

---

## 9. 시간 계획 (20시간)

| 구간 | 시간 | 내용 | 산출물 |
| --- | --- | --- | --- |
| 1 | 2h | 킥오프, 저장소·보호 규칙, 이슈 12개 생성 | 0\~2절, 3.4절 |
| 2 | 3h | PR 1\~4: 뼈대와 CONTRIBUTING 분담 작성, **충돌 #1** | `CONTRIBUTING.md`, 충돌 기록 1 |
| 3 | 5h | PR 5\~8: 유틸 함수, 리뷰 주고받기, amend·reset·stash | `src/`, 트러블슈팅 3종 |
| 4 | 3h | PR 9\~10: 이름 변경 **충돌 #2** | 충돌 기록 2 |
| 5 | 2h | PR 11: revert | 트러블슈팅 4종 완성 |
| 6 | 2h | 보너스: rebase -i, CODEOWNERS | 선택 |
| 7 | 3h | PR 12: `SUBMISSION.md`, 증빙, 최종 점검, 설명 연습 | 제출 |

구간 2의 충돌 #1은 두 사람이 **동시에** 브랜치를 만들어야 성립한다. 같은 시간에 모여서 진행한다.

---

## 10. 설명할 수 있어야 하는 것 (과제 목표 6가지)

| 질문 | 핵심 답 |
| --- | --- |
| 브랜치는 내부적으로 무엇인가 | 커밋 하나를 가리키는 포인터다. `.git/refs/heads/<이름>` 파일에 커밋 해시 한 줄이 들어 있고, 커밋하면 포인터가 새 커밋으로 옮겨 간다. 그래서 브랜치를 만드는 비용이 거의 없다. `HEAD`는 지금 서 있는 브랜치를 가리킨다 |
| 왜 브랜치를 나누는가 | 미완성 작업이 `main`을 깨지 않게 격리하고, 여러 사람이 서로 기다리지 않고 동시에 작업하기 위해서다 |
| GitHub Flow란 | `main`은 항상 동작하는 상태로 두고, 작업마다 `feature/*`를 만들어 PR과 리뷰를 거쳐 병합하는 전략이다. 규칙이 적어 작은 팀에 맞다 |
| PR과 코드 리뷰의 가치 | 병합 전에 변경을 설명하고 검토받는 관문이다. 버그를 일찍 잡고, 지식이 한 사람에게 갇히지 않으며, 왜 바꿨는지가 기록으로 남는다 |
| 충돌은 왜 생기는가 | 두 브랜치가 공통 조상 이후 같은 파일의 같은 부분을 다르게 고치면 Git이 어느 쪽을 택할지 결정할 수 없다. `<<<<<<<`부터 `=======`까지가 내 쪽, 거기서 `>>>>>>>`까지가 상대 쪽이다 |
| reset / revert / stash | reset은 브랜치 포인터를 과거로 옮긴다(로컬 전용, 히스토리 변경). revert는 취소하는 새 커밋을 만든다(공유된 커밋용, 히스토리 보존). stash는 커밋하지 않은 변경을 잠시 치워 둔다 |

직접 확인해 보면 설명하기 쉽다.

```bash
cat .git/HEAD                       # ref: refs/heads/main
cat .git/refs/heads/main            # 커밋 해시 한 줄
git switch -c demo && cat .git/refs/heads/demo   # main과 같은 해시
```

---

## 11. 문제가 생겼을 때

| 증상 | 원인 | 조치 |
| --- | --- | --- |
| `main`에 push가 거부됨 | 보호 규칙이 정상 동작 중 | 브랜치를 만들어 PR로 올린다. 로컬 `main`은 `git reset --hard origin/main` |
| Merge 버튼이 비활성 | 승인 없음, 미해결 대화, 또는 충돌 | PR 하단 체크 목록에서 막힌 항목을 확인 |
| 승인했는데 다시 승인을 요구 | 새 커밋이 올라와 승인이 무효화됨 | 리뷰어가 다시 Approve |
| 이슈가 자동으로 닫히지 않음 | `Closes #n`이 제목에 있거나 오타 | PR 본문을 고치거나 이슈를 수동으로 닫고 PR 링크를 남긴다 |
| `main`에서 직접 커밋해 버림 | 브랜치 전환을 잊음 | `git switch -c feature/<이름>-<주제>`로 옮긴 뒤 `main`을 `origin/main`으로 되돌린다 |
| 병합을 중간에 포기하고 싶음 | | `git merge --abort` |
| 커밋이 사라진 것 같음 | reset, rebase 실수 | `git reflog`에서 해시를 찾아 `git switch -c rescue <해시>` |
| 팀원 권한 오류(403) | 초대 수락 전 | 메일 또는 저장소 URL에서 초대를 수락 |
