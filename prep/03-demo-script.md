# 시연 대본 (약 10분)

모든 스크립트는 임시 폴더에 새 저장소를 만들어 실행하므로 팀 저장소를 건드리지 않는다.
`DEMO_PAUSE=1`을 붙이면 단계마다 Enter를 눌러 넘긴다.

## 0. 사전 점검 (시연 전날)

```bash
python3 --version                                  # 3.10 이상
python3 -m unittest discover -s tests -t .         # Ran 32 tests ... OK
for s in scripts/demo_*.sh; do $s >/dev/null && echo "OK $s"; done
gh auth status
```
브라우저 탭 미리 열기: 저장소 메인, Settings → Branches, PR 목록(Closed), 리뷰가 있는 PR 1개, Issue 목록.

## 1. 저장소와 규칙 (2분) — GitHub 화면

| 보여줄 것 | 말할 것 |
| --- | --- |
| README | "GitHub Flow, 선택 이유 3줄, 결과물은 팀원별 유틸 함수" |
| Settings → Branches | "main 직접 push 금지, PR만, 승인 1명, 관리자도 예외 없음" |
| 터미널 `git push origin HEAD:main` 거부 화면 | "보호 규칙이 실제로 동작한다" |
| `docs/CONTRIBUTING.md` | "브랜치·커밋·PR·리뷰·충돌 흐름을 4명이 나눠 썼다" |

## 2. Issue → PR → 리뷰 (2분) — GitHub 화면

- PR 하나를 열어 순서대로: 본문 `Closes #n`, What/Why/How → Files changed의 라인 코멘트 → 작성자 답글 "abc1234에서 반영" → 반영 커밋 → Approve → Merge
- Issue가 자동으로 닫힌 것 확인
- `SUBMISSION.md` 표에서 "팀원별 PR/리뷰를 한눈에" 보여주기

## 3. 브랜치 포인터 (1분)

```bash
DEMO_PAUSE=1 scripts/demo_branch_pointer.sh
```
"브랜치는 해시 한 줄짜리 파일이다. 커밋하면 지금 브랜치 포인터만 움직인다."

## 4. 충돌 2종 (2분)

```bash
DEMO_PAUSE=1 scripts/demo_conflict.sh
```
- #1 마커가 나오면 멈추고: "`HEAD`~`=======`가 내 쪽, `=======`~`>>>>>>>`가 들어오는 쪽. 둘 다 살려 합쳤다."
- #2 `git status`에서 멈추고: "`R` 줄 — 이름 변경은 Git이 따라갔지만, import 줄은 충돌. 새 경로 + 새 함수 둘 다 반영했다."
- 이어서 `docs/conflict-resolution.md`의 실제 팀 기록 보여주기

## 5. 트러블슈팅 4종 (2분)

```bash
DEMO_PAUSE=1 scripts/demo_troubleshooting.sh
```
- amend: "해시가 바뀐다 → push 전에만"
- reset --soft: "`git status`에 변경이 staged로 남아 있다"
- revert: "원래 커밋과 Revert 커밋이 둘 다 남는다 → 공유 브랜치에서 안전"
- stash: "작업 트리가 비었다가 pop으로 돌아온다"

## 6. 결과물과 커밋 규칙 (1분)

```bash
python3 -m unittest discover -s tests -t .
python3 -m tools.commit_lint "fix: bug fix"                      # FAIL 예시
python3 -m tools.commit_lint "feat: add clamp function to math utils"   # OK 예시
cat docs/git-log-graph.txt | head -30                            # 병합 그래프
```
"규칙을 문서로만 두지 않고 commit-msg 훅으로 강제했다."

## 예상 돌발 상황

| 상황 | 대처 |
| --- | --- |
| 네트워크 안 됨 | 2절은 스크린샷으로, 3~6절은 오프라인으로 그대로 가능 |
| 스크립트 중간 실패 | 출력 맨 위 임시 폴더 경로로 들어가 `git status`로 상태 설명 |
| "rebase 대신 왜 merge?" 질문 | 강제 푸시 없이 해결 가능 → 제약 사항(운영 안정성) 준수 |
