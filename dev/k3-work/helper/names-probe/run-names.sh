#!/bin/sh
# run-names.sh (helper, 22 December 2026): the names probe, four translations one after another (Haiku's GO, 17:45 at the latest).
#   instr  the instrumented copy (probe counters; its time is not used)      -> names-probe.txt
#   base   the generated C of the tool, unchanged, built with the same flags  -> user time, sha
#   a      experiment A: the full 64-bit mix of the address as the hash       -> user time, sha
# The sha of every product C is compared with 01c875 (today's translation of origin/main 1a46faf44). Nothing is run in parallel.
# usage: sh run-names.sh WORK RUN_FOLDER
#   WORK        a WSL folder for the trees, binaries and outputs (deleted by hand after reading)
#   RUN_FOLDER  the Windows run folder that holds tree.tar (git archive of origin/main 1a46faf44, lmx-dev/kernel-3)
W=$1
R=$2
HERE=$(cd "$(dirname "$0")" && pwd)
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIMIT=1241088
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
mkdir -p "$W/tree" "$W/bin" "$W/out" "$W/build"
: > "$LOG"
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
tar -xf "$R/tree.tar" -C "$W/tree"
cp /home/mtk/k3-tool/lmx.c "$W/base.c"
python3 "$HERE/instrument.py" "$W/base.c" "$W/build" || { say "instrument.py failed"; exit 1; }
"$TCC" -B"$TCC_LIBDIR" -pthread -g -o "$W/bin/instr" "$W/build/instr.c" "$ATOMIC" > "$W/build/instr.out" 2>&1
say "compile instr exit=$? warnings=$(grep -c warning "$W/build/instr.out")"
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/base" "$W/base.c" "$ATOMIC" > "$W/build/base.out" 2>&1
say "compile base exit=$?"
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/a" "$W/build/a.c" "$ATOMIC" > "$W/build/a.out" 2>&1
say "compile a exit=$?"
for label in instr base a; do
  if [ ! -x "$W/bin/$label" ]; then
    say "skip $label: no binary"
    continue
  fi
  while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
  mkdir -p "$W/out/$label"
  say "start $label load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
  ( cd "$W/out" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/out/$label.time" timeout 900 env NAMES_PROBE_OUT="$W/out/$label/names-probe.txt" "$W/bin/$label" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/out/$label" > "$W/out/$label.out" 2> "$W/out/$label.err" )
  code=$?
  say "end $label exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/out/$label.time" 2>/dev/null)] C=$(wc -c < "$W/out/$label/lmx.c" 2>/dev/null) sha=$(sha256sum "$W/out/$label/lmx.c" 2>/dev/null | cut -c1-16) load=$(cut -d' ' -f1-3 /proc/loadavg)"
done
say "all done"
