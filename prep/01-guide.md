# B2-2 수행 가이드 (요약판)

자세한 설명은 [../MISSION-GUIDE.md](../MISSION-GUIDE.md). 여기서는 순서와 체크만 본다.

## 준비된 것 / 팀이 해야 할 것

| 이미 준비됨 (이 저장소) | 팀이 실제로 해야 함 (GitHub 기록이 필요) |
| --- | --- |
| 폴더 구조, 유틸 함수 4종 + 테스트 32개 | 팀원 초대, 보호 규칙 적용 |
| CONTRIBUTING / 충돌 / 트러블슈팅 문서 초안 | Issue 12개, PR 12개, 리뷰·답글 |
| PR·이슈 템플릿, CODEOWNERS, 커밋 검사 훅 | 충돌 2회를 **실제 PR에서** 재현·해결 |
| 시연 스크립트 3종, 보호 규칙 설정 스크립트 | 문서의 `TODO`를 실제 링크·해시로 교체 |

> 혼자서는 완료할 수 없다. 본인 PR은 본인이 승인할 수 없고, "팀원별 기준"은 각자의 계정 기록으로 판정된다.

## 순서

1. **킥오프(30분)**: 팀원 이름·GitHub ID 확정 → `README.md`, `team/`, `CODEOWNERS`의 `<…-id>` 교체 목록 작성
2. **저장소 설정(저장소 주인)**
   ```bash
   gh api -X PUT repos/newids/codyssey-b2-2/collaborators/<id> -f permission=push   # 팀원마다
   scripts/setup_github.sh newids/codyssey-b2-2                                     # 보호 규칙 + merge commit만
   git push origin HEAD:main   # 거부되면 정상 (보호 규칙 확인용, 빈 커밋으로 테스트)
   ```
3. **Issue 12개 생성** — 배분표는 MISSION-GUIDE 3.2절
4. **PR 1(kim)**: 이 저장소의 준비물을 `feature/kim-project-skeleton`으로 올림. 단 `docs/CONTRIBUTING.md`의 2~6절은 비워 두고 lee/park/choi가 PR 2~4로 채운다(분담 작성 증빙)
5. **PR 2~4 동시 진행 → 충돌 #1** (lee·park가 같은 섹션의 같은 줄을 각자 수정)
6. **PR 5~8 유틸 함수** — 각자 자기 모듈을 PR로. 이 중 amend(kim)·reset --soft(lee)·stash(park) 실습
7. **PR 9~10 → 충돌 #2** (kim 폴더 이름 변경 vs lee 내용 수정)
8. **PR 11 revert**(choi)
9. **보너스**: rebase -i(park), CODEOWNERS
10. **PR 12 제출**: `scripts/export_git_log.sh` → `SUBMISSION.md` 링크 채우기

## PR 1개 사이클

```bash
git switch main && git pull
git switch -c feature/<이름>-<주제>
# 작업 → 테스트
python3 -m unittest discover -s tests -t .
git commit -m "feat: <무엇을 어떻게>"
git push -u origin HEAD
gh pr create --fill --body-file .github/PULL_REQUEST_TEMPLATE.md   # 본문의 Closes #n 채우기
# 리뷰 코멘트 → 수정 커밋 → "abc1234에서 반영" 답글 → Resolve → 승인 → Merge(merge commit)
```

## 제출 전 체크

- [ ] 팀원 4명 모두: PR 병합 2+, 남의 PR 리뷰 2+, 리뷰 반영 1+, 결과물 커밋 1+, 트러블슈팅 기록 1+
- [ ] 모든 PR: What/Why/How + `Closes #n` + 실질 코멘트 1+ + 작성자 답글 1+
- [ ] 충돌 기록 2개(그중 비자명 1개 이상), 트러블슈팅 4종
- [ ] `grep -rn TODO SUBMISSION.md docs/` 결과 없음
- [ ] `python3 -m tools.commit_lint --range <첫커밋>..origin/main` 전부 OK
- [ ] `docs/git-log-graph.txt` 커밋됨
