#!/usr/bin/env bash
# 제출용 히스토리 증빙 생성 → docs/git-log-graph.txt  (모든 PR 병합 후 실행)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
git fetch --all --prune -q
{
  echo "# git log --oneline --graph --all"
  echo "# 생성: $(date '+%Y-%m-%d %H:%M')"
  echo
  git log --oneline --graph --all --decorate
} > docs/git-log-graph.txt
echo "docs/git-log-graph.txt 생성 ($(wc -l < docs/git-log-graph.txt) 줄)"
