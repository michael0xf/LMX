#!/bin/sh
# gen3-step.sh (helper, 22 December 2026): generation 3 of a tree whose generation 2 was made by gen-c.sh in the same WORK
# folder. TinyCC compiles WORK/gen2/lmx.c into a tool, and that tool translates the same tree (WORK/tree) into WORK/gen3.
# The two C files must be equal byte for byte: a fixed point. One translation: waits for free memory >= 1500 MiB,
# ulimit -v 1212 MiB, timeout 900 s; the compile is the one of measure-step.sh.
# usage: sh gen3-step.sh WORK
W=$1
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIMIT=1241088
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
mkdir -p "$W/bin" "$W/gen3"
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/tool" "$W/gen2/lmx.c" "$ATOMIC" > "$W/bin/tool.out" 2>&1
ccode=$?
say "compile the tool of gen2 exit=$ccode warnings=$(grep -c warning "$W/bin/tool.out")"
[ "$ccode" -eq 0 ] && [ -x "$W/bin/tool" ] || { say "STOP: the tool of gen2 does not compile"; exit 1; }
while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
say "start gen3 load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
( cd "$W/gen3" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/gen3.time" timeout 900 "$W/bin/tool" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/gen3" > "$W/gen3.out" 2> "$W/gen3.err" )
code=$?
say "end gen3 exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/gen3.time" 2>/dev/null)] C=$(wc -c < "$W/gen3/lmx.c" 2>/dev/null) sha=$(sha256sum "$W/gen3/lmx.c" 2>/dev/null | cut -c1-16) load=$(cut -d' ' -f1-3 /proc/loadavg)"
if cmp -s "$W/gen2/lmx.c" "$W/gen3/lmx.c"; then say "proof: generation 2 and generation 3 C are equal byte for byte"; else say "proof: generation 2 and generation 3 C DIFFER"; fi
