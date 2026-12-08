#!/usr/bin/env bash
# 미션 예행연습: 작업 T1~T12를 임시 저장소에서 처음부터 끝까지 돌려 본다.
# 세 사람의 커밋, 병합 순서, 충돌 2회, 트러블슈팅 4종이 mission/guide/team-plan.md의 계획대로 나오는지 확인한다.
# GitHub은 쓰지 않는다. PR 병합은 로컬 `git merge --no-ff`로 흉내 낸다. 문서 기록은 한 줄로 줄여 넣는다.
# 사용: scripts/rehearse_mission.sh            단계마다 멈추려면 DEMO_PAUSE=1
source "$(dirname "$0")/_demo_lib.sh"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
M=mission/materials
new_sandbox

# 현재 저장소 파일을 그대로 복사해 예행연습용 main을 만든다
mkdir repo
(cd "$ROOT" && git ls-files -co --exclude-standard | while read -r f; do [ -e "$f" ] && printf '%s\n' "$f"; done | tar cf - -T -) | tar xf - -C repo
cd repo
git init -q -b main
git add -A && git commit -qm "chore: prepare mission environment"

tests_ok() { python3 -m unittest discover -s tests -t . 2>&1 | tail -1 | grep -q '^OK' && note "테스트 통과" || { echo "테스트 실패" >&2; exit 1; }; }
merge_pr() { # merge_pr <번호> <브랜치> : 승인된 PR을 merge commit으로 병합
  run "git switch -q main && git merge -q --no-ff $2 -m 'Merge pull request #$1 from team/$2'"
  tests_ok
}
update_from_main() { # update_from_main <clean|conflict> : 내 브랜치에 main을 merge해 보고 결과가 예상과 같은지 확인
  local expected="$1" actual=clean
  git merge --no-commit --no-ff main >/dev/null 2>&1 || actual=conflict
  note "main을 merge한 결과: $actual (예상: $expected)"
  [ "$actual" = "$expected" ] || { echo "예상과 다른 병합 결과" >&2; exit 1; }
  # 충돌이 없으면 GitHub에서 바로 병합할 수 있으므로 시험 병합은 되돌린다
  if [ "$actual" = clean ]; then git merge --abort; fi
}
fill() { # fill <대상 파일> <초안 파일> <제목 앞부분>... : 초안의 해당 절로 대상 파일의 같은 절을 바꾼다
  python3 - "$@" <<'PY'
import pathlib, re, sys
dst, src, heads = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3:]
def section(text, head):
    m = re.search(rf"^{re.escape(head)}[^\n]*\n.*?(?=^## |^---|\Z)", text, re.S | re.M)
    assert m, f"절을 찾지 못함: {head}"
    return m
out = dst.read_text()
for head in heads:
    body = section(src.read_text(), head).group(0).rstrip("\n") + "\n\n"
    m = section(out, head)
    out = out[:m.start()] + body + out[m.end():]
dst.write_text(out)
PY
}
record() { # record <파일> <제목 일부> <한 줄 기록> : 그 제목 아래의 "(○○ 작성 예정 ...)" 줄을 기록으로 바꾼다
  python3 - "$@" <<'PY'
import pathlib, re, sys
path, head, text = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
before, found, after = path.read_text().partition(head)
assert found, f"제목을 찾지 못함: {head}"
after, count = re.subn(r"^\([^\n]*작성 예정[^\n]*\)$", f"- {text}", after, count=1, flags=re.M)
assert count == 1, f"작성 예정 줄을 찾지 못함: {head}"
path.write_text(before + found + after)
PY
}
edit() { # edit <파일> <찾을 문자열> <바꿀 문자열>
  python3 - "$@" <<'PY'
import pathlib, sys
path, old, new = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
text = path.read_text()
assert old in text, f"{path}: 찾지 못함: {old!r}"
path.write_text(text.replace(old, new))
PY
}
resolve() { # resolve <파일> <최종 내용> : 충돌 마커 구간 전체를 최종 내용으로 바꾼다
  python3 - "$@" <<'PY'
import pathlib, re, sys
path, final = pathlib.Path(sys.argv[1]), sys.argv[2]
new, count = re.subn(r"^<<<<<<< .*?^>>>>>>> [^\n]*\n", final + "\n", path.read_text(), flags=re.S | re.M)
assert count == 1, f"{path}: 충돌 구간이 {count}개"
path.write_text(new)
PY
}
show_conflict() { run "sed -n '/^<<<<<<< /,/^>>>>>>> /p' $1"; }

step "T1 팀장: 팀 아이디 반영 + amend 실습"
as leader "git switch -qc feature/leader-team-setup"
run "scripts/set_team_ids.sh leader-gh member1-gh member2-gh >/dev/null"
as leader "git commit -qam 'chore: set team githb ids'"
run "git log --oneline -1"
as leader "git commit -q --amend -m 'chore: set team github ids'"
run "git log --oneline -1"
record docs/troubleshooting-log.md "시나리오 1" "예행연습 기록: amend로 오타 메시지를 고쳤고 해시가 바뀌었다"
as leader "git commit -qam 'docs: record amend scenario in troubleshooting log'"
merge_pr 14 feature/leader-team-setup
pause

step "T2~T4: 세 사람이 같은 main에서 CONTRIBUTING.md를 나눠 쓴다 → 충돌 #1"
as leader "git switch -qc feature/leader-contributing-strategy main"
fill docs/CONTRIBUTING.md $M/contributing/leader-sections-1-6-7.md "## 1." "## 6." "## 7."
as leader "git commit -qam 'docs: add branch strategy and conflict flow to contributing guide'"
as member1 "git switch -qc feature/member1-contributing-branch-commit main"
fill docs/CONTRIBUTING.md $M/contributing/member1-sections-2-3.md "## 2." "## 3."
as member1 "git commit -qam 'docs: add branch naming and commit rules to contributing guide'"
as member2 "git switch -qc feature/member2-contributing-pr-review main"
fill docs/CONTRIBUTING.md $M/contributing/member2-sections-4-5.md "## 4." "## 5."
edit docs/CONTRIBUTING.md "- 형식: (작성 예정)" '- 형식: `feature/<주제>-<이슈번호>` (이슈 번호로 PR과 이슈를 잇는다)'
as member2 "git commit -qam 'docs: add pr and review rules to contributing guide'"
merge_pr 15 feature/leader-contributing-strategy
note "팀원1은 팀장과 다른 절을 고쳤으므로 충돌 없이 병합된다"
run "git switch -q feature/member1-contributing-branch-commit"; update_from_main clean
merge_pr 16 feature/member1-contributing-branch-commit
note "팀원2는 팀원1과 같은 줄(2절 형식)을 다르게 고쳤으므로 충돌한다"
run "git switch -q feature/member2-contributing-pr-review"; update_from_main conflict
run "git status --short"
show_conflict docs/CONTRIBUTING.md
pause
note "해결: 팀원1의 규칙을 택하고, 이슈 번호는 PR 본문의 Closes로 잇는다는 문장을 더한다(두 사람 합의)"
resolve docs/CONTRIBUTING.md '- 형식: `feature/<이름>-<주제>` (소문자, 단어는 하이픈). 이슈 번호는 브랜치 이름에 넣지 않고 PR 본문의 `Closes #n`으로 잇는다.
- 이름은 `leader`, `member1`, `member2` 중 하나. 예: `feature/leader-math-utils`, `feature/member2-date-utils`
- 버그 수정도 `feature/`를 쓴다(브랜치 종류를 늘리지 않는다).'
as member2 "git commit -qam 'Merge branch main into feature/member2-contributing-pr-review'"
record docs/conflict-resolution.md "충돌 기록 #1" "예행연습 기록: 2절 형식 줄 충돌을 팀원1과 합의해 해결했다"
as member2 "git commit -qam 'docs: record branch naming conflict resolution'"
merge_pr 17 feature/member2-contributing-pr-review
run "grep -c '작성 예정' docs/CONTRIBUTING.md || true"
pause

step "T5~T7: 유틸 함수 3개 + 리뷰 반영, rebase -i(보너스), reset --soft, stash"
as leader "git switch -qc feature/leader-math-utils main"
cp $M/utils/math_utils.py src/utils/ && cp $M/utils/test_math_utils.py tests/
as leader "git add src/utils/math_utils.py && git commit -qm 'feat: add clamp and average to math utils'"
edit src/utils/math_utils.py "평균을 돌려준다. 입력은 수정하지 않는다." "평균을 돌려준다. 입력 목록은 수정하지 않는다."
as leader "git commit -qam 'fix: clarify average docstring wording'"
as leader "git add tests/test_math_utils.py && git commit -qm 'test: add math utils tests'"
run "git log --oneline main..HEAD"
note "보너스: push 전에 두 번째 커밋을 첫 번째 커밋에 합친다(에디터 대신 GIT_SEQUENCE_EDITOR로 pick → fixup)"
as leader "GIT_SEQUENCE_EDITOR=\"sed -i.bak '2s/^pick/fixup/'\" git rebase -q -i main"
run "git log --oneline main..HEAD"
record docs/history-cleanup.md "## 정리 전" "예행연습 기록: 커밋 3개를 2개로 정리했다"
as leader "git commit -qam 'docs: record history cleanup of math utils branch'"
note "리뷰 반영: 팀원1이 average([])의 ZeroDivisionError를 지적 → 추가 커밋"
edit src/utils/math_utils.py "    values = tuple(numbers)
" "    values = tuple(numbers)
    if not values:
        raise ValueError(\"빈 목록의 평균은 계산할 수 없습니다\")
"
cat >> tests/test_math_utils.py <<'PY'

    def test_raises_on_empty_input(self):
        with self.assertRaises(ValueError):
            average([])
PY
as leader "git commit -qam 'fix: raise ValueError when average receives empty input'"

as member1 "git switch -qc feature/member1-string-utils main"
cp $M/utils/string_utils.py src/utils/ && cp $M/utils/test_string_utils.py tests/
echo "slugify 확인용 메모" > notes.txt
as member1 "git add . && git commit -qm 'feat: add slugify and truncate to string utils'"
note "메모 파일까지 커밋됨 → reset --soft로 커밋만 취소하고 다시 커밋"
run "git reset --soft HEAD~1 && git status --short"
as member1 "git restore --staged notes.txt && rm notes.txt && git commit -qm 'feat: add slugify and truncate to string utils'"
record docs/troubleshooting-log.md "시나리오 2" "예행연습 기록: reset --soft로 커밋을 취소하고 메모 파일을 빼고 다시 커밋했다"
as member1 "git commit -qam 'docs: record reset soft scenario in troubleshooting log'"
note "리뷰 반영: 팀원2가 truncate('hello', 2)의 결과가 max_len보다 길다고 지적 → 추가 커밋"
edit src/utils/string_utils.py "    if len(text) <= max_len:" "    if max_len < len(suffix):
        raise ValueError(f\"max_len({max_len})은 suffix 길이({len(suffix)}) 이상이어야 합니다\")
    if len(text) <= max_len:"
cat >> tests/test_string_utils.py <<'PY'

    def test_raises_when_max_len_shorter_than_suffix(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
PY
as member1 "git commit -qam 'fix: reject max_len shorter than suffix in truncate'"

as member2 "git switch -qc feature/member2-list-utils main"
cp $M/utils/list_utils.py src/utils/
note "작성 중에 팀원1 PR의 리뷰 요청이 옴 → stash로 치워 두고 다녀온다"
run "git stash push -u -m 'member2: list utils 작성 중' && git status --short && git stash list"
run "git switch -q feature/member1-string-utils && git log --oneline -1 && git switch -q feature/member2-list-utils"
run "git stash pop -q && git status --short"
cp $M/utils/test_list_utils.py tests/
as member2 "git add . && git commit -qm 'feat: add chunk and unique to list utils'"
record docs/troubleshooting-log.md "시나리오 4" "예행연습 기록: stash -u로 작업을 보관하고 리뷰 후 pop으로 복원했다"
as member2 "git commit -qam 'docs: record stash scenario in troubleshooting log'"
note "리뷰 반영: 팀장이 chunk(items, -1)이 조용히 []를 돌려준다고 지적 → 추가 커밋"
edit src/utils/list_utils.py "    return [list(items[i : i + size])" "    if size <= 0:
        raise ValueError(f\"size는 1 이상이어야 합니다 (입력: {size})\")
    return [list(items[i : i + size])"
edit tests/test_list_utils.py "

class TestUnique" "
    def test_raises_on_non_positive_size(self):
        with self.assertRaises(ValueError):
            chunk([1, 2], 0)


class TestUnique"
as member2 "git commit -qam 'fix: reject non positive size in chunk'"

merge_pr 18 feature/leader-math-utils
run "git switch -q feature/member1-string-utils"; update_from_main clean
merge_pr 19 feature/member1-string-utils
run "git switch -q feature/member2-list-utils"; update_from_main clean
merge_pr 20 feature/member2-list-utils
run "python3 -m doctest src/utils/*.py && echo 'doctest 통과'"
pause

step "T8~T9: 패키지 이름 변경 vs 내용 수정 → 충돌 #2 (비자명)"
as leader "git switch -qc feature/leader-rename-utils-package main && git mv src/utils src/toolkit"
run "sed -i.bak 's/src\.utils/src.toolkit/g; s#src/utils#src/toolkit#g' tests/test_*_utils.py README.md && rm -f tests/*.bak README.md.bak"
as leader "git commit -qam 'refactor: rename utils package to toolkit'"
as member1 "git switch -qc feature/member1-string-utils-snake-case main"
cat $M/utils/snippets/snake_case.py >> src/utils/string_utils.py
cat $M/utils/snippets/test_snake_case.py >> tests/test_string_utils.py
edit tests/test_string_utils.py "import slugify, truncate" "import slugify, snake_case, truncate"
as member1 "git commit -qam 'feat: add snake_case to string utils'"
merge_pr 21 feature/leader-rename-utils-package
run "git switch -q feature/member1-string-utils-snake-case"; update_from_main conflict
run "git status --short"
show_conflict tests/test_string_utils.py
note "string_utils.py는 Git이 이름 변경을 따라가 src/toolkit/으로 옮겼다. import 줄만 사람이 정한다"
pause
resolve tests/test_string_utils.py "from src.toolkit.string_utils import slugify, snake_case, truncate"
run "grep -rn 'src\.utils' src tests || echo '옛 경로 참조 없음'"
tests_ok
as member1 "git commit -qam 'Merge branch main into feature/member1-string-utils-snake-case'"
record docs/conflict-resolution.md "충돌 기록 #2" "예행연습 기록: 새 경로와 새 함수를 둘 다 반영했다"
as member1 "git commit -qam 'docs: record rename conflict resolution'"
merge_pr 22 feature/member1-string-utils-snake-case
pause

step "T10~T11: 병합된 커밋을 revert로 되돌린다"
as member2 "git switch -qc feature/member2-date-utils main"
cp $M/utils/date_utils.py src/toolkit/ && cp $M/utils/test_date_utils.py tests/
run "sed -i.bak 's/src\.utils/src.toolkit/' tests/test_date_utils.py && rm tests/test_date_utils.py.bak"
as member2 "git add . && git commit -qm 'feat: add days_between and is_weekend to date utils'"
cat $M/utils/snippets/day_first_format.py >> src/toolkit/date_utils.py
cat $M/utils/snippets/test_day_first_format.py >> tests/test_date_utils.py
edit tests/test_date_utils.py "import days_between, is_weekend" "import days_between, format_day_first, is_weekend"
as member2 "git commit -qam 'feat: add day first format function to date utils'"
BAD="$(git rev-parse --short HEAD)"
merge_pr 23 feature/member2-date-utils
note "팀 규칙은 ISO 형식만 쓰는 것인데 일/월/연 함수가 main에 들어갔다 → 이미 공유된 커밋이므로 revert"
as member2 "git switch -qc feature/member2-revert-day-first-format main && git revert --no-edit $BAD"
run "git log --oneline -3"
record docs/troubleshooting-log.md "시나리오 3" "예행연습 기록: 병합된 커밋 $BAD 를 revert로 되돌렸다"
as member2 "git commit -qam 'docs: record revert scenario in troubleshooting log'"
merge_pr 24 feature/member2-revert-day-first-format
run "grep -c format_day_first src/toolkit/date_utils.py || true"
pause

step "T12 팀원1: 제출 인덱스와 히스토리 증빙"
as member1 "git switch -qc feature/member1-submission-index main"
run "git log --oneline --graph --all > docs/git-log-graph.txt"
as member1 "git add docs/git-log-graph.txt && git commit -qm 'docs: add git log graph and submission links'"
merge_pr 25 feature/member1-submission-index

step "결과 확인"
run "python3 -m tools.commit_lint --range \$(git rev-list --max-parents=0 HEAD)..HEAD | grep -c '^OK' "
run "python3 -m tools.commit_lint --range \$(git rev-list --max-parents=0 HEAD)..HEAD | grep '^FAIL' || echo '규칙을 어긴 커밋 없음'"
run "git shortlog -sn --no-merges main"
run "git --no-pager log --oneline --graph -30 main"
note "예행연습 저장소: $SANDBOX/repo"
