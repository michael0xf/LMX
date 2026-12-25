#!/bin/sh
# run-c.sh CASE NAME... (helper, 25 December 2026): runs the runner CASE/product/lmx (under /tmp, the export of 1-export.sh) on each text of probes/c/,
# one after another inside the one room run that calls this script. The text's path goes to standard input as one word (echo PATH | product), and
# N2.path is the exception: its own content is the path given. Beside each text, named with its case: NAME.CASE.out (stdout), NAME.CASE.err (stderr)
# and NAME.CASE.code (exit code), so that the results of two products of one text keep apart.
C=${1:?the case folder name, for example case-lm3c}
shift
[ $# -ge 1 ] || { echo "usage: run-c.sh CASE NAME..." >&2; exit 2; }
P=${PROBES:-/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first/probes/c}
ROOT=${ROOT:-/tmp/k3-helper-lm3-217-20261225-190030}
BIN=$ROOT/$C/product/lmx
[ -x "$BIN" ] || { echo "no built runner: $BIN" >&2; exit 2; }
cd "$ROOT/$C" || exit 2
ulimit -v $((1212 * 1024))
for n in "$@"; do
    echo "===== probe $n ($C) ====="
    if [ "$n" = N2.path ]; then
        path=$(cat "$P/$n")
    else
        path="$P/$n"
    fi
    printf '%s\n' "$path" | timeout 120 "$BIN" > "$P/$n.$C.out" 2> "$P/$n.$C.err"
    rc=$?
    echo "$rc" > "$P/$n.$C.code"
    echo "exit $rc, stdout $(wc -c < "$P/$n.$C.out") bytes, stderr $(wc -c < "$P/$n.$C.err") bytes"
    echo "--- stdout:"; cat "$P/$n.$C.out"
    echo "--- stderr:"; cat "$P/$n.$C.err"
done
echo "run-c done: $C $*"
