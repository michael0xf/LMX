#!/bin/sh
# hunt227_memcheck.sh (haiku, 27 Dec 2026; Opus, 27 Dec: whose memory are the unreadable form names?): memcheck of the walk_check product of p227.
# The same C as the table's product, built again with gcc -g -O0 (the same defines; file and line in the reports), run under valgrind memcheck
# with --track-origins=yes and --num-callers=30, in the environment of hunt_row.sh. The report is made by hunt227_memreport.py.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_memcheck.sh
set -u
H=/tmp/k3-haiku-hunt
CK=$H/root227
W=$H/memcheck227
SRC=$H/one/p227/walk_check/product
HERE=$(cd "$(dirname "$0")" && pwd)
rm -rf "$W"
mkdir -p "$W" || exit 2
cp "$SRC/lmx.c" "$W/lmx.c" || { echo "NO PRODUCT C"; exit 3; }
# the program reads its own text beside it (lmx.lmx), as the product in the table does: without it the run refuses at once (27 Dec, the first
# memcheck did exactly that: 0 invalid reads from a run that never printed)
cp "$SRC/lmx.lmx" "$W/lmx.lmx" || { echo "NO PRODUCT TEXT"; exit 3; }
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
( cd "$W" && gcc -g -O0 $FL -o lmx lmx.c -latomic -lm ) || { echo "DEBUG BUILD FAILED"; exit 4; }
echo "debug build: $(wc -c < "$W/lmx") bytes, sha16 $(sha256sum "$W/lmx" | cut -c1-16)"
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
( cd "$W" && ulimit -v $((4096 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 3000 valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file="$W/valgrind.log" "$W/lmx" ) > "$W/run.out" 2> "$W/run.err"
echo "valgrind exit $? ; invalid reads: $(grep -c 'Invalid read' "$W/valgrind.log" 2>/dev/null) ; output lines: $(wc -l < "$W/run.out") (the walk prints 66; a run that refused prints 1)"
python3 -I -B "$HERE/hunt227_memreport.py" "$W/valgrind.log" "$W/memcheck.txt" || echo "REPORT FAILED"
echo "memcheck done $(date '+%H:%M:%S')"
