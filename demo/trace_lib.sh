# scripts/_demo_lib.sh를 그대로 불러온 뒤, 명령마다 결과와 Git 상태를 기록하도록 출력 함수만 바꾼다.
# demo/trace.py가 시연 스크립트의 임시 사본 옆에 이 파일을 놓고 실행한다. 원래 스크립트는 고치지 않는다.
source "$(dirname "$0")/_real_lib.sh"

# 커밋 시각을 고정해 언제 실행해도 해시가 같게 한다
TRACE_CLOCK=1780000000
tick() { TRACE_CLOCK=$((TRACE_CLOCK + 60)); export GIT_AUTHOR_DATE="$TRACE_CLOCK +0900" GIT_COMMITTER_DATE="$TRACE_CLOCK +0900"; }
record() { python3 "$TRACE_SNAPSHOT" "$@" >> "$TRACE_LOG"; }

step()  { record step "$1"; }
# 임시 폴더 경로는 실행할 때마다 달라지므로 남기지 않는다
note()  { case "$1" in "임시 저장소:"*) ;; *) record note "$1" ;; esac; }
pause() { :; }
run() {
  tick
  eval "$@" > "$TRACE_OUTPUT" 2>&1
  record run "$*" "$TRACE_OUTPUT" "${GIT_AUTHOR_NAME:-}"
}
