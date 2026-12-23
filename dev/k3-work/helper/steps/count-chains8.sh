#!/bin/sh
# count-call.sh (helper, 22 December 2026): the calls of name_index_address_find that one tool makes while it translates the
# base tree. Opus (22 December): the count of searches is noise-free and says whether a step did what it is for; the figure of
# 705 million is the base at origin/main 1a46faf44, and the kernel changed between that commit and the base of the steps, so
# the base is counted again here, on the same tree as the steps.
# One translation: instrument.py makes the probe copy of TOOL_C (counters only; the lookup and the output do not change),
# TinyCC compiles it, and it translates the base tree. The product C is hashed: it must equal the base product of the steps.
# usage: sh count-call.sh TOOL_C WORK BASE_TAR
#   TOOL_C    the generated C of the tool whose searches are counted (the base tool's C, or the gen2 C of a step tree)
#   WORK      a WSL folder for the tree, binaries and outputs (deleted by hand after reading)
#   BASE_TAR  the Windows path of run/steps/base.tar (git archive of the base kernel-3 tree)
PROBE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/names-probe
TOOL_C=$1
W=$2
BASE_TAR=$3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIMIT=1241088
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
mkdir -p "$W/tree" "$W/bin" "$W/out/product" "$W/build"
: > "$LOG"
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
tar -xf "$BASE_TAR" -C "$W/tree" || { say "tar of the base tree failed"; exit 1; }
python3 "$PROBE/instrument_chains8.py" "$TOOL_C" "$W/build" || { say "instrument_chains8.py failed"; exit 1; }
"$TCC" -B"$TCC_LIBDIR" -pthread -g -o "$W/bin/instr" "$W/build/instr.c" "$ATOMIC" > "$W/build/instr.out" 2>&1
say "compile instr exit=$? warnings=$(grep -c warning "$W/build/instr.out")"
[ -x "$W/bin/instr" ] || { say "no instrumented binary"; exit 1; }
while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
say "start count load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
( cd "$W/out" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/out/count.time" timeout 900 env NAMES_PROBE_OUT="$W/out/names-probe.txt" "$W/bin/instr" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/out/product" > "$W/out/count.out" 2> "$W/out/count.err" )
code=$?
say "end count exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/out/count.time" 2>/dev/null)] load=$(cut -d' ' -f1-3 /proc/loadavg)"
say "calls: $(grep '^calls ' "$W/out/names-probe.txt" 2>/dev/null | cut -d' ' -f2) hits $(grep '^calls ' "$W/out/names-probe.txt" 2>/dev/null | cut -d' ' -f4) misses $(grep '^calls ' "$W/out/names-probe.txt" 2>/dev/null | cut -d' ' -f6)"
say "product C sha=$(sha256sum "$W/out/product/lmx.c" 2>/dev/null | cut -c1-16) bytes=$(wc -c < "$W/out/product/lmx.c" 2>/dev/null)"
