# 평가 준비물 체크리스트

평가 항목([../spec/B2-2-evaluation.md](../spec/B2-2-evaluation.md))의 항목 1은 저장소에 남은 기록으로 확인하고, 항목 2~4는 말로 설명한다. 이 문서는 평가 전에 갖춰야 할 것을 모은 것이다.

## 1. 평가 전날까지

### 저장소 기록 (항목 1의 8개 질문)

아래 명령 하나로 대부분을 확인할 수 있다.

```bash
git switch main && git pull origin main
python3 -m tools.check_progress --skip <환경 준비 PR 번호>
```

| # | 평가 질문 | 준비물 | 확인 방법 | 준비 담당 |
| --- | --- | --- | --- | --- |
| 1 | 팀 저장소 1개, 협업 권한 | Collaborators 화면 캡처 | Settings → Collaborators에 3명 | 팀장 |
| 2 | main 보호, PR로만 병합 | 보호 규칙 화면 캡처, push 거부 화면 캡처 | `check_progress`의 "main 보호 규칙" | 팀장 |
| 3 | PR과 이슈 연동 | 모든 PR 본문의 `Closes #n` | `check_progress`의 "이슈 연동" | 각자 |
| 4 | 팀원별 PR 2개 이상, SUBMISSION에 링크 | `SUBMISSION.md` 표 | `check_progress`의 "병합 PR" | 팀원1 |
| 5 | 팀원별 리뷰 2개 이상, 리뷰 반영 1회 | 리뷰 반영 PR 3개(T5, T6, T7)의 코멘트·커밋·답글 | `check_progress`의 "리뷰한 PR", "리뷰 받고 답한 PR" | 각자 |
| 6 | 충돌 기록 2회, 비자명 1회 이상 | `docs/conflict-resolution.md` 기록 #1, #2 | 마커, 명령, PR 링크가 실제 값인지 | 팀원2(#1), 팀원1(#2) |
| 7 | 트러블슈팅 4종, 팀원별 참여 | `docs/troubleshooting-log.md` 시나리오 1~4 | 시나리오마다 이름과 역할이 있는지 | 팀장(1), 팀원1(2), 팀원2(3, 4) |
| 8 | 문서 3종의 구조 | `docs/` 문서 3개 | `check_progress`의 "'작성 예정' 0개" | 각자 |

### 문서와 증빙 파일

- [ ] `SUBMISSION.md`에 `TODO`가 없다
- [ ] `docs/CONTRIBUTING.md`, `docs/conflict-resolution.md`, `docs/troubleshooting-log.md`에 "작성 예정"이 없다
- [ ] `docs/git-log-graph.txt`가 있다
- [ ] 캡처 3장: 보호 규칙 설정 화면, `git push origin main` 거부 화면, Collaborators 화면
- [ ] (보너스) `docs/history-cleanup.md`가 채워져 있고 `.github/CODEOWNERS`에 실제 아이디가 있다
- [ ] `main`에서 `python3 -m unittest discover -s tests -t .`가 통과한다
- [ ] 커밋 메시지 점검: `python3 -m tools.commit_lint --range $(git rev-list --max-parents=0 HEAD)..origin/main`

### 설명 준비 (항목 2~4의 14개 질문)

- [ ] 답변서([../answers/evaluation-answers.md](../answers/evaluation-answers.md))의 담당 표에서 내 질문을 확인했다
- [ ] 내 담당 질문마다 "우리 저장소의 어느 PR·문서를 보여 줄지"를 정했다
- [ ] 담당이 아닌 질문도 한 번씩 소리 내어 답해 봤다(평가자는 누구에게나 물을 수 있다)
- [ ] 세 사람이 모여 [demo-script.md](demo-script.md) 순서로 한 번 리허설했다

## 2. 평가 당일 시작 전

### 발표용 컴퓨터

```bash
python3 --version                                  # 3.10 이상
gh auth status
git switch main && git pull origin main
python3 -m unittest discover -s tests -t .
for s in scripts/demo_*.sh; do "$s" >/dev/null && echo "OK $s"; done
```

### 브라우저에 미리 열어 둘 탭

| 순서 | 화면 | 보여 줄 것 |
| --- | --- | --- |
| 1 | 저장소 첫 화면 | README, 폴더 구조 |
| 2 | Settings → Branches (팀장 계정) | 보호 규칙 |
| 3 | `SUBMISSION.md` | 팀원별 Issue/PR/리뷰 표 |
| 4 | 리뷰 반영이 있는 PR 1개(T5 권장) | `Closes #n`, What/Why/How, 줄 코멘트, 답글, 반영 커밋, 승인 |
| 5 | 충돌 해결 PR 1개(T9 권장) | 병합 커밋, 기록 문서 변경 |
| 6 | revert PR(T11) | Revert 커밋 |
| 7 | Insights → Network | 브랜치 그래프 |
| 8 | Issues (Closed) | PR로 닫힌 이슈 |

### 역할 분담

| 역할 | 평가에서 맡는 것 |
| --- | --- |
| 팀장 | 진행, 저장소 설정과 보호 규칙 설명, 화면 조작 |
| 팀원1 | 충돌 #2, reset --soft, `SUBMISSION.md` 설명 |
| 팀원2 | 충돌 #1, stash, revert 설명 |

## 3. 자주 놓치는 것

| 놓치는 것 | 결과 | 예방 |
| --- | --- | --- |
| 실질 코멘트 없이 승인한 PR이 하나 있다 | 4.6 미충족 | `check_progress`의 PR별 표에서 "실질 코멘트" 확인 |
| 리뷰를 수정 커밋으로만 반영하고 답글이 없다 | 상호작용 증빙이 약하다 | 답글에 반영 커밋 해시를 적는다 |
| 충돌 기록에 마커가 없다 | "재현 가능한 기록"이 아니다 | 해결 전에 `git diff`를 저장한다 |
| 트러블슈팅 기록에 이름만 있고 역할이 없다 | 4.8 미충족 | "팀장(수행·기록), 팀원1(검토)"처럼 쓴다 |
| 기록의 해시·출력이 작성 예시 그대로다 | 실제로 수행했는지 알 수 없다 | 자기 터미널의 출력으로 바꾼다 |
| 보호 규칙 화면을 팀장만 볼 수 있다 | 평가 때 보여 주지 못한다 | 미리 캡처해 둔다 |
