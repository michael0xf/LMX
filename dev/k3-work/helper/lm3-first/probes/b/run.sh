#!/bin/sh
# run.sh CASE NAME (helper, 25 December 2026): runs the runner CASE/product/lmx on the text probes/b/NAME.lm2. The path of the text goes
# to standard input as one word, as 3-run.sh does. The outputs are beside the text: NAME.<case folder name>.out, .err and .code.
C=${1:?the case folder, under /tmp}
N=${2:?the probe name}
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first/probes/b
L=$(basename "$C")
[ -x "$C/product/lmx" ] || { echo "no built runner: $C/product/lmx" >&2; exit 2; }
[ -f "$P/$N.lm2" ] || { echo "no text: $P/$N.lm2" >&2; exit 2; }
cd "$C" || exit 2
ulimit -v $((1212 * 1024))
printf '%s\n' "$P/$N.lm2" | timeout 120 "$C/product/lmx" > "$P/$N.$L.out" 2> "$P/$N.$L.err"
rc=$?
echo "$rc" > "$P/$N.$L.code"
echo "exit $rc"
echo "--- stdout:"; cat "$P/$N.$L.out"
echo "--- stderr:"; cat "$P/$N.$L.err"
