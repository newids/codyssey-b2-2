# Troubleshooting Log

> 작성 방법: 시나리오를 수행한 사람이 그 작업의 PR 안에서 자기 기록을 채우고, 리뷰어가 문서만 보고 재현되는지 검토한다.
> 작성 예시: [mission/materials/logs/troubleshooting-log-example.md](../mission/materials/logs/troubleshooting-log-example.md)
>
> 고정 항목(모든 시나리오 공통): **참여자 → 상황(브랜치·파일·push 여부) → 명령/절차(실제 출력 포함) → 결과(+주의점) → 선택 이유(Why) → 관련 PR**

| 시나리오 | 수행·기록 | 검토(재현 확인) | 작업 |
| --- | --- | --- | --- |
| amend | 팀장 | 팀원1 | T1 |
| reset --soft | 팀원1 | 팀원2 | T6 |
| revert | 팀원2 | 팀장 | T11 |
| stash | 팀원2 | 팀장 | T7 |

---

## 시나리오 1: `git commit --amend` (최근 커밋 메시지 수정)

(팀장 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)

---

## 시나리오 2: `git reset --soft HEAD~1` (로컬 커밋 취소 + 변경 유지)

(팀원1 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)

---

## 시나리오 3: `git revert` (원격에 push된 커밋 취소)

(팀원2 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)

---

## 시나리오 4: `git stash` / `git stash pop` (작업 보관 후 전환)

(팀원2 작성 예정: 참여자 / 상황 / 시도한 명령·절차 / 결과 / 왜 이 방법을 선택했는가 / 관련 PR)
