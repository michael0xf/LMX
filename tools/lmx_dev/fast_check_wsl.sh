#!/bin/bash
# tools/lmx_dev/fast_check_wsl.sh — generations_wsl.sh started detached inside the VM, so that nothing on Windows holds or reaps it: the ready tool of
# /home/mtk/k3-tool translates the changed sources, three products, the fixed point; then the acceptance where cases are named, or `all`.
# Usage (in the VM): bash fast_check_wsl.sh NAME CHECKOUT [TOOL] [all | <case> …]     TOOL: a folder with lmx and lmx.lmx, or `-`
# Out: /tmp/k3-coder-fast-NAME (new; its owner deletes it when it is read), the log /tmp/k3-coder-fast-NAME/log, its last line FAST-DONE.
NAME="${1:-}"; T="${2:-}"; TOOL="${3:--}"; [ "$TOOL" = - ] && TOOL=/home/mtk/k3-tool; F=/tmp/k3-coder-fast-$NAME
[ -n "$NAME" ] && [ -d "$T/lmx-dev/kernel-3" ] || { sed -n '4,5p' "$0"; exit 2; }
if [ "${FAST_GO:-}" != 1 ]; then
    mkdir "$F" || exit 2
    FAST_GO=1 setsid nohup bash "$0" "$@" > "$F/log" 2>&1 < /dev/null &
    sleep 0.3; echo "started: $F/log"; exit 0
fi
[ "$#" -gt 3 ] && shift 3 || set --
LMX_GENERATIONS_FROM_BINARY="$TOOL/lmx" sh "$(dirname "$0")/generations_wsl.sh" "$T" "$F/generations" "$@"
echo "exit $?"
echo FAST-DONE
