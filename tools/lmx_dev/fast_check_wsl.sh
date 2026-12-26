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
WHOLE=0; [ "${1:-}" = all ] && WHOLE=1
LMX_GENERATIONS_FROM_BINARY="$TOOL/lmx" sh "$(dirname "$0")/generations_wsl.sh" "$T" "$F/generations" "$@"
gen_code=$?
bad=0
if [ "$WHOLE" = 1 ]; then
    # the judge of the whole table, after the acceptance: own_judge.lm3, its runner built once from tools/lm3 by the generation-3 tool (as the prepare
    # program is). When the runner does not build, the shell's judge runs and a line says so. A wrong row makes the exit code red and is named.
    ACC="$F/generations/acceptance"; CASES="$T/tools/lmx_dev/acceptance_cases.tsv"; JT="$F/generations/b/3/lmx"
    if [ -x "$JT" ] && [ -f "$ACC/results.tsv" ] && [ -f "$CASES" ] && LM3_SOURCES="$T" sh "$T/tools/lm3/build.sh" "$JT" "$F/own-judge-runner" > "$F/own-judge-build.log" 2>&1 && [ -x "$F/own-judge-runner" ]; then
        printf '%s\n%s\n%s\n' "$T/tools/lm3/own_judge.lm3" "$ACC" "$CASES" | "$F/own-judge-runner" > "$F/own-judge.raw" 2> "$F/own-judge.err"
        jc=$?
        tr -d '\r' < "$F/own-judge.raw" > "$F/own-judge.txt"
        val=$(tail -n 1 "$F/own-judge.txt")
        grep '^own ' "$F/own-judge.txt" | sed 's/^/own-judge (lm3): /'
        sed '$d' "$F/own-judge.txt" | grep -v '^own ' | head -n 20
        echo "own-judge (lm3): runner exit $jc, value $val"
        [ "$jc" = 0 ] && [ "$val" = 0 ] || bad=1
    else
        echo "own-judge: the runner did not build (see $F/own-judge-build.log); the shell's judge runs instead"
        sh "$T/tools/lmx_dev/own_judge.sh" "$ACC" "$CASES" > "$F/own-judge-shell.out" 2> "$F/own-judge-shell.err"
        sc=$?
        grep '^own ' "$F/own-judge-shell.out" | sed 's/^/own-judge (shell): /'
        grep -v '^own ' "$F/own-judge-shell.out" | head -n 20
        echo "own-judge (shell): exit $sc"
        [ "$sc" = 0 ] || bad=1
    fi
fi
if [ "$gen_code" = 0 ] && [ "$bad" = 0 ]; then code=0; else code=1; fi
echo "exit $code"
echo FAST-DONE
exit "$code"
