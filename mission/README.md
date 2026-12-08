# B2-2 미션 수행 자료 (팀장, 팀원1, 팀원2)

3명이 Git 협업 미션을 수행하는 데 쓰는 자료다. 저장소의 제출물(`README.md`, `SUBMISSION.md`, `docs/`, `src/`)은 저장소 루트에 있고, 이 폴더에는 수행을 돕는 자료만 둔다.

## 자료 목록

| 구분 | 문서 | 내용 |
| --- | --- | --- |
| 미션 원문 | [spec/B2-2.md](spec/B2-2.md) | 요구사항 원문 |
| | [spec/B2-2-evaluation.md](spec/B2-2-evaluation.md) | 평가 항목 원문 |
| 가이드 문서 | [guide/team-plan.md](guide/team-plan.md) | 세 사람 공통: 작업 12개와 순서, 리뷰 배정, 공통 절차, 일정 |
| | [guide/leader.md](guide/leader.md) | 팀장이 할 일(저장소 설정, T1·T2·T5·T8) |
| | [guide/member1.md](guide/member1.md) | 팀원1이 할 일(T3·T6·T9·T12) |
| | [guide/member2.md](guide/member2.md) | 팀원2가 할 일(T4·T7·T10·T11) |
| 학습 자료 | [study/01-branch-and-github-flow.md](study/01-branch-and-github-flow.md) | 브랜치 포인터, GitHub Flow, 보호 규칙 |
| | [study/02-issue-pr-review.md](study/02-issue-pr-review.md) | Issue, PR, 코드 리뷰, 커밋 메시지 |
| | [study/03-conflict.md](study/03-conflict.md) | 충돌 원인, 마커, 비자명 충돌, 기록 |
| | [study/04-undo-commands.md](study/04-undo-commands.md) | amend, reset, revert, stash, rebase |
| | [study/quiz.md](study/quiz.md) | 확인 질문과 답, 상황 문제 |
| | [study/00-summary.md](study/00-summary.md) | 평가 직전에 보는 요약 |
| 평가 준비물 | [prep/evaluation-checklist.md](prep/evaluation-checklist.md) | 증빙 목록, 점검 명령, 당일 준비 |
| | [prep/demo-script.md](prep/demo-script.md) | 3인 시연 대본 |
| 평가 항목 답변서 | [answers/evaluation-answers.md](answers/evaluation-answers.md) | 항목 1~4 답변, 답변 담당, 꼬리 질문 |
| 실습 재료 | [materials/utils/](materials/utils/README.md) | 유틸 함수 초안과 테스트 |
| | [materials/contributing/](materials/contributing/) | CONTRIBUTING 절별 초안 |
| | [materials/logs/](materials/logs/) | 충돌·트러블슈팅·히스토리 정리 기록 작성 예시 |

## 읽는 순서

| 단계 | 팀장 | 팀원1 | 팀원2 |
| --- | --- | --- | --- |
| 1. 미션 이해 | spec/B2-2.md → guide/team-plan.md | 같음 | 같음 |
| 2. 개념 학습 | study/01 → 02 → 03 → 04 | 같음 | 같음 |
| 3. 예행연습 | `scripts/rehearse_mission.sh` | 같음 | 같음 |
| 4. 수행 | guide/leader.md | guide/member1.md | guide/member2.md |
| 5. 평가 준비 | prep/evaluation-checklist.md → answers/evaluation-answers.md → prep/demo-script.md | 같음 | 같음 |

## 역할과 담당

| | 팀장 (`leader`) | 팀원1 (`member1`) | 팀원2 (`member2`) |
| --- | --- | --- | --- |
| 저장소 | 초대, 보호 규칙 설정 | | |
| CONTRIBUTING | 1·6·7절 | 2·3절 | 4·5절 |
| 결과물 | `math_utils` | `string_utils` | `list_utils`, `date_utils` |
| 충돌 | #2의 상대(이름 변경) | #1의 상대, **#2 해결** | **#1 해결** |
| 트러블슈팅 | amend | reset --soft | stash, revert |
| 보너스 | rebase -i, CODEOWNERS | | |
| 제출 | | `SUBMISSION.md`, git log | |
| 리뷰하는 PR | 팀원2의 PR | 팀장의 PR | 팀원1의 PR |

## 준비된 것과 팀이 직접 해야 하는 것

| 이미 준비됨 | 팀이 GitHub에서 직접 해야 함 |
| --- | --- |
| 폴더 구조, PR·이슈 템플릿, CODEOWNERS, 커밋 메시지 검사 훅 | 팀원 초대, 보호 규칙 적용(팀장) |
| 협업 문서 3종의 틀(`docs/`, 담당자 표시) | Issue 12개, PR 12개, 리뷰와 답글 |
| 유틸 초안, CONTRIBUTING 초안, 기록 작성 예시(`materials/`) | 충돌 2회를 실제 PR에서 만들고 해결 |
| 설정·시연·예행연습 스크립트, 진행 상황 점검 도구 | 문서의 "작성 예정"과 `TODO`를 실제 내용·링크로 교체 |

혼자서는 완료할 수 없다. 본인 PR은 본인이 승인할 수 없고, 팀원별 기준은 각자의 GitHub 계정 기록으로 판정된다.

## 스크립트와 도구

| 명령 | 쓰는 사람 | 하는 일 |
| --- | --- | --- |
| `scripts/rehearse_mission.sh` | 모두 | 작업 T1~T12를 임시 저장소에서 순서대로 재현한다(GitHub 불필요) |
| `scripts/setup_github.sh newids/codyssey-b2-2` | 팀장 | `main` 보호 규칙과 병합 방식을 설정한다 |
| `scripts/set_team_ids.sh <팀장> <팀원1> <팀원2>` | 팀장(T1) | 문서의 아이디 자리를 실제 GitHub 아이디로 바꾼다 |
| `scripts/create_my_issues.sh <역할>` | 각자 | 자기 작업 4개를 Issue로 만든다 |
| `scripts/export_git_log.sh` | 팀원1(T12) | `docs/git-log-graph.txt`를 만든다 |
| `python3 -m tools.check_progress` | 모두 | 팀원별·PR별 기준, 보호 규칙, 남은 빈칸을 점검한다 |
| `python3 -m tools.commit_lint --range origin/main..HEAD` | 각자 | 내 브랜치의 커밋 메시지를 점검한다 |
| `scripts/demo_branch_pointer.sh`, `demo_conflict.sh`, `demo_troubleshooting.sh` | 모두 | 개념 확인과 평가 시연용 재현 |
