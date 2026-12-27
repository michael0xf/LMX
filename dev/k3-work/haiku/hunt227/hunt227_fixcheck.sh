#!/bin/sh
# hunt227_fixcheck.sh (haiku, 27 Dec 2026): the FIXED walk_check on the 227 root. The fixed test (walk-check-names/walk_check.lm2, made by make_fix.py:
# the form names are copied when they are taken and freed at the end) replaces the test in a copy of the root; the other files of the copy are hard
# links to the root. In fix227/: 1. the row through the tool p227 as hunt_row.sh runs it; 2. two more runs of its product, the three outputs
# compared; 3. a debug build (gcc -g -O0, the switches of memcheck227) under valgrind memcheck: invalid reads must be 0; 4. the output against the
# unfixed product (rep227/p227/1) on every line but the two form-name lines (20 and 44).
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_fixcheck.sh
set -u
H=/tmp/k3-haiku-hunt
HERE=$(cd "$(dirname "$0")" && pwd)
HUNT226=$(cd "$HERE/../hunt226" && pwd)
FIXED="$HERE/../walk-check-names/walk_check.lm2"
CK=$H/root227fix
F=$H/fix227
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
rm -rf "$CK" "$F"
cp -al "$H/root227" "$CK" || exit 2
rm -f "$CK/lmx-dev/kernel-3/tests/walk_check.lm2" && cp "$FIXED" "$CK/lmx-dev/kernel-3/tests/walk_check.lm2" || exit 2
mkdir -p "$F" || exit 2
LMX_TOOL_PATH=$H/p227/lmx sh "$HUNT226/hunt_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/walk_check.lm2" WalkCheck "$F/walk_check" > "$F/row.tsv" 2>&1
echo "1. row: $(cut -c1-200 "$F/row.tsv")"
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
P="$F/walk_check/product/lmx"
[ -x "$P" ] || { echo "no fixed product"; exit 3; }
for i in 1 2 3; do
  R="$F/run$i"
  mkdir -p "$R" || exit 2
  ( cd "$R" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 300 "$P" ) > "$R/run.out" 2> "$R/run.err"
  rc=$?
  echo "2. run$i exit $rc lines $(wc -l < "$R/run.out") sha16 $(sha256sum "$R/run.out" | cut -c1-16)"
done
echo "   names: $(sed -n '20p;44p' "$F/run1/run.out" | cat -v | tr '\n' ' ')"
for i in 2 3; do
  if cmp -s "$F/run1/run.out" "$F/run$i/run.out"; then echo "   run1 = run$i: yes"; else echo "   run1 = run$i: NO"; fi
done
sed '20d;44d' "$F/run1/run.out" > "$F/a.txt"
sed '20d;44d' "$H/rep227/p227/1/run.out" > "$F/b.txt"
if cmp -s "$F/a.txt" "$F/b.txt"; then echo "4. equal to the unfixed product on every line but 20 and 44: yes"; else echo "4. equal to the unfixed product on every line but 20 and 44: NO"; fi
mkdir -p "$F/mem" || exit 2
cp "$P.c" "$F/mem/lmx.c" 2>/dev/null || cp "$F/walk_check/product/lmx.c" "$F/mem/lmx.c" || exit 2
( cd "$F/mem" && gcc -g -O0 $FL -o lmx lmx.c -latomic -lm ) || { echo "3. DEBUG BUILD FAILED"; exit 4; }
( cd "$F/mem" && ulimit -v $((4096 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 3000 valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file="$F/mem/valgrind.log" "$F/mem/lmx" ) > "$F/mem/run.out" 2> "$F/mem/run.err"
rc=$?
echo "3. memcheck of the fixed product: exit $rc ; invalid reads $(grep -c 'Invalid read' "$F/mem/valgrind.log" 2>/dev/null) ; $(grep 'ERROR SUMMARY' "$F/mem/valgrind.log" | tail -n 1) ; output lines $(wc -l < "$F/mem/run.out")"
echo "fixcheck done $(date '+%H:%M:%S')"
