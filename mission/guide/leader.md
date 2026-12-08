# 팀장 가이드

먼저 [team-plan.md](team-plan.md)를 읽는다. 이 문서는 팀장이 할 일만 순서대로 적은 것이다.

| 내 작업 | 브랜치 | 같이 하는 실습 | 내 PR의 리뷰어 |
| --- | --- | --- | --- |
| T1 | `feature/leader-team-setup` | amend | 팀원1 |
| T2 | `feature/leader-contributing-strategy` | | 팀원1 |
| T5 | `feature/leader-math-utils` | 리뷰 반영, 보너스 rebase -i | 팀원1 |
| T8 | `feature/leader-rename-utils-package` | 충돌 #2의 원인 제공 | 팀원1 |

내가 리뷰할 PR: 팀원2의 T4, T7, T10, T11. 트러블슈팅 기록 검토: 팀원2의 stash, revert.

---

## 1. 저장소 설정 (팀장만, 가장 먼저)

1. 환경 준비 PR(이 자료가 든 PR)을 `main`에 병합한다. 아직 보호 규칙이 없으므로 혼자 병합할 수 있다.
2. 팀원 두 명을 Collaborator로 초대한다. Settings → Collaborators → Add people, 권한은 Write.
   ```bash
   gh api -X PUT repos/newids/codyssey-b2-2/collaborators/<팀원1-id> -f permission=push
   gh api -X PUT repos/newids/codyssey-b2-2/collaborators/<팀원2-id> -f permission=push
   ```
3. 보호 규칙과 병합 방식을 설정한다.
   ```bash
   scripts/setup_github.sh newids/codyssey-b2-2
   ```
   설정되는 내용: PR 필수, 승인 1명, 대화 Resolve 필수, 관리자도 예외 없음, 강제 푸시 금지, merge commit만 허용.
4. 보호 규칙이 동작하는지 확인하고 화면을 캡처한다(평가 증빙).
   ```bash
   git switch main && git pull origin main
   git commit --allow-empty -m "test: verify main branch protection"
   git push origin main          # 거부(remote rejected)되어야 정상. 이 화면을 캡처한다
   git reset --hard origin/main  # 확인용 로컬 커밋을 버린다
   ```
   Settings → Branches 화면도 캡처해 `docs/images/`에 넣을지 팀이 정한다(넣는다면 T12에서 함께 올린다).
5. 내 Issue 4개를 만들고, 팀원들에게 시작을 알린다.
   ```bash
   git config core.hooksPath .githooks
   scripts/create_my_issues.sh leader
   ```

---

## 2. T1: 팀 아이디 반영 + amend 실습

```bash
git switch main && git pull origin main
git switch -c feature/leader-team-setup
scripts/set_team_ids.sh <팀장-id> <팀원1-id> <팀원2-id>
git commit -am "chore: set team githb ids"        # 일부러 오타(githb)를 낸다
git log --oneline -1                               # 수정 전 해시를 적어 둔다
git commit --amend -m "chore: set team github ids"
git log --oneline -1                               # 해시가 바뀐 것을 확인하고 적어 둔다
```

`docs/troubleshooting-log.md`의 "시나리오 1"을 채운다. 위에서 적어 둔 두 해시를 그대로 쓴다. 형식은 [작성 예시](../materials/logs/troubleshooting-log-example.md)를 따른다.

```bash
git commit -am "docs: record amend scenario in troubleshooting log"
git push -u origin HEAD
gh pr create --web --base main      # 제목 "chore: set team github ids", 본문에 Closes #<T1 이슈>
```

amend는 push **전에** 한다. 이미 올린 커밋을 amend하면 강제 푸시가 필요해진다.

팀원1의 리뷰와 승인을 받아 병합한다. 병합되면 팀 채널에 알린다. 세 사람이 **이 시점의 `main`에서 동시에** 묶음 B의 브랜치를 만든다.

---

## 3. T2: CONTRIBUTING 1·6·7절

```bash
git switch main && git pull origin main
git switch -c feature/leader-contributing-strategy
```

`docs/CONTRIBUTING.md`의 1절, 6절, 7절에서 "(팀장 작성 예정)"을 지우고 내용을 쓴다. 초안은 [../materials/contributing/leader-sections-1-6-7.md](../materials/contributing/leader-sections-1-6-7.md)에 있다. 킥오프에서 정한 내용과 다르면 고쳐 쓴다. **다른 절은 건드리지 않는다**(2~5절은 팀원들이 같은 시간에 쓰고 있다).

```bash
git commit -am "docs: add branch strategy and conflict flow to contributing guide"
git push -u origin HEAD
gh pr create --web --base main
```

묶음 B의 병합 순서는 T2 → T3 → T4다. 내 PR이 가장 먼저 병합되어야 한다.

이어서 팀원2의 T4를 리뷰한다. T4는 충돌 #1을 해결하는 PR이므로, 해결 결과(2절의 형식 줄)와 `docs/conflict-resolution.md`의 기록 #1을 중심으로 본다.

---

## 4. T5: math_utils + 리뷰 반영 (+ 보너스 rebase -i)

```bash
git switch main && git pull origin main
git switch -c feature/leader-math-utils
cp mission/materials/utils/math_utils.py src/utils/
cp mission/materials/utils/test_math_utils.py tests/
python3 -m unittest discover -s tests -t . && python3 -m doctest src/utils/math_utils.py
```

### 보너스를 하지 않는 경우

```bash
git add src/utils/math_utils.py tests/test_math_utils.py
git commit -m "feat: add clamp and average to math utils"
```

### 보너스(rebase -i)를 하는 경우

커밋을 일부러 3개로 나눠 만든 뒤, push 전에 2개로 정리한다.

```bash
git add src/utils/math_utils.py && git commit -m "feat: add clamp and average to math utils"
# math_utils.py에서 average의 docstring 문구를 조금 고친다(예: "입력은" → "입력 목록은")
git commit -am "fix: clarify average docstring wording"
git add tests/test_math_utils.py && git commit -m "test: add math utils tests"

git log --oneline main..HEAD          # 정리 전 출력을 적어 둔다
git branch backup/leader-math-utils   # 백업
git rebase -i main
#   에디터에서 두 번째 줄의 pick을 fixup으로 바꾸고 저장한다
#     pick   a0617a4 feat: add clamp and average to math utils
#     fixup  faf0b60 fix: clarify average docstring wording
#     pick   0b22b03 test: add math utils tests
git log --oneline main..HEAD          # 정리 후 출력을 적어 둔다(커밋 2개, 해시가 바뀜)
git branch -D backup/leader-math-utils
```

`docs/history-cleanup.md`의 "작성 예정" 네 곳을 채우고([작성 예시](../materials/logs/history-cleanup-example.md)) 커밋한다.

```bash
git commit -am "docs: record history cleanup of math utils branch"
```

### PR과 리뷰 반영

```bash
git push -u origin HEAD
gh pr create --web --base main
```

팀원1이 리뷰한다. 초안의 `average`는 빈 목록을 받으면 `ZeroDivisionError`를 낸다. 이 지적(또는 팀원1이 찾은 다른 지적)을 **새 커밋**으로 반영한다.

```python
# src/utils/math_utils.py 의 average 안, values = tuple(numbers) 다음 줄에 추가
    if not values:
        raise ValueError("빈 목록의 평균은 계산할 수 없습니다")
```

```python
# tests/test_math_utils.py 의 TestAverage 클래스 끝에 추가
    def test_raises_on_empty_input(self):
        with self.assertRaises(ValueError):
            average([])
```

```bash
python3 -m unittest discover -s tests -t .
git commit -am "fix: raise ValueError when average receives empty input"
git push
git log --oneline -1      # 이 해시를 리뷰 코멘트 답글에 적는다: "<해시>에서 반영했습니다"
```

답글을 달고 대화를 Resolve한 뒤 승인을 받아 병합한다. 이 PR의 코멘트 링크와 반영 커밋 링크가 `SUBMISSION.md`의 "리뷰 반영" 칸에 들어간다.

같은 묶음에서 팀원2의 T7을 리뷰한다. 초안의 `chunk`는 size가 음수이면 오류 없이 빈 리스트를 돌려준다. T7에는 stash 기록(시나리오 4)도 들어 있으니, 문서만 보고 같은 상황을 다시 만들 수 있는지 확인한다.

---

## 5. T8: 패키지 이름 변경 (충돌 #2의 원인)

T5~T7이 모두 병합된 뒤, **팀원1과 같은 시점의 `main`에서** 시작한다. 시작 전에 팀 채널에 "패키지 이름을 바꾼다"고 알린다(넓은 변경은 미리 공지하는 것이 팀 규칙이다).

```bash
git switch main && git pull origin main
git switch -c feature/leader-rename-utils-package
git mv src/utils src/toolkit
sed -i.bak 's/src\.utils/src.toolkit/g; s#src/utils#src/toolkit#g' tests/test_*_utils.py README.md
rm -f tests/*.bak README.md.bak
grep -rn "src[./]utils" src tests README.md || echo "옛 경로 참조 없음"
python3 -m unittest discover -s tests -t . && python3 -m doctest src/toolkit/*.py
git add -A
git commit -m "refactor: rename utils package to toolkit"
git push -u origin HEAD
gh pr create --web --base main
```

묶음 D의 병합 순서는 T8 → T9다. 내 PR이 먼저 병합되면 팀원1의 T9에서 충돌이 난다. 팀원1이 해결할 때 "새 경로를 써야 한다"는 내 쪽 의도를 설명해 준다(충돌 대응 흐름의 "상대 작성자" 역할).

---

## 6. 묶음 E, F에서 할 일

- 팀원2의 T10을 리뷰한다. T10에는 일부러 넣은 `format_day_first` 커밋이 있다. 실습을 위해 그대로 병합하되, 리뷰 코멘트로 "날짜는 ISO 형식만 쓰기로 했는데 이 함수가 필요한가"를 남겨 둔다. 이 코멘트가 T11(revert)의 근거가 된다.
- 팀원2의 T11을 리뷰한다. `docs/troubleshooting-log.md`의 시나리오 3이 재현 가능한지(되돌린 해시, 명령, reset이 아닌 이유) 확인한다.
- T12가 병합되면 `python3 -m tools.check_progress --skip <환경 준비 PR 번호>`를 실행해 부족 항목이 없는지 본다.

## 7. 끝나고 확인할 것

- [ ] 내 PR 4개가 병합되었고 본문마다 `Closes #n`, What/Why/How가 있다
- [ ] 팀원2의 PR 4개에 줄 코멘트를 남기고 승인했다
- [ ] T5에서 리뷰 코멘트 → 반영 커밋 → 답글이 남아 있다
- [ ] `docs/troubleshooting-log.md` 시나리오 1에 내 이름과 역할(수행·기록)이 있다
- [ ] 평가 답변서([../answers/evaluation-answers.md](../answers/evaluation-answers.md))에서 내 담당 질문을 내 말로 설명할 수 있다
