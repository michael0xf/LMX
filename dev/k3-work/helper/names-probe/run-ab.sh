#!/bin/sh
# run-ab.sh (helper, 22 December 2026): experiment A+B, one translation, run after run-names.sh has made build/a.c.
# It appends to the same log as run-names.sh. Same flags, same memory rule, same sha check against 01c875.
#   sh run-ab.sh WORK RUN_FOLDER
W=$1
R=$2
HERE=$(cd "$(dirname "$0")" && pwd)
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIMIT=1241088
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
mkdir -p "$W/bin" "$W/out"
python3 "$HERE/make_ab.py" "$W/build/a.c" "$W/build/ab.c" || { say "make_ab failed"; exit 1; }
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/ab" "$W/build/ab.c" "$ATOMIC" > "$W/build/ab.out" 2>&1
code=$?
say "compile ab exit=$code"
[ -x "$W/bin/ab" ] || exit 1
while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
mkdir -p "$W/out/ab"
say "start ab load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
( cd "$W/out" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/out/ab.time" timeout 900 "$W/bin/ab" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/out/ab" > "$W/out/ab.out" 2> "$W/out/ab.err" )
code=$?
say "end ab exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/out/ab.time" 2>/dev/null)] C=$(wc -c < "$W/out/ab/lmx.c" 2>/dev/null) sha=$(sha256sum "$W/out/ab/lmx.c" 2>/dev/null | cut -c1-16) load=$(cut -d' ' -f1-3 /proc/loadavg)"
say "ab done"
