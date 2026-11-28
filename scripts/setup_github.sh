#!/usr/bin/env bash
# 저장소 주인이 1회 실행: main 보호 규칙 + 병합 방식.  사용: scripts/setup_github.sh owner/repo
# 주의: 무료 플랜 Private 저장소에서는 보호 규칙이 적용되지 않는다(Public 유지).
set -euo pipefail
REPO="${1:?사용법: $0 owner/repo}"

echo "== main 보호: 직접 push 금지, PR 필수, 승인 1명, 관리자도 예외 없음 =="
gh api -X PUT "repos/$REPO/branches/main/protection" --input - <<'JSON' >/dev/null
{
  "required_status_checks": null,
  "enforce_admins": true,
  "required_pull_request_reviews": {
    "required_approving_review_count": 1,
    "dismiss_stale_reviews": true
  },
  "required_conversation_resolution": true,
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
JSON

echo "== 병합 방식: merge commit만 허용, 병합 후 브랜치 자동 삭제 =="
gh api -X PATCH "repos/$REPO" -F allow_merge_commit=true -F allow_squash_merge=false \
  -F allow_rebase_merge=false -F delete_branch_on_merge=true >/dev/null

echo "== 확인 =="
gh api "repos/$REPO/branches/main/protection" --jq \
  '{approvals: .required_pull_request_reviews.required_approving_review_count,
    enforce_admins: .enforce_admins.enabled,
    force_push: .allow_force_pushes.enabled}'
