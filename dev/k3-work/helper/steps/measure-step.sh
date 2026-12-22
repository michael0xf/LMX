#!/bin/sh
# measure-step.sh (helper, 22 December 2026): the proof and the timing of ONE step; run only after Haiku's GO.
#   sh measure-step.sh STEP WORK RUN
#   STEP  step1, step2 or step3: its files are in steps/STEP/kernel-3/kernel/
#   WORK  a WSL folder for the trees, the tool and the outputs; removed by hand after the reading
#   RUN   the folder with base.tar (git archive of BASE 81b224b20, lmx-dev/kernel-3)
#
# The proof: the base tool (generation 1, the shared tool) makes the C of the tool of the step from the tree of the step
# (generation 2); that tool, from the same tree, makes the same C again (generation 3). The two C files must be equal.
# The product: the base tool and the tool of the step translate the BASE tree, the fixed input, alternately, twice each;
# the sha of the products must be equal, and the user times are read pairwise, each step run beside a base run.
# Every translation waits for free memory >= 1500 MiB, uses ulimit -v 1212 MiB and timeout 900 s, one at a time.

STEP=$1
W=$2
R=$3
BASE_TOOL=/home/mtk/k3-tool/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
STEPS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/steps
LIMIT=1241088
LOG=$W/log.txt
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
wait_mem() {
  while [ "$(avail)" -lt 1500 ]; do
    say "wait: available $(avail) MiB, below 1500"
    sleep 10
  done
}

# timed LABEL TOOL TREE OUT: one translation, the GNU time fields are wall, user, sys, peak (KiB), faults, switches
timed() {
  label=$1
  tool=$2
  tree=$3
  out=$4
  wait_mem
  mkdir -p "$out"
  say "start $label load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
  ( cd "$out" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/$label.time" timeout 900 "$tool" "$tree/recipe.lm2" "$tree" "$tree/tool-program.lm2" "$out" > "$W/$label.out" 2> "$W/$label.err" )
  code=$?
  say "end $label exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/$label.time" 2>/dev/null)] C=$(wc -c < "$out/lmx.c" 2>/dev/null) sha=$(sha256sum "$out/lmx.c" 2>/dev/null | cut -c1-16) load=$(cut -d' ' -f1-3 /proc/loadavg)"
  return $code
}

mkdir -p "$W/step/tree" "$W/base/tree" "$W/bin" "$W/out"
: > "$LOG"
tar -xf "$R/base.tar" -C "$W/step/tree" || { say "STOP: base.tar does not extract"; exit 1; }
tar -xf "$R/base.tar" -C "$W/base/tree" || { say "STOP: base.tar does not extract"; exit 1; }
cp "$STEPS/$STEP/kernel-3/kernel/"*.lm2 "$W/step/tree/lmx-dev/kernel-3/kernel/" || { say "STOP: step files missing"; exit 1; }
TREE=$W/step/tree/lmx-dev/kernel-3
BTREE=$W/base/tree/lmx-dev/kernel-3
say "step $STEP: its files copied over BASE 81b224b20"

say "generation 2: the base tool makes the tool of $STEP from its tree"
timed gen2 "$BASE_TOOL" "$TREE" "$W/gen2" || { say "STOP: generation 2 failed"; exit 1; }
wait_mem
"$TCC" -B"$TCC_LIBDIR" -pthread -o "$W/bin/tool" "$W/gen2/lmx.c" "$ATOMIC" > "$W/bin/tool.out" 2>&1
ccode=$?
say "compile the tool of $STEP exit=$ccode"
[ "$ccode" -eq 0 ] && [ -x "$W/bin/tool" ] || { say "STOP: the tool of $STEP does not compile"; exit 1; }

say "generation 3: the tool of $STEP makes the C of the same tree"
timed gen3 "$W/bin/tool" "$TREE" "$W/gen3" || { say "STOP: generation 3 failed"; exit 1; }
if cmp -s "$W/gen2/lmx.c" "$W/gen3/lmx.c"; then
  say "proof: generation 2 and generation 3 C are equal byte for byte"
else
  say "proof FAILED: generation 2 and generation 3 C differ"
fi

say "products of the fixed input (BASE tree): base tool and the tool of $STEP, alternately, twice each"
for i in 1 2; do
  timed base_$i "$BASE_TOOL" "$BTREE" "$W/out/base_$i" || { say "STOP: base_$i failed"; exit 1; }
  timed step_$i "$W/bin/tool" "$BTREE" "$W/out/step_$i" || { say "STOP: step_$i failed"; exit 1; }
done
if cmp -s "$W/out/base_1/lmx.c" "$W/out/step_1/lmx.c" && cmp -s "$W/out/base_1/lmx.c" "$W/out/step_2/lmx.c" && cmp -s "$W/out/base_1/lmx.c" "$W/out/base_2/lmx.c"; then
  say "products equal: the four C files are equal byte for byte"
else
  say "products DIFFER: see the four lmx.c files"
fi
say "measurement done"
