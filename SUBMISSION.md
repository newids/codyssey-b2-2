
# Submission Index

## Team

- 팀명: 확인 필요
- 저장소: https://github.com/newids/codyssey-b2-2
- 구성: 옵션 B(개인 저장소 + Collaborator 초대), 3인
- Branch Protection: main 직접 push 금지 / PR 병합만 / 승인 1명 / 관리자 포함 설정 및 증빙 확인 필요

## Member Issues / PRs / Reviews

| 팀원 | GitHub | Issue → PR | 리뷰한 PR | 리뷰 반영 | 트러블슈팅 | 결과물 커밋 |
| --- | --- | --- | --- | --- | --- | --- |
| 팀장 | `@newids` | [#2](../../issues/2) → [#10](../../pull/10), [#3](../../issues/3) → [#15](../../pull/15), [#4](../../issues/4) → [#19](../../pull/19), [#5](../../issues/5) → [#23](../../pull/23) | [#17](../../pull/17), [#18](../../pull/18), [#21](../../pull/21), [#24](../../pull/24) | [PR #19](../../pull/19), [5be9e95](../../commit/5be9e95330a8f42ce2d1b8d28e603ed8ac0300d1) | amend | math_utils.py [127a245](../../commit/127a2458839f2f81bc3cb0815e7d6597ee5b8cfd) |
| 팀원1 | `@hyun02063185-AX-beginner` | [#6](../../issues/6) → [#16](../../pull/16), [#7](../../issues/7) → [#20](../../pull/20), [#8](../../issues/8) → [#22](../../pull/22), [#9](../../issues/9) → T12 PR 생성 예정 | [#10](../../pull/10), [#15](../../pull/15), [#19](../../pull/19) | [PR #20](../../pull/20), [63f70bf](../../commit/63f70bf31c5d9318d096e1b5cc27217d07fddc1b), [ae86a0a](../../commit/ae86a0ac9612c654246c3f015f1e9332fa6ea5c8) | reset --soft | string_utils.py [323d5c6](../../commit/323d5c6a79a650cc6039d4af627276c00e9963b0), [a22d5d9](../../commit/a22d5d9b080e6967260088c9f6e0ece4d8ecd2d2) |
| 팀원2 | `@ellysuh22` | [#11](../../issues/11) → [#17](../../pull/17), [#18](../../pull/18), [#12](../../issues/12) → [#21](../../pull/21), [#13](../../issues/13) → [#24](../../pull/24), [#14](../../issues/14) → [#25](../../pull/25) | [#16](../../pull/16), [#20](../../pull/20), [#22](../../pull/22), [#23](../../pull/23) | [PR #21](../../pull/21), [efb20b2](../../commit/efb20b2c8d201dd0e53b4f16b86a1676f0364b23) | stash, revert | list_utils.py [901fd6b](../../commit/901fd6b731e311c59c5e31aab0779a21da4013a3), date_utils.py [877755c](../../commit/877755cb5c3e0fb841734b512996f24e344dff73) |

## Key Docs

- Contributing: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
- Conflict log: [docs/conflict-resolution.md](docs/conflict-resolution.md)
  - 충돌 #1: 동일 파일의 동일 hunk 수정
  - 충돌 #2: 파일 이동 및 내용 수정
- Troubleshooting: [docs/troubleshooting-log.md](docs/troubleshooting-log.md)
  - amend / reset --soft / revert / stash
- 결과물: [README.md](README.md), [src/toolkit/](src/toolkit/)

## Evidence

- Git 히스토리: [docs/git-log-graph.txt](docs/git-log-graph.txt)
- 충돌 해결 #1: [PR #17](../../pull/17)
- 충돌 #1 기록 보완: [PR #18](../../pull/18)
- 충돌 해결 #2: [PR #22](../../pull/22)
- 패키지 이름 변경: [PR #23](../../pull/23)
- revert PR: [PR #25](../../pull/25) (병합 여부 최종 확인 필요)

## Bonus

- 히스토리 정리(rebase -i): [docs/history-cleanup.md](docs/history-cleanup.md)
- CODEOWNERS: [.github/CODEOWNERS](.github/CODEOWNERS)

## 팀원별 협업 기준 검증

검증 명령어:

    python3 -X utf8 -m tools.check_progress --skip 1

환경 준비 PR #1을 제외한 최초 검증 결과:

| 팀원 | 병합 PR | 리뷰한 PR | 리뷰 응답 PR | 검사 결과 |
| --- | ---: | ---: | ---: | --- |
| 팀장 | 4 | 4 | 1 | OK |
| 팀원1 | 3 | 3 | 2 | OK |
| 팀원2 | 4 | 4 | 1 | OK |

팀원 3명 모두 개인별 최소 협업 기준을 충족하였다.

PR별 리뷰 및 작성자 응답 기록, 문서 빈칸,
브랜치 보호 규칙의 증빙은 최종 제출 전에 추가 확인한다.
