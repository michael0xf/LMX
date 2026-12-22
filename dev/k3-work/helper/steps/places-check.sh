#!/bin/sh
# places-check.sh (helper, 22 December 2026): the check build of the list of the places (step 4, first stage). TinyCC compiles
# WORK/gen2/lmx.c (generation 2 of a places tree, made by gen-c.sh) into a tool; the tool translates the BASE tree with the
# environment variable LMX_PLACES_CHECK set, so that the check of each container runs (state_places_check). The product is
# written to WORK/out/lmx.c (it must equal the product of the base without the variable), and the difference lines go to
# WORK/out/stderr.txt. One translation: waits for free memory >= 1500 MiB, ulimit -v 1212 MiB, timeout 900 s.
# usage: sh places-check.sh WORK BASE_TAR
W=$1
BASE_TAR=$2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIMIT=1241088
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
mkdir -p "$W/tree" "$W/bin" "$W/out"
: > "$LOG"
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
tar -xf "$BASE_TAR" -C "$W/tree" || { say "STOP: base.tar does not extract"; exit 1; }
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/tool" "$W/gen2/lmx.c" "$ATOMIC" > "$W/bin/tool.out" 2>&1
ccode=$?
say "compile the tool of gen2 exit=$ccode warnings=$(grep -c warning "$W/bin/tool.out")"
[ "$ccode" -eq 0 ] && [ -x "$W/bin/tool" ] || { say "STOP: the tool of gen2 does not compile"; exit 1; }
while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
say "start check (LMX_PLACES_CHECK=1) load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
( cd "$W/out" && ulimit -v $LIMIT && exec env LMX_PLACES_CHECK=1 /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/out/check.time" timeout 900 "$W/bin/tool" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/out" > "$W/out/stdout.txt" 2> "$W/out/stderr.txt" )
code=$?
say "end check exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/out/check.time" 2>/dev/null)] product C=$(wc -c < "$W/out/lmx.c" 2>/dev/null) sha=$(sha256sum "$W/out/lmx.c" 2>/dev/null | cut -c1-16) difference lines=$(grep -c '^places ' "$W/out/stderr.txt" 2>/dev/null)"
