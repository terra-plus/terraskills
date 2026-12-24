# Helpers for the check.sh files. They run in the workspace after the agent finished.
# $REPLY_FILE: final reply. $TOOLS_FILE: one JSON object per tool call.
check() { local name=$1; shift; if "$@" >/dev/null 2>&1; then echo "ok $name"; else echo "FAIL $name"; fi; }
not() { ! "$@"; }
said() { grep -qiE "$1" "$REPLY_FILE"; }
used() { grep -qE "$1" "$TOOLS_FILE"; }
