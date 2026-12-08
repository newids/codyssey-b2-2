# 시연 대본 (약 12분, 3인)

모든 `scripts/demo_*.sh`는 임시 폴더에 새 저장소를 만들어 실행하므로 팀 저장소를 건드리지 않는다. `DEMO_PAUSE=1`을 붙이면 단계마다 Enter를 눌러 넘긴다. 시작 전 준비는 [evaluation-checklist.md](evaluation-checklist.md) 2절을 따른다.

| 순서 | 시간 | 내용 | 말하는 사람 | 평가 항목 |
| --- | --- | --- | --- | --- |
| 1 | 2분 | 저장소와 규칙 | 팀장 | 1, 3 |
| 2 | 2분 | Issue → PR → 리뷰 | 팀장 | 1, 2 |
| 3 | 1분 | 브랜치 포인터 | 팀원1 | 과제 목표 1 |
| 4 | 3분 | 충돌 2종 | 팀원2(#1), 팀원1(#2) | 1, 2, 3 |
| 5 | 3분 | 트러블슈팅 4종 | 팀장, 팀원1, 팀원2 | 1, 2, 3 |
| 6 | 1분 | 결과물과 커밋 규칙 | 팀원1 | 2 |

## 1. 저장소와 규칙 (팀장, 2분) — GitHub 화면

| 보여 줄 것 | 말할 것 |
| --- | --- |
| README | "3명이 GitHub Flow로 작업했고, 결과물은 팀원별 유틸 함수 모음입니다. 선택 이유는 여기 세 줄입니다." |
| Settings → Branches | "main은 직접 push가 막혀 있고, PR과 승인 1명이 필요합니다. 관리자인 저도 예외가 아닙니다." |
| push 거부 캡처 | "실제로 push하면 이렇게 거부됩니다." |
| `docs/CONTRIBUTING.md` | "1·6·7절은 제가, 2·3절은 팀원1이, 4·5절은 팀원2가 각자 PR로 썼습니다." |

## 2. Issue → PR → 리뷰 (팀장, 2분) — GitHub 화면

- 리뷰 반영이 있는 PR(T5)을 열어 위에서 아래로 보여 준다: 본문의 `Closes #n`과 What/Why/How → Files changed의 줄 코멘트 → 답글 "abc1234에서 반영했습니다" → 반영 커밋 → Approve → Merge.
- 연결된 Issue가 자동으로 닫힌 것을 보여 준다.
- `SUBMISSION.md` 표를 열어 "팀원별 PR과 리뷰는 여기서 바로 찾을 수 있습니다"라고 말한다.
- 터미널에서 `python3 -m tools.check_progress --skip <번호>`를 실행해 세 사람 모두 기준을 넘는 것을 보여 준다.

## 3. 브랜치 포인터 (팀원1, 1분)

```bash
DEMO_PAUSE=1 scripts/demo_branch_pointer.sh
```

"브랜치는 커밋 해시 한 줄이 든 파일입니다. 브랜치를 만들면 같은 해시를 가진 파일이 하나 생기고, 커밋하면 지금 브랜치의 포인터만 움직입니다."

## 4. 충돌 2종 (3분)

먼저 실제 기록을 보여 주고, 필요하면 스크립트로 재현한다.

- 팀원2: `docs/conflict-resolution.md` 기록 #1과 해당 PR(T4). "팀원1과 제가 같은 줄을 다르게 고쳤습니다. `<<<<<<< HEAD`부터 `=======`까지가 제 브랜치, 그 아래가 main에 들어간 팀원1의 내용입니다. 팀원1과 이야기해서 형식은 팀원1 것을 쓰고, 제 의도는 `Closes`로 잇는다는 문장으로 남겼습니다."
- 팀원1: 기록 #2와 해당 PR(T9). "팀장이 폴더 이름을 바꾸는 동안 제가 그 안의 파일을 고쳤습니다. 파일 자체는 Git이 새 경로로 옮겨 줬지만 import 줄이 충돌했고, 한쪽만 고르면 테스트가 깨져서 둘을 합쳤습니다. 충돌 표시가 없는 파일도 grep과 테스트로 확인했습니다."

```bash
DEMO_PAUSE=1 scripts/demo_conflict.sh       # 시간이 남거나 재현을 요청받으면
```

## 5. 트러블슈팅 4종 (3분)

`docs/troubleshooting-log.md`를 열고 각자 자기 시나리오를 30~40초씩 말한다. 재현을 요청받으면 스크립트를 실행한다.

| 시나리오 | 말하는 사람 | 핵심 문장 |
| --- | --- | --- |
| amend | 팀장 | "push 전 마지막 커밋의 메시지를 고쳤습니다. 해시가 바뀌므로 push 뒤에는 쓰지 않습니다." |
| reset --soft | 팀원1 | "메모 파일까지 커밋해서 커밋만 취소했습니다. `git status`에 변경이 staged로 남아 있었습니다." |
| stash | 팀원2 | "작성 중에 리뷰 요청이 와서 작업을 치워 두고 다녀왔습니다. 새 파일이라 `-u`가 필요했습니다." |
| revert | 팀원2 | "이미 main에 병합되어 팀원들이 받은 커밋이라 reset 대신 revert로 되돌렸고, 이것도 PR을 거쳤습니다." |

```bash
DEMO_PAUSE=1 scripts/demo_troubleshooting.sh
```

## 6. 결과물과 커밋 규칙 (팀원1, 1분)

```bash
python3 -m unittest discover -s tests -t .
python3 -m tools.commit_lint "fix: bug fix"                              # FAIL 예시
python3 -m tools.commit_lint "feat: add clamp function to math utils"    # OK 예시
head -30 docs/git-log-graph.txt                                          # 병합 그래프
```

"커밋 규칙을 문서에만 두지 않고 commit-msg 훅으로 검사했습니다."

## 예상 돌발 상황

| 상황 | 대처 |
| --- | --- |
| 네트워크가 안 된다 | 1·2절은 캡처로 대신하고, 3~6절은 오프라인으로 그대로 한다 |
| 스크립트가 중간에 실패한다 | 출력 맨 위의 임시 폴더로 들어가 `git status`로 상태를 설명한다 |
| 담당이 아닌 사람에게 질문이 온다 | 그 사람이 답하고, 담당자가 실제 PR 화면을 열어 보탠다 |
| "rebase 대신 왜 merge인가" | "push한 브랜치를 rebase하면 강제 푸시가 필요합니다. merge는 일반 push로 끝납니다." |
| "이 초안 코드는 직접 썼는가" | "유틸 초안은 실습 재료로 받았고, 리뷰에서 지적된 검증과 테스트는 직접 추가했습니다. 해당 커밋은 이것입니다." |
