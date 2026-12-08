#!/usr/bin/env bash
# 각자 1회 실행: 자기 작업 4개를 Issue로 만든다(본인 계정으로 만들어야 "내가 만든 Issue"로 남는다).
# 사용: scripts/create_my_issues.sh <leader|member1|member2>        미리 보기만: DRY_RUN=1
# 출력된 이슈 번호를 적어 둔다. 각 작업의 PR 본문 "Closes #번호"에 쓴다.
set -euo pipefail
ROLE="${1:?사용법: $0 <leader|member1|member2>}"

issue() { # issue <작업 번호> <제목> <브랜치> <할 일> <완료 조건>
  local body
  body="$(printf '## 할 일\n%b\n\n## 완료 조건\n%b\n\n## 브랜치\n- `%s`\n\n작업 번호: %s (mission/guide/team-plan.md)' "$4" "$5" "$3" "$1")"
  if [ "${DRY_RUN:-0}" = "1" ]; then
    printf '[%s] %s\n' "$1" "$2"
  else
    gh issue create --title "$2" --body "$body" --assignee @me
  fi
}

case "$ROLE" in
  leader)
    issue T1 "chore: set team github ids" feature/leader-team-setup \
      "- scripts/set_team_ids.sh로 문서의 아이디 자리 채우기" "- README, team/README, CODEOWNERS, SUBMISSION에 실제 아이디 표시\n- amend 기록(troubleshooting-log 시나리오 1)"
    issue T2 "docs: add branch strategy and conflict flow to contributing guide" feature/leader-contributing-strategy \
      "- docs/CONTRIBUTING.md 1·6·7절 작성" "- GitHub Flow 선택 이유 3줄 이내\n- 충돌 대응 흐름(누가/어떻게/어디에 기록) 포함"
    issue T5 "feat: add math utils (clamp, average)" feature/leader-math-utils \
      "- src/utils/math_utils.py, tests/test_math_utils.py 추가" "- 단위 테스트와 doctest 통과\n- 리뷰 코멘트 1건 이상 반영"
    issue T8 "refactor: rename utils package to toolkit" feature/leader-rename-utils-package \
      "- src/utils → src/toolkit 이름 변경, import 경로와 README 수정" "- 옛 경로 참조 없음\n- 단위 테스트 통과"
    ;;
  member1)
    issue T3 "docs: add branch naming and commit rules to contributing guide" feature/member1-contributing-branch-commit \
      "- docs/CONTRIBUTING.md 2·3절 작성" "- 브랜치 이름 형식과 예시\n- 커밋 type 표와 금지 메시지 예시"
    issue T6 "feat: add string utils (slugify, truncate)" feature/member1-string-utils \
      "- src/utils/string_utils.py, tests/test_string_utils.py 추가" "- 단위 테스트와 doctest 통과\n- 리뷰 코멘트 1건 이상 반영\n- reset --soft 기록(troubleshooting-log 시나리오 2)"
    issue T9 "feat: add snake_case to string utils" feature/member1-string-utils-snake-case \
      "- string_utils에 snake_case와 테스트 추가" "- 단위 테스트 통과\n- 이름 변경 충돌 해결 기록(conflict-resolution #2)"
    issue T12 "docs: add git log graph and submission links" feature/member1-submission-index \
      "- docs/git-log-graph.txt 생성\n- SUBMISSION.md의 TODO를 실제 링크로 교체" "- tools.check_progress에서 부족 항목 없음"
    ;;
  member2)
    issue T4 "docs: add pr and review rules to contributing guide" feature/member2-contributing-pr-review \
      "- docs/CONTRIBUTING.md 4·5절 작성" "- PR 본문 필수 항목과 병합 조건\n- 리뷰 최소 품질 기준\n- 브랜치 이름 줄 충돌 해결 기록(conflict-resolution #1)"
    issue T7 "feat: add list utils (chunk, unique)" feature/member2-list-utils \
      "- src/utils/list_utils.py, tests/test_list_utils.py 추가" "- 단위 테스트와 doctest 통과\n- 리뷰 코멘트 1건 이상 반영\n- stash 기록(troubleshooting-log 시나리오 4)"
    issue T10 "feat: add date utils (days_between, is_weekend)" feature/member2-date-utils \
      "- date_utils와 테스트 추가" "- 단위 테스트와 doctest 통과"
    issue T11 "fix: revert day first format function in date utils" feature/member2-revert-day-first-format \
      "- main에 병합된 format_day_first 커밋을 git revert로 되돌리기" "- 날짜 형식은 ISO만 남음\n- revert 기록(troubleshooting-log 시나리오 3)"
    ;;
  *) echo "역할은 leader, member1, member2 중 하나입니다" >&2; exit 1 ;;
esac
