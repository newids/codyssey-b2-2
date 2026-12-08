# 시연 스크립트 공통 함수. DEMO_PAUSE=1 이면 단계마다 Enter를 기다린다.
set -euo pipefail
BOLD=$'\033[1m'; CYAN=$'\033[36m'; GREEN=$'\033[32m'; RESET=$'\033[0m'

step()  { printf '\n%s== %s ==%s\n' "$BOLD" "$1" "$RESET"; }
note()  { printf '%s# %s%s\n' "$GREEN" "$1" "$RESET"; }
run()   { printf '%s$ %s%s\n' "$CYAN" "$*" "$RESET"; eval "$@"; }
pause() { if [ "${DEMO_PAUSE:-0}" = "1" ]; then read -r -p "(Enter) " _; fi; }

# as <이름> <명령...> : 해당 팀원 이름으로 커밋되도록 작성자 정보를 바꿔 실행
as() {
  local who="$1"; shift
  GIT_AUTHOR_NAME="$who" GIT_AUTHOR_EMAIL="$who@team.local" \
  GIT_COMMITTER_NAME="$who" GIT_COMMITTER_EMAIL="$who@team.local" run "$@"
}

new_sandbox() {
  SANDBOX="$(mktemp -d "${TMPDIR:-/tmp}/b2-2-demo.XXXXXX")"
  note "임시 저장소: $SANDBOX (실제 팀 저장소는 건드리지 않음)"
  cd "$SANDBOX"
  # 사용자 전역 훅/설정 영향 차단
  export GIT_CONFIG_GLOBAL=/dev/null
  export GIT_CONFIG_NOSYSTEM=1
  # 전역 설정을 껐으므로 기본 작성자를 지정한다 (as <이름>이 필요할 때 덮어쓴다)
  export GIT_AUTHOR_NAME=demo GIT_AUTHOR_EMAIL=demo@team.local
  export GIT_COMMITTER_NAME=demo GIT_COMMITTER_EMAIL=demo@team.local
}
