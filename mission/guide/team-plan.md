# B2-2 팀 수행 계획 (3인: 팀장, 팀원1, 팀원2)

미션 원문([../spec/B2-2.md](../spec/B2-2.md))의 요구사항을 3명이 나눠 수행하는 순서로 정리한 문서다. 원문과 다르게 읽히면 원문이 우선한다.

- 저장소: `newids/codyssey-b2-2` (개인 저장소, 원문의 **옵션 B**: Collaborator 초대)
- 세 사람 모두 이 문서를 먼저 읽고, 이어서 자기 역할 문서([leader.md](leader.md), [member1.md](member1.md), [member2.md](member2.md))를 따라 한다.
- 실제 GitHub에서 하기 전에 `scripts/rehearse_mission.sh`를 실행하면 아래 12개 작업이 로컬 임시 저장소에서 순서대로 재현된다.

---

## 1. 킥오프에서 정할 것 (30분)

| # | 결정 사항 | 이 계획의 기본값 | 이유 |
| --- | --- | --- | --- |
| 1 | 역할 | 저장소 주인이 팀장, 나머지가 팀원1·팀원2 | 보호 규칙 설정은 저장소 주인만 할 수 있다 |
| 2 | 브랜치에 쓰는 이름 | `leader`, `member1`, `member2` | 문서·스크립트가 이 이름을 쓴다. 바꾸려면 전부 같이 바꾼다 |
| 3 | 간단한 결과물 | (A) Python 유틸 함수 모음 | 충돌 실습 재료로 쓰기 좋다 |
| 4 | 병합 방식 | Create a merge commit만 허용 | 원문 예시 그래프와 같은 모양이 나오고 팀원별 커밋이 남는다 |
| 5 | 충돌 해결 방식 | 내 브랜치에 `main`을 merge | 강제 푸시가 필요 없다(원문 제약 "운영 안정성") |
| 6 | 연락 채널 | 팀 메신저 방 1개 | 충돌 공유, 리뷰 요청에 쓴다 |

킥오프에서 세 사람의 GitHub 아이디를 모은다. 팀장이 작업 T1에서 문서에 반영한다.

> 저장소가 Private이면 무료 플랜에서 브랜치 보호 규칙이 적용되지 않는다. Public으로 둔다.

---

## 2. 요구사항과 3인 팀의 충족 방법

### 2.1 팀원 1명이 채워야 하는 최소 기준

| 항목 | 기준 | 원문 | 이 계획에서 |
| --- | --- | --- | --- |
| PR 생성 및 병합 | 2개 이상 | 4.5 | 1인 4개 |
| 코드 리뷰 작성 | 2개 이상(남의 PR) | 4.5 | 순환 배정으로 1인 4개 |
| 리뷰 반영 | 내 PR에서 1회 이상 | 4.5 | 유틸 PR(T5~T7)에서 코멘트 → 수정 커밋 → 답글 |
| 트러블슈팅 기록 참여 | 시나리오 1개 이상, 이름·역할 표기 | 4.8 | 팀장 amend, 팀원1 reset --soft, 팀원2 stash·revert |
| 결과물 기여 커밋 | 1건 이상 | 4.10 | 각자 유틸 모듈 1개 이상 |
| Issue 생성 | 작업마다 1개, PR과 연결 | 4.3 | `scripts/create_my_issues.sh`로 각자 4개 |

### 2.2 팀 전체가 채워야 하는 기준

| 항목 | 기준 | 원문 | 이 계획에서 |
| --- | --- | --- | --- |
| 브랜치 보호 | 직접 push 금지, PR 병합만, 승인 1명 | 4.1 | 팀장이 `scripts/setup_github.sh` 실행 |
| 폴더 구성 | `README.md`, `docs/`, `src/`, `team/` | 4.1 | 이미 준비됨 |
| GitHub Flow 선택 이유 | 3줄 이내 | 4.2 | README와 CONTRIBUTING 1절 |
| 모든 PR | What/Why/How + `Closes #n` + 실질 코멘트 1개 + 상호작용 1회 | 4.5, 4.6 | PR 템플릿, 5절의 리뷰 규칙 |
| 충돌 해결 | 2회 이상, 그중 1회는 비자명 충돌 | 4.7 | #1 같은 hunk(T4), #2 이름 변경 vs 내용 수정(T9) |
| 트러블슈팅 | amend / reset --soft / revert / stash | 4.8 | T1, T6, T11, T7 |
| 문서 | CONTRIBUTING, conflict-resolution, troubleshooting-log, SUBMISSION | 2, 4.9 | 각 작업의 PR 안에서 채운다 |
| 히스토리 증빙 | `git log --oneline --graph --all` 결과 | 2 | T12에서 `scripts/export_git_log.sh` |

### 2.3 3명이라서 주의할 점

1. **본인 PR은 승인할 수 없다.** 리뷰어가 2명뿐이므로 한 명이 자리를 비우면 그 사람이 리뷰할 PR이 멈춘다. 리뷰 배정표(4절)를 지키고, 비는 날은 미리 알린다.
2. **트러블슈팅은 4종인데 사람은 3명이다.** 팀원2가 stash와 revert 두 개를 맡는다.
3. **리뷰 품질 기준은 "PR마다"다.** 팀원별 리뷰 2개를 채워도 실질 코멘트가 없는 PR이 하나라도 있으면 4.6을 어긴다.
4. **관리자는 보호 규칙을 우회할 수 있다.** 팀장(저장소 주인)이 실수로 `main`에 push하지 않도록 설정 스크립트가 관리자 우회를 막는다.
5. **`Closes #n`은 기본 브랜치로 가는 PR의 본문에 있어야 이슈를 닫는다.** 제목에 쓰면 동작하지 않는다.
6. **충돌은 기록이 남아야 한다.** 해결하기 전에 마커가 든 상태를 저장해 두지 않으면 문서에 쓸 내용이 없다.
7. **CONTRIBUTING은 분담 작성이 요구된다.** 한 사람이 다 쓰지 않는다(4.9).

---

## 3. 작업 12개와 순서

작업 1개 = Issue 1개 = 브랜치 1개 = PR 1개다. 작업 번호(T1~T12)는 이 문서 안에서만 쓰는 번호이고, 실제 Issue·PR 번호는 GitHub이 매긴다.

| 묶음 | 작업 | 담당 | 브랜치 | 내용 | 같이 하는 실습 | 리뷰어 |
| --- | --- | --- | --- | --- | --- | --- |
| A | T1 | 팀장 | `feature/leader-team-setup` | 문서에 팀 아이디 반영 | **amend** | 팀원1 |
| B | T2 | 팀장 | `feature/leader-contributing-strategy` | CONTRIBUTING 1·6·7절 | | 팀원1 |
| B | T3 | 팀원1 | `feature/member1-contributing-branch-commit` | CONTRIBUTING 2·3절 | 충돌 #1의 상대 | 팀원2 |
| B | T4 | 팀원2 | `feature/member2-contributing-pr-review` | CONTRIBUTING 4·5절 | **충돌 #1 해결** | 팀장 |
| C | T5 | 팀장 | `feature/leader-math-utils` | `math_utils` | 리뷰 반영, 보너스 rebase -i | 팀원1 |
| C | T6 | 팀원1 | `feature/member1-string-utils` | `string_utils` | 리뷰 반영, **reset --soft** | 팀원2 |
| C | T7 | 팀원2 | `feature/member2-list-utils` | `list_utils` | 리뷰 반영, **stash** | 팀장 |
| D | T8 | 팀장 | `feature/leader-rename-utils-package` | `src/utils` → `src/toolkit` | 충돌 #2의 상대 | 팀원1 |
| D | T9 | 팀원1 | `feature/member1-string-utils-snake-case` | `snake_case` 추가 | **충돌 #2 해결(비자명)** | 팀원2 |
| E | T10 | 팀원2 | `feature/member2-date-utils` | `date_utils` (되돌릴 커밋 포함) | | 팀장 |
| E | T11 | 팀원2 | `feature/member2-revert-day-first-format` | 병합된 커밋 되돌리기 | **revert** | 팀장 |
| F | T12 | 팀원1 | `feature/member1-submission-index` | `SUBMISSION.md`, git log 증빙 | | 팀원2 |

### 묶음별 진행 규칙

| 묶음 | 브랜치를 만드는 시점 | 병합 순서 | 주의 |
| --- | --- | --- | --- |
| A | 환경 준비 PR이 병합된 뒤 | T1 | 팀장이 먼저 저장소 설정(leader.md 1절)을 끝낸다 |
| B | **세 사람이 T1 병합 직후 같은 `main`에서 동시에** | T2 → T3 → T4 | 동시에 만들어야 충돌 #1이 생긴다. T4가 마지막에 충돌한다 |
| C | T4 병합 뒤, 세 사람 동시에 | 순서 무관 | 서로 다른 파일이라 충돌하지 않는다 |
| D | T5~T7이 모두 병합된 뒤, **팀장과 팀원1이 같은 `main`에서 동시에** | T8 → T9 | T9가 충돌한다. 팀원2는 이 묶음에서 T9를 리뷰한다 |
| E | T9 병합 뒤 | T10 → T11 | T10을 T8보다 먼저 시작하면 파일이 옛 경로(`src/utils`)에 생긴다 |
| F | T11 병합 뒤 | T12 | 마지막 PR |

충돌·트러블슈팅 기록은 **실습이 일어난 PR 안에서 같이 수정**한다. 문서 PR을 따로 만들면 그 PR끼리 다시 충돌한다.

---

## 4. 리뷰 배정

작성자의 다음 사람이 리뷰한다. 1인 4개씩 리뷰하게 되어 기준(2개)을 넘는다.

| 작성자 | 리뷰어 |
| --- | --- |
| 팀장 | 팀원1 |
| 팀원1 | 팀원2 |
| 팀원2 | 팀장 |

리뷰어가 할 일:

1. PR의 Files changed 탭에서 **줄에 직접** 코멘트를 단다. 코멘트는 질문, 대안 제안, 리스크 지적, 개선 제안 중 하나다.
2. 고칠 것이 있으면 "Request changes" 또는 "Comment"로 제출한다.
3. 작성자의 수정 커밋과 답글을 확인하고 "Approve"한다. "LGTM"만 남기고 승인하지 않는다.

코멘트 예시:

| 유형 | 예시 |
| --- | --- |
| 질문 | "`math_utils.py` 25행: 빈 리스트가 들어오면 ZeroDivisionError가 납니다. 의도한 동작인가요?" |
| 대안 제안 | "`sum(values) / len(values)` 대신 `statistics.fmean`을 쓰면 부동소수 오차가 줄어듭니다." |
| 리스크 지적 | "`chunk`에 음수 size가 들어오면 오류 없이 빈 리스트가 나와서 호출한 쪽이 실수를 알 수 없습니다." |
| 개선 제안 | "docstring 예시에 음수 케이스를 하나 더 넣으면 경계 동작이 분명해집니다." |

유틸 초안에는 리뷰어가 짚을 지점이 하나씩 일부러 빠져 있다([../materials/utils/README.md](../materials/utils/README.md)). 리뷰어는 먼저 코드를 읽고 자기 코멘트를 쓰되, 찾지 못하면 그 표를 참고한다.

---

## 5. PR 1개를 처리하는 공통 절차

모든 작업이 같은 절차를 따른다. 역할 문서에는 작업마다 달라지는 부분만 적혀 있다.

```bash
# 0) 처음 한 번: 저장소 받기, 커밋 메시지 검사 켜기, 내 Issue 4개 만들기
git clone https://github.com/newids/codyssey-b2-2.git && cd codyssey-b2-2
git config core.hooksPath .githooks
scripts/create_my_issues.sh <leader|member1|member2>

# 1) 최신 main에서 브랜치 생성
git switch main && git pull origin main
git switch -c feature/<이름>-<주제>

# 2) 작업 → 테스트 → 커밋
python3 -m unittest discover -s tests -t .
git add <파일>
git commit -m "<type>: <무엇을 어떻게>"

# 3) 원격에 올리고 PR 생성 (브라우저에 템플릿이 든 작성 화면이 열린다)
git push -u origin HEAD
gh pr create --web --base main
#    제목: "<type>: <작업 요약>" / 본문: "Closes #이슈번호", What, Why, How / Reviewers: 4절의 리뷰어

# 4) 리뷰 반영: 새 커밋으로 올린다(amend하지 않는다. 커밋이 남아야 증빙이 된다)
git commit -am "fix: <리뷰에서 지적된 내용>"
git push
#    코멘트에 "abc1234에서 반영했습니다" 답글 → Resolve conversation

# 5) 승인 후 작성자가 병합, 로컬 정리
gh pr merge --merge --delete-branch
git switch main && git pull origin main
```

리뷰 반영 증빙은 한 PR 안에 세 가지가 모두 보여야 한다: 리뷰어의 줄 코멘트, 그 코멘트를 반영한 추가 커밋, 작성자의 답글. 반영하지 않기로 했다면 이유를 답글로 남긴다. 이것도 상호작용으로 인정된다.

---

## 6. 시간 계획 (20시간)

| 구간 | 시간 | 내용 | 결과 |
| --- | --- | --- | --- |
| 1 | 2h | 학습 자료 읽기, 예행연습 스크립트 실행 | 전체 흐름 파악 |
| 2 | 2h | 킥오프, 저장소 설정(팀장), Issue 12개 생성, T1 | 보호 규칙, amend 기록 |
| 3 | 3h | T2~T4 동시 진행 | CONTRIBUTING 완성, 충돌 기록 #1 |
| 4 | 5h | T5~T7 동시 진행, 리뷰 주고받기 | 유틸 3개, 리뷰 반영, reset·stash 기록 |
| 5 | 3h | T8~T9 | 충돌 기록 #2 |
| 6 | 2h | T10~T11 | revert 기록 |
| 7 | 3h | T12, 점검 도구 실행, 평가 답변 연습 | 제출 |

구간 3과 5는 두 사람이 같은 시점의 `main`에서 브랜치를 만들어야 충돌이 생긴다. 같은 시간에 모여서 진행한다.

---

## 7. 제출 전 점검

```bash
python3 -m tools.check_progress --skip <환경 준비 PR 번호>    # 팀원별·PR별 기준, 보호 규칙, 남은 빈칸
python3 -m unittest discover -s tests -t .                     # main에서 테스트 통과
python3 -m tools.commit_lint --range $(git rev-list --max-parents=0 HEAD)..origin/main
```

- [ ] `main` 보호: 직접 push 거부, 승인 1명 필요, 관리자 우회 금지
- [ ] `CONTRIBUTING.md`에 5개 항목(브랜치, 커밋, PR, 리뷰, 충돌 흐름)이 모두 있고 "작성 예정"이 없다
- [ ] 모든 작업에 Issue가 있고 모든 PR 본문에 `Closes #n`, What/Why/How가 있다
- [ ] 모든 PR에 실질 코멘트 1개 이상과 작성자 답글(또는 수정 반영)이 있다
- [ ] 세 사람 모두: 병합된 PR 2개 이상, 남의 PR 리뷰 2개 이상, 리뷰 반영 1회 이상, 결과물 커밋 1건 이상
- [ ] 충돌 기록 2건(그중 1건 이상 비자명), 트러블슈팅 4종 기록, 기록마다 이름과 역할
- [ ] `SUBMISSION.md`에 `TODO`가 없고 팀원별 Issue/PR을 바로 찾을 수 있다
- [ ] `docs/git-log-graph.txt`가 있다

평가 당일 준비는 [../prep/evaluation-checklist.md](../prep/evaluation-checklist.md)를 본다.

---

## 8. 문제가 생겼을 때

| 증상 | 원인 | 조치 |
| --- | --- | --- |
| `main`에 push가 거부됨 | 보호 규칙이 정상 동작 중 | 브랜치를 만들어 PR로 올린다. 로컬 `main`은 `git reset --hard origin/main` |
| `main`에서 직접 커밋해 버림 | 브랜치 전환을 잊음 | `git switch -c feature/<이름>-<주제>`로 커밋을 옮긴 뒤 `main`을 `origin/main`으로 되돌린다 |
| Merge 버튼이 비활성 | 승인 없음, 미해결 대화, 또는 충돌 | PR 하단 목록에서 막힌 항목을 확인한다 |
| 승인했는데 다시 승인을 요구 | 새 커밋이 올라와 승인이 무효화됨 | 리뷰어가 다시 Approve |
| 이슈가 자동으로 닫히지 않음 | `Closes #n`이 제목에 있거나 오타 | PR 본문을 고치거나, 이슈를 수동으로 닫고 PR 링크를 남긴다 |
| 커밋이 거부됨(commit-msg) | 커밋 메시지가 규칙에 어긋남 | 출력된 사유대로 메시지를 고친다 |
| 충돌이 생겨야 하는데 안 생김 | 브랜치를 만든 시점이 서로 다름 | 뒤에 병합될 사람이 앞 PR 병합 **전의** `main`에서 브랜치를 만들었는지 확인한다 |
| 병합을 중간에 포기하고 싶음 | | `git merge --abort` |
| 커밋이 사라진 것 같음 | reset, rebase 실수 | `git reflog`에서 해시를 찾아 `git switch -c rescue <해시>` |
| 팀원 권한 오류(403) | 초대 수락 전 | 메일 또는 저장소 주소에서 초대를 수락한다 |
