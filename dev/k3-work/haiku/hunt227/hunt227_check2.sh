#!/bin/sh
# hunt227_check2.sh (haiku, 27 Dec 2026): what the fixed walk_check needs before it is shared. 1. memcheck of the fixed product with its own text
# (lmx.lmx) beside it: the program must print its 66 lines and the invalid reads must be 0 (the first memcheck of this fix printed one line and
# exit 70: its text was not beside it, so its zero meant nothing). 2. the walk_check row of z227 on the fixed root, beside p227's row
# (fix227/row.tsv): the outputs of the two tools must be equal, or it is a finding. Usage in the room:
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_check2.sh
set -u
H=/tmp/k3-haiku-hunt
HERE=$(cd "$(dirname "$0")" && pwd)
HUNT226=$(cd "$HERE/../hunt226" && pwd)
CK=$H/root227fix
F=$H/fix227
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
[ -d "$CK" ] || { echo "no fixed root $CK (run hunt227_fixcheck.sh first)"; exit 2; }
[ -x "$F/walk_check/product/lmx" ] || { echo "no fixed product"; exit 3; }
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
rm -rf "$F/mem" && mkdir -p "$F/mem" || exit 2
cp "$F/walk_check/product/lmx.c" "$F/walk_check/product/lmx.lmx" "$F/mem/" || exit 2
( cd "$F/mem" && gcc -g -O0 $FL -o lmx lmx.c -latomic -lm ) || { echo "1. DEBUG BUILD FAILED"; exit 4; }
( cd "$F/mem" && ulimit -v $((4096 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 3000 valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file="$F/mem/valgrind.log" "$F/mem/lmx" ) > "$F/mem/run.out" 2> "$F/mem/run.err"
rc=$?
echo "1. memcheck of the fixed product: exit $rc ; output lines $(wc -l < "$F/mem/run.out") (66 expected) ; invalid reads $(grep -c 'Invalid read' "$F/mem/valgrind.log") ; $(grep 'ERROR SUMMARY' "$F/mem/valgrind.log" | tail -n 1)"
LMX_TOOL_PATH=$H/z227/lmx sh "$HUNT226/hunt_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/walk_check.lm2" WalkCheck "$F/z227walk" > "$F/z227walk.tsv" 2>&1
echo "2. z227 walk_check on the fixed root: $(cut -c1-200 "$F/z227walk.tsv")"
echo "   p227 walk_check on the fixed root: $(cut -c1-200 "$F/row.tsv")"
if cmp -s "$F/walk_check/run.out" "$F/z227walk/run.out"; then echo "3. outputs of p227 and z227 on the fixed root: equal"; else echo "3. outputs of p227 and z227 on the fixed root: DIFFERENT"; fi
echo "check2 done $(date '+%H:%M:%S')"
