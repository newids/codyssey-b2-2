# 팀원2 가이드

먼저 [team-plan.md](team-plan.md)를 읽는다. 이 문서는 팀원2가 할 일만 순서대로 적은 것이다.

| 내 작업 | 브랜치 | 같이 하는 실습 | 내 PR의 리뷰어 |
| --- | --- | --- | --- |
| T4 | `feature/member2-contributing-pr-review` | 충돌 #1 해결 | 팀장 |
| T7 | `feature/member2-list-utils` | 리뷰 반영, stash | 팀장 |
| T10 | `feature/member2-date-utils` | 되돌릴 커밋을 일부러 포함 | 팀장 |
| T11 | `feature/member2-revert-day-first-format` | revert | 팀장 |

내가 리뷰할 PR: 팀원1의 T3, T6, T9, T12. 트러블슈팅 기록 검토: 팀원1의 reset --soft.

---

## 1. 준비

팀장의 초대 메일(또는 저장소 주소)에서 초대를 수락한 뒤 진행한다.

```bash
git clone https://github.com/newids/codyssey-b2-2.git && cd codyssey-b2-2
git config core.hooksPath .githooks        # 커밋 메시지 규칙 검사 켜기
scripts/create_my_issues.sh member2        # 내 Issue 4개 생성. 출력된 번호를 적어 둔다
```

---

## 2. T4: CONTRIBUTING 4·5절 + 충돌 #1 해결

T1이 병합된 직후, **세 사람이 같은 시점의 `main`에서 동시에** 브랜치를 만든다.

```bash
git switch main && git pull origin main
git switch -c feature/member2-contributing-pr-review
```

`docs/CONTRIBUTING.md`를 고친다. 초안은 [../materials/contributing/member2-sections-4-5.md](../materials/contributing/member2-sections-4-5.md)에 있다.

- 4절과 5절의 "(팀원2 작성 예정)"을 지우고 PR 규칙과 리뷰 규칙을 쓴다.
- 충돌 실습을 위해 2절의 `- 형식: (작성 예정)` 줄도 다음처럼 고친다. 팀원1이 같은 줄을 다른 내용으로 고치고 있다.
  ```markdown
  - 형식: `feature/<주제>-<이슈번호>` (이슈 번호로 PR과 이슈를 잇는다)
  ```

```bash
git commit -am "docs: add pr and review rules to contributing guide"
git push -u origin HEAD
gh pr create --web --base main
```

병합 순서는 T2(팀장) → T3(팀원1) → T4(나)다. 그동안 팀원1의 T3을 리뷰한다. 볼 지점 예: 금지 메시지 예시가 원문 4.4의 판정 기준을 모두 담고 있는가.

### 충돌 해결

T3이 병합되면 내 PR에 "This branch has conflicts"가 뜬다. 팀 채널에 파일명(`docs/CONTRIBUTING.md`)과 상대 PR(T3)을 알리고 해결을 시작한다.

```bash
git fetch origin
git merge origin/main
# CONFLICT (content): Merge conflict in docs/CONTRIBUTING.md
git status --short                 # UU docs/CONTRIBUTING.md
git diff > ../conflict-1.txt       # 마커가 든 상태를 저장소 밖에 저장(기록 재료)
```

파일을 열면 2절에 다음 마커가 있다. 1·3·6·7절(팀장, 팀원1이 쓴 부분)은 Git이 자동으로 합쳤다.

```text
<<<<<<< HEAD
- 형식: `feature/<주제>-<이슈번호>` (이슈 번호로 PR과 이슈를 잇는다)          ← 내 브랜치
=======
- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈)                        ← main(팀원1)
- 이름은 `leader`, `member1`, `member2` 중 하나. 예: ...
- 버그 수정도 `feature/`를 쓴다(브랜치 종류를 늘리지 않는다).
>>>>>>> origin/main
```

팀원1과 이야기해 최종 문구를 정한다. 두 제안의 의도는 "누구 작업인지 보이게"(팀원1)와 "이슈와 이어지게"(나)다. 이미 만든 브랜치가 모두 `feature/<이름>-<주제>` 형식이므로 팀원1의 형식을 택하고, 내 의도는 PR 본문의 `Closes #n`으로 채운다는 문장을 더하는 것이 한 가지 해결이다. 마커 세 줄을 지우고 다음처럼 쓴다.

```markdown
- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈). 이슈 번호는 브랜치 이름에 넣지 않고 PR 본문의 `Closes #n`으로 잇는다.
- 이름은 `leader`, `member1`, `member2` 중 하나. 예: `feature/leader-math-utils`, `feature/member2-date-utils`
- 버그 수정도 `feature/`를 쓴다(브랜치 종류를 늘리지 않는다).
```

```bash
grep -c '<<<<<<<\|=======\|>>>>>>>' docs/CONTRIBUTING.md     # 0이어야 한다
git add docs/CONTRIBUTING.md
git commit            # 기본 메시지 "Merge remote-tracking branch 'origin/main' into ..."를 그대로 쓴다
```

`docs/conflict-resolution.md`의 "충돌 기록 #1"을 채운다. `../conflict-1.txt`의 마커를 붙인다. 형식은 [작성 예시](../materials/logs/conflict-resolution-example.md)를 따른다.

```bash
git commit -am "docs: record branch naming conflict resolution"
git push                 # 일반 push. 강제 푸시가 필요 없다
```

GitHub 웹의 "Resolve conflicts" 버튼은 쓰지 않는다. 명령과 마커 기록이 남지 않는다.

팀장이 해결 결과를 리뷰하고 승인하면 병합한다.

---

## 3. T7: list_utils + stash + 리뷰 반영

```bash
git switch main && git pull origin main
git switch -c feature/member2-list-utils
cp mission/materials/utils/list_utils.py src/utils/
```

### stash 실습

테스트 파일을 아직 넣지 않은 미완성 상태에서, 팀원1의 T6 리뷰 요청을 먼저 확인해야 하는 상황이다.

```bash
git status --short                                  # ?? src/utils/list_utils.py (커밋하지 않은 새 파일)
git stash push -u -m "member2: list utils 작성 중"   # -u가 없으면 새 파일은 보관되지 않는다
git stash list                                      # stash@{0}: On feature/member2-list-utils: ...
git status --short                                  # 비어 있음

git fetch origin
git switch feature/member1-string-utils             # 팀원1의 브랜치를 받아 직접 실행해 본다
python3 -m unittest discover -s tests -t .
python3 -c "from src.utils.string_utils import truncate; print(truncate('hello', 2))"
# → GitHub의 팀원1 PR에 줄 코멘트를 남긴다

git switch feature/member2-list-utils
git stash pop                                       # 작업 복원, stash 목록에서 제거
git status --short                                  # ?? src/utils/list_utils.py
```

위 출력을 `docs/troubleshooting-log.md`의 "시나리오 4"에 붙여 기록한다. 형식은 [작성 예시](../materials/logs/troubleshooting-log-example.md)를 따른다.

```bash
cp mission/materials/utils/test_list_utils.py tests/
python3 -m unittest discover -s tests -t . && python3 -m doctest src/utils/list_utils.py
git add src/utils/list_utils.py tests/test_list_utils.py
git commit -m "feat: add chunk and unique to list utils"
git commit -am "docs: record stash scenario in troubleshooting log"
git push -u origin HEAD
gh pr create --web --base main
```

팀원1의 T6에 남길 코멘트: 초안의 `truncate("hello", 2)`는 `max_len`보다 긴 `'hell...'`을 돌려준다. T6에는 reset --soft 기록(시나리오 2)도 들어 있으니, 문서만 보고 같은 상황을 다시 만들 수 있는지 확인한다.

### 리뷰 반영

팀장이 리뷰한다. 초안의 `chunk([1, 2], -1)`은 오류 없이 `[]`를 돌려준다. 이 지적(또는 팀장이 찾은 다른 지적)을 **새 커밋**으로 반영한다.

```python
# src/utils/list_utils.py 의 chunk 안, return 앞에 추가
    if size <= 0:
        raise ValueError(f"size는 1 이상이어야 합니다 (입력: {size})")
```

```python
# tests/test_list_utils.py 의 TestChunk 클래스 끝에 추가
    def test_raises_on_non_positive_size(self):
        with self.assertRaises(ValueError):
            chunk([1, 2], 0)
```

```bash
python3 -m unittest discover -s tests -t .
git commit -am "fix: reject non positive size in chunk"
git push
git log --oneline -1      # 이 해시를 리뷰 코멘트 답글에 적는다: "<해시>에서 반영했습니다"
```

답글을 달고 대화를 Resolve한 뒤 승인을 받아 병합한다.

---

## 4. 묶음 D에서 할 일: T9 리뷰

팀장(T8)과 팀원1(T9)이 충돌 #2를 실습하는 동안 나는 새 작업을 시작하지 않는다. `date_utils`를 지금 시작하면 파일이 옛 경로(`src/utils`)에 만들어진다.

팀원1의 T9가 충돌을 해결해 올라오면 리뷰한다. 볼 지점:

- `tests/test_string_utils.py`의 import가 새 경로(`src.toolkit`)와 새 함수(`snake_case`)를 둘 다 담고 있는가
- 옛 경로 참조가 남아 있지 않은가: `git fetch origin && git switch feature/member1-string-utils-snake-case && grep -rn "src[./]utils" src tests README.md`
- `docs/conflict-resolution.md`의 기록 #2에 `git status` 출력과 마커가 있는가

---

## 5. T10: date_utils (되돌릴 커밋 포함)

T9가 병합된 뒤 시작한다. 패키지 이름이 `src/toolkit`으로 바뀌어 있다.

```bash
git switch main && git pull origin main
git switch -c feature/member2-date-utils
cp mission/materials/utils/date_utils.py src/toolkit/
cp mission/materials/utils/test_date_utils.py tests/
sed -i.bak 's/src\.utils/src.toolkit/' tests/test_date_utils.py && rm tests/test_date_utils.py.bak
python3 -m unittest discover -s tests -t . && python3 -m doctest src/toolkit/date_utils.py
git add src/toolkit/date_utils.py tests/test_date_utils.py
git commit -m "feat: add days_between and is_weekend to date utils"
```

revert 실습 재료로 쓸 커밋을 하나 더 만든다. 팀은 날짜를 ISO 형식(YYYY-MM-DD)으로만 쓰기로 했는데, 일/월/연 형식 함수를 넣는 커밋이다.

```bash
cat mission/materials/utils/snippets/day_first_format.py >> src/toolkit/date_utils.py
cat mission/materials/utils/snippets/test_day_first_format.py >> tests/test_date_utils.py
```

`tests/test_date_utils.py` 3행의 import를 고친다.

```python
from src.toolkit.date_utils import days_between, format_day_first, is_weekend
```

```bash
python3 -m unittest discover -s tests -t .
git commit -am "feat: add day first format function to date utils"
git log --oneline -1               # 이 해시를 적어 둔다. T11에서 되돌릴 커밋이다
git push -u origin HEAD
gh pr create --web --base main
```

팀장의 리뷰와 승인을 받아 병합한다.

---

## 6. T11: revert (원격에 push된 커밋 취소)

T10이 `main`에 병합되어 팀원들이 이미 pull한 상태다. 히스토리를 지우는 reset은 쓸 수 없으므로 revert로 되돌린다. `main`이 보호되어 있으므로 revert 커밋도 브랜치에서 만들어 PR로 넣는다.

```bash
git switch main && git pull origin main
git switch -c feature/member2-revert-day-first-format
git log --oneline -6                       # "feat: add day first format function to date utils"의 해시 확인
git revert <그 커밋의 해시>                 # 에디터가 열리면 기본 메시지 그대로 저장
git log --oneline -3                       # Revert "feat: add day first format function to date utils"
grep -c format_day_first src/toolkit/date_utils.py     # 0
python3 -m unittest discover -s tests -t .
```

되돌리는 대상은 병합 커밋(`Merge pull request ...`)이 아니라 그 안의 일반 커밋이다. 병합 커밋 전체를 되돌려야 한다면 `git revert -m 1 <병합 커밋 해시>`를 쓴다.

`docs/troubleshooting-log.md`의 "시나리오 3"을 채운다. 되돌린 해시와 `git log --oneline -3` 출력을 붙인다.

```bash
git commit -am "docs: record revert scenario in troubleshooting log"
git push -u origin HEAD
gh pr create --web --base main      # 제목 "fix: revert day first format function in date utils"
```

팀장의 리뷰와 승인을 받아 병합한다.

---

## 7. 묶음 F에서 할 일: T12 리뷰

팀원1의 T12를 리뷰한다. 볼 지점: `SUBMISSION.md`에 `TODO`가 남아 있지 않은가, 내 PR·리뷰 링크가 맞는가, 리뷰 반영 칸의 코멘트 링크가 실제 코멘트로 열리는가.

## 8. 끝나고 확인할 것

- [ ] 내 PR 4개가 병합되었고 본문마다 `Closes #n`, What/Why/How가 있다
- [ ] 팀원1의 PR 4개에 줄 코멘트를 남기고 승인했다
- [ ] T7에서 리뷰 코멘트 → 반영 커밋 → 답글이 남아 있다
- [ ] `docs/troubleshooting-log.md` 시나리오 3·4, `docs/conflict-resolution.md` 기록 #1에 내 이름과 역할이 있다
- [ ] 평가 답변서([../answers/evaluation-answers.md](../answers/evaluation-answers.md))에서 내 담당 질문을 내 말로 설명할 수 있다
