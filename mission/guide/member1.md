# 팀원1 가이드

먼저 [team-plan.md](team-plan.md)를 읽는다. 이 문서는 팀원1이 할 일만 순서대로 적은 것이다.

| 내 작업 | 브랜치 | 같이 하는 실습 | 내 PR의 리뷰어 |
| --- | --- | --- | --- |
| T3 | `feature/member1-contributing-branch-commit` | 충돌 #1의 상대 | 팀원2 |
| T6 | `feature/member1-string-utils` | 리뷰 반영, reset --soft | 팀원2 |
| T9 | `feature/member1-string-utils-snake-case` | 충돌 #2 해결(비자명) | 팀원2 |
| T12 | `feature/member1-submission-index` | 제출 인덱스 | 팀원2 |

내가 리뷰할 PR: 팀장의 T1, T2, T5, T8. 트러블슈팅 기록 검토: 팀장의 amend.

---

## 1. 준비

팀장의 초대 메일(또는 저장소 주소)에서 초대를 수락한 뒤 진행한다.

```bash
git clone https://github.com/newids/codyssey-b2-2.git && cd codyssey-b2-2
git config core.hooksPath .githooks        # 커밋 메시지 규칙 검사 켜기
scripts/create_my_issues.sh member1        # 내 Issue 4개 생성. 출력된 번호를 적어 둔다
```

팀장의 T1 PR이 올라오면 리뷰한다. `docs/troubleshooting-log.md`의 시나리오 1(amend)을 읽고, 문서에 적힌 명령만으로 같은 상황을 다시 만들 수 있는지 줄 코멘트로 남긴다. 예: "수정 전 해시가 빠져 있어 해시가 바뀌었는지 확인할 수 없습니다."

---

## 2. T3: CONTRIBUTING 2·3절 (충돌 #1의 상대)

T1이 병합된 직후, **세 사람이 같은 시점의 `main`에서 동시에** 브랜치를 만든다.

```bash
git switch main && git pull origin main
git switch -c feature/member1-contributing-branch-commit
```

`docs/CONTRIBUTING.md`의 2절과 3절을 쓴다. 초안은 [../materials/contributing/member1-sections-2-3.md](../materials/contributing/member1-sections-2-3.md)에 있다.

- 2절의 `- 형식: (작성 예정)` 줄을 `` - 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈) ``으로 바꾸고 아래 두 줄을 더한다.
- 3절의 "(팀원1 작성 예정)"을 지우고 커밋 규칙을 쓴다.
- **다른 절은 건드리지 않는다.**

```bash
git commit -am "docs: add branch naming and commit rules to contributing guide"
git push -u origin HEAD
gh pr create --web --base main
```

병합 순서는 T2(팀장) → T3(나) → T4(팀원2)다. 팀장과 나는 서로 다른 절을 고쳤으므로 T2가 먼저 병합되어도 내 PR은 충돌하지 않는다.

내 PR이 병합되면 팀원2의 T4에서 충돌 #1이 난다. 팀원2가 같은 "형식" 줄을 다르게 고쳤기 때문이다. 팀원2가 연락해 오면 내 쪽 의도(브랜치 이름에 작성자 이름을 넣는 이유)를 설명하고 최종 문구를 함께 정한다. 이것이 충돌 대응 흐름의 "상대 작성자" 역할이다.

같은 묶음에서 팀장의 T2를 리뷰한다. 볼 지점 예: GitHub Flow 선택 이유가 3줄 이내인가, 충돌 대응 흐름에 누가·어떻게·어디에 기록하는지가 모두 있는가.

---

## 3. T6: string_utils + reset --soft + 리뷰 반영

```bash
git switch main && git pull origin main
git switch -c feature/member1-string-utils
cp mission/materials/utils/string_utils.py src/utils/
cp mission/materials/utils/test_string_utils.py tests/
python3 -m unittest discover -s tests -t . && python3 -m doctest src/utils/string_utils.py
```

### reset --soft 실습

메모 파일을 실수로 함께 커밋한 상황을 만든다.

```bash
echo "slugify 확인용 메모" > notes.txt
git add .
git commit -m "feat: add slugify and truncate to string utils"
git log --oneline -2 && git show --stat --oneline HEAD     # notes.txt가 커밋에 들어간 것을 확인

git reset --soft HEAD~1          # 커밋만 취소. 변경은 staged 상태로 남는다
git status --short               # A notes.txt / A src/utils/string_utils.py / A tests/test_string_utils.py
git restore --staged notes.txt   # 메모 파일만 stage에서 뺀다
rm notes.txt
git commit -m "feat: add slugify and truncate to string utils"
git show --stat --oneline HEAD   # 파일 2개만 들어 있다
```

`docs/troubleshooting-log.md`의 "시나리오 2"를 채운다. `git status --short` 출력을 그대로 붙인다. 형식은 [작성 예시](../materials/logs/troubleshooting-log-example.md)를 따른다.

```bash
git commit -am "docs: record reset soft scenario in troubleshooting log"
git push -u origin HEAD
gh pr create --web --base main
```

reset은 push **전의** 로컬 커밋에만 쓴다.

### 리뷰 반영

팀원2가 리뷰한다. 초안의 `truncate("hello", 2)`는 `max_len`(2)보다 긴 `'hell...'`을 돌려준다. 이 지적(또는 팀원2가 찾은 다른 지적)을 **새 커밋**으로 반영한다.

```python
# src/utils/string_utils.py 의 truncate 안, if len(text) <= max_len: 앞에 추가
    if max_len < len(suffix):
        raise ValueError(f"max_len({max_len})은 suffix 길이({len(suffix)}) 이상이어야 합니다")
```

```python
# tests/test_string_utils.py 의 TestTruncate 클래스 끝에 추가
    def test_raises_when_max_len_shorter_than_suffix(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
```

```bash
python3 -m unittest discover -s tests -t .
git commit -am "fix: reject max_len shorter than suffix in truncate"
git push
git log --oneline -1      # 이 해시를 리뷰 코멘트 답글에 적는다: "<해시>에서 반영했습니다"
```

답글을 달고 대화를 Resolve한 뒤 승인을 받아 병합한다.

같은 묶음에서 팀장의 T5를 리뷰한다. 초안의 `average([])`는 `ZeroDivisionError`를 낸다. 보너스를 했다면 `docs/history-cleanup.md`의 정리 전/후 로그도 본다.

---

## 4. T9: snake_case 추가 + 충돌 #2 해결 (비자명 충돌)

T5~T7이 모두 병합된 뒤, **팀장과 같은 시점의 `main`에서** 시작한다. 팀장은 같은 시간에 `src/utils`를 `src/toolkit`으로 바꾼다(T8).

```bash
git switch main && git pull origin main
git switch -c feature/member1-string-utils-snake-case
cat mission/materials/utils/snippets/snake_case.py >> src/utils/string_utils.py
cat mission/materials/utils/snippets/test_snake_case.py >> tests/test_string_utils.py
```

`tests/test_string_utils.py` 3행의 import를 고친다.

```python
from src.utils.string_utils import slugify, snake_case, truncate
```

```bash
python3 -m unittest discover -s tests -t . && python3 -m doctest src/utils/string_utils.py
git commit -am "feat: add snake_case to string utils"
git push -u origin HEAD
gh pr create --web --base main
```

### 충돌 해결

팀장의 T8이 먼저 병합되면 내 PR에 "This branch has conflicts"가 뜬다. 팀 채널에 파일명과 상대 PR(T8)을 알리고 해결을 시작한다.

```bash
git fetch origin
git merge origin/main
# CONFLICT (content): Merge conflict in tests/test_string_utils.py
git status --short
#   R  src/utils/string_utils.py -> src/toolkit/string_utils.py     ← Git이 이름 변경을 따라가 내 수정까지 옮김
#   UU tests/test_string_utils.py                                    ← 사람이 정해야 하는 파일
git status --short > ../conflict-2.txt && git diff >> ../conflict-2.txt    # 기록 재료를 저장소 밖에 저장
```

`tests/test_string_utils.py`를 열면 다음 마커가 있다.

```text
<<<<<<< HEAD
from src.utils.string_utils import slugify, snake_case, truncate      ← 내 브랜치: 새 함수 추가, 옛 경로
=======
from src.toolkit.string_utils import slugify, truncate                ← main(팀장): 새 경로, 옛 함수 목록
>>>>>>> origin/main
```

어느 한쪽을 고르면 안 된다. 위쪽을 고르면 없어진 경로를 import해서 테스트가 깨지고, 아래쪽을 고르면 `snake_case` 테스트가 깨진다. 마커 세 줄을 지우고 두 변경을 합친 한 줄로 쓴다.

```python
from src.toolkit.string_utils import slugify, snake_case, truncate
```

```bash
grep -rn "src[./]utils" src tests README.md || echo "옛 경로 참조 없음"   # 충돌 표시가 없는 파일도 확인
ls src/utils 2>/dev/null || echo "src/utils 없음"
python3 -m unittest discover -s tests -t . && python3 -m doctest src/toolkit/*.py
git add tests/test_string_utils.py
git commit            # 기본 메시지 "Merge remote-tracking branch 'origin/main' into ..."를 그대로 쓴다
```

`docs/conflict-resolution.md`의 "충돌 기록 #2"를 채운다. `../conflict-2.txt`에 저장한 `git status` 출력과 마커를 붙인다. 형식은 [작성 예시](../materials/logs/conflict-resolution-example.md)를 따른다.

```bash
git commit -am "docs: record rename conflict resolution"
git push                 # 일반 push. 강제 푸시가 필요 없다
```

GitHub 웹의 "Resolve conflicts" 버튼은 쓰지 않는다. 명령과 마커 기록이 남지 않고, 테스트를 돌려 볼 수 없다.

팀원2가 해결 결과를 리뷰하고 승인하면 병합한다. 같은 묶음에서 나는 팀장의 T8을 리뷰한다. 볼 지점 예: README와 테스트에 옛 경로가 남아 있지 않은가.

---

## 5. T12: 제출 인덱스와 히스토리 증빙

T11이 병합된 뒤 시작한다. 마지막 PR이다.

```bash
git switch main && git pull origin main
git switch -c feature/member1-submission-index
scripts/export_git_log.sh                              # docs/git-log-graph.txt 생성
python3 -m tools.check_progress --skip <환경 준비 PR 번호>   # 팀원별 병합 PR, 리뷰한 PR 번호가 나온다
```

`SUBMISSION.md`의 `TODO`를 실제 링크로 바꾼다.

| 칸 | 넣을 것 | 찾는 방법 |
| --- | --- | --- |
| 팀명 | 팀이 정한 이름 | |
| Issue → PR | `#이슈 → #PR` 4쌍씩 | `check_progress` 출력, PR 본문의 `Closes` |
| 리뷰한 PR | PR 링크 2개 이상 | `check_progress` 출력의 "리뷰한 PR" |
| 리뷰 반영 | 코멘트 링크 → 반영 커밋 링크 | T5, T6, T7 PR의 대화에서 코멘트 시간을 누르면 주소가 나온다 |
| 결과물 커밋 | 유틸 모듈 커밋 링크 | `git log --oneline -- src/toolkit/` |
| 증빙 | 보호 규칙 화면, push 거부 화면 | 팀장이 캡처한 이미지를 `docs/images/`에 넣고 링크한다 |
| 충돌 해결 PR, revert PR | T4, T9, T11의 PR 링크 | |

```bash
grep -n "TODO" SUBMISSION.md || echo "TODO 없음"
git add docs/git-log-graph.txt SUBMISSION.md      # 캡처 이미지를 넣었다면 git add docs/images 도 실행
git commit -m "docs: add git log graph and submission links"
git push -u origin HEAD
gh pr create --web --base main
```

이 PR 자체의 병합 커밋은 `docs/git-log-graph.txt`에 들어가지 않는다. 병합 후 GitHub의 Insights → Network 화면을 한 장 캡처해 두면 충분하다.

## 6. 끝나고 확인할 것

- [ ] 내 PR 4개가 병합되었고 본문마다 `Closes #n`, What/Why/How가 있다
- [ ] 팀장의 PR 4개에 줄 코멘트를 남기고 승인했다
- [ ] T6에서 리뷰 코멘트 → 반영 커밋 → 답글이 남아 있다
- [ ] `docs/troubleshooting-log.md` 시나리오 2, `docs/conflict-resolution.md` 기록 #2에 내 이름과 역할이 있다
- [ ] 평가 답변서([../answers/evaluation-answers.md](../answers/evaluation-answers.md))에서 내 담당 질문을 내 말로 설명할 수 있다
