#!/bin/sh
# gen-c.sh (helper, 22 December 2026): generation 2 of one cumulative step tree, only. The base tool (/home/mtk/k3-tool/lmx)
# translates the tree made of BASE plus the files of steps/STEP/kernel-3/kernel; its C is the input of count-call.sh, which
# counts the searches of the tool that this C builds. The same invocation as the generation 2 of measure-step.sh.
# One translation: waits for free memory >= 1500 MiB, ulimit -v 1212 MiB, timeout 900 s.
# usage: sh gen-c.sh STEP WORK BASE_TAR
#   STEP      a folder of steps/ with kernel-3/kernel/*.lm2 (cum-1, cum-2, cum-3, cum-4)
#   WORK      a WSL folder (deleted by hand after reading; WORK/gen2/lmx.c is the result)
#   BASE_TAR  the Windows path of run/steps/base.tar
STEPS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/steps
BASE_TOOL=/home/mtk/k3-tool/lmx
LIMIT=1241088
STEP=$1
W=$2
BASE_TAR=$3
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
mkdir -p "$W/tree" "$W/gen2"
: > "$LOG"
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
tar -xf "$BASE_TAR" -C "$W/tree" || { say "STOP: base.tar does not extract"; exit 1; }
cp "$STEPS/$STEP/kernel-3/kernel/"*.lm2 "$TREE/kernel/" || { say "STOP: step files missing"; exit 1; }
say "step $STEP: its files copied over BASE"
while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
say "start gen2 $STEP load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
( cd "$W/gen2" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/gen2.time" timeout 900 "$BASE_TOOL" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/gen2" > "$W/gen2.out" 2> "$W/gen2.err" )
code=$?
say "end gen2 $STEP exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/gen2.time" 2>/dev/null)] C=$(wc -c < "$W/gen2/lmx.c" 2>/dev/null) sha=$(sha256sum "$W/gen2/lmx.c" 2>/dev/null | cut -c1-16) load=$(cut -d' ' -f1-3 /proc/loadavg)"
