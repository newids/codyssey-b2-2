# Submission Index

> `TODO`를 실제 링크로 바꾼 뒤 마지막 PR(작업 T12, 팀원1)로 제출한다.
> 링크 수집: `python3 -m tools.check_progress` (팀원별 병합 PR·리뷰 목록을 출력한다)

## Team

- 팀명: TODO
- 저장소: https://github.com/newids/codyssey-b2-2
- 구성: 옵션 B(개인 저장소 + Collaborator 초대), 3인
- Branch Protection: `main` 직접 push 금지 / PR 병합만 / 승인 1명 / 관리자 포함. 증빙: TODO(설정 화면 스크린샷, push 거부 화면)

## Member Issues / PRs / Reviews

| 팀원 | GitHub | Issue → PR (생성·병합 ≥2) | 리뷰한 PR (남의 PR ≥2) | 리뷰 반영 (≥1) | 트러블슈팅 | 결과물 커밋 |
| --- | --- | --- | --- | --- | --- | --- |
| 팀장 | `@ᄉnewids` | TODO, TODO, TODO, TODO | TODO, TODO | TODO(코멘트 → 반영 커밋) | amend | `math_utils.py` TODO(커밋) |
| 팀원1 | `@hyun02063185-AX-beginner` | TODO, TODO, TODO, TODO | TODO, TODO | TODO | reset --soft | `string_utils.py` TODO |
| 팀원2 | `@ellysuh22` | TODO, TODO, TODO, TODO | TODO, TODO | TODO | stash, revert | `list_utils.py`, `date_utils.py` TODO |

## Key Docs

- Contributing: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
- Conflict log: [docs/conflict-resolution.md](docs/conflict-resolution.md) (충돌 2회: #1 같은 hunk, #2 이름 변경 vs 내용 수정)
- Troubleshooting: [docs/troubleshooting-log.md](docs/troubleshooting-log.md) (amend / reset --soft / revert / stash)
- 결과물: [README.md](README.md#결과물-팀원별-유틸-함수-모음-선택지-a), `src/` 아래 유틸 모듈

## Evidence

- Git 히스토리: [docs/git-log-graph.txt](docs/git-log-graph.txt) (`scripts/export_git_log.sh`로 생성)
- 충돌 해결 PR: TODO(#1), TODO(#2)
- revert PR: TODO

## Bonus

- 히스토리 정리(rebase -i): [docs/history-cleanup.md](docs/history-cleanup.md)
- CODEOWNERS: [.github/CODEOWNERS](.github/CODEOWNERS)
