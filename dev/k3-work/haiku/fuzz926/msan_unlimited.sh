#!/bin/sh
# msan_unlimited.sh (haiku, 27 December 2026): the MemorySanitizer binary of program 926 (built by msan_product.sh into msan926/msan) run
# with an unlimited stack and no core files. The first run dumped core (exit 139, "the monitored command dumped core") before any answer:
# the program is large (167 thousand lines of C), and MemorySanitizer's frames are larger than the plain ones, so an 8 MB stack may be too small.
# The answers are compared with Opus's expected file as one.sh compares them. Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
V=/tmp/k3-haiku-analysis/msan926
EXP=/tmp/k3-opus-fuzz225d/build/cloud-fable-1/run-2-900-30/926/p.expect
cd "$V" || exit 2
[ -x ./msan ] || { echo "no msan binary in $V"; exit 2; }
rm -f core core.* 2>/dev/null
ulimit -c 0
ulimit -s unlimited
echo "stack limit now: $(ulimit -s)"
echo -3 | timeout 900 ./msan > msan-unlim.out 2> msan-unlim.err
echo "msan with unlimited stack: exit $? at $(date '+%H:%M:%S')"
echo "answers: $(wc -l < msan-unlim.out) lines; expected: $(wc -l < "$EXP") lines"
awk 'NR == FNR { want[$1] = $2; next } $1 == "c" && ($2 in want) { n++; if ($3 == want[$2]) s++; else bad = bad " " $2 } END { printf "copy C right %d of %d; wrong:%s\n", s + 0, n + 0, bad }' "$EXP" msan-unlim.out
echo "--- MemorySanitizer reports: $(grep -c 'WARNING: MemorySanitizer' msan-unlim.err)"
echo "--- first lines of the error file:"
head -n 12 msan-unlim.err | cut -c1-220
echo "(end)"
