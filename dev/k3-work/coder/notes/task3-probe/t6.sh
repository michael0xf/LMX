#!/bin/sh
# coder, task 3: which part of its own graph the kernel binary reads while R0 runs, translating itself. The binary is the seed's C
# (generation 2 of the clean kernel) with the probe; the text of the program beside it; the sources are the clean tree's.
# usage: sh t5.sh <tag> <exact: 1 or 0> [<steps after which the mode of pages; empty: none>] [<seconds; 3600>]
export LC_ALL=C
S=/mnt/c/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
W=/tmp/k3-coder-seed/clean
T=${1:?the tag}
EXACT=${2:?1 or 0}
STEPS=${3:-}
SEC=${4:-3600}
O=/tmp/k3-coder-gate/tool/$T
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
LIMIT=$((1212 * 1024))
[ -e "$O" ] && { echo "there already: $O"; exit 2; }
[ -f "$W/seed/linux/lmx.c" ] || { echo "no seed"; exit 2; }
mkdir -p "$O/probe" "$O/out" || exit 2
date '+%H:%M:%S'
python3 -B "$S/mk_probe.py" "$W/seed/linux/lmx.c" "$O/probe/probe.c" "$S/probe_harness.c" > "$O/probe/mk.out" 2>&1 || { cut -c1-300 "$O/probe/mk.out"; exit 1; }
cp "$W/seed/linux/lmx.lmx" "$O/probe/lmx.lmx" || exit 2
python3 -B /mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/917004494066/scratchpad/d6_patch.py "$O/probe/probe.c" || exit 2
available=$(free -m | awk '/^Mem:/ {print $7}')
echo "available $available MiB"
[ "$available" -ge 1724 ] || { echo "WAIT: less than 1724 MiB"; exit 3; }
( ulimit -v $LIMIT && timeout 1800 "$TCC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -c "$O/probe/probe.c" -o "$O/probe/probe.o" > "$O/probe/object.out" 2>&1 ) || { head -n 12 "$O/probe/object.out" | cut -c1-300; exit 1; }
( ulimit -v $LIMIT && timeout 600 "$TCC" -B"$TCC_LIBDIR" -o "$O/probe/lmx" "$O/probe/probe.o" "$ATOMIC" -pthread > "$O/probe/link.out" 2>&1 ) || { head -n 12 "$O/probe/link.out" | cut -c1-300; exit 1; }
nm -n "$O/probe/probe.o" > "$O/probe/probe.nm" 2>&1
K="$W/lmx-dev/kernel-3"
start=$(date +%s)
( cd "$W" && LMX_PROBE_PARTS=${PARTS:-1} LMX_PROBE_PART=${PART:-0} LMX_PROBE_EXACT=$EXACT LMX_PROBE_STEPS="$STEPS" LMX_PROBE_OUT="$O/report.txt" sh -c 'ulimit -v 6291456 && exec /usr/bin/time -f "%M %e" -o "'"$O"'/run.time" timeout '"$SEC"' "'"$O"'/probe/lmx" "'"$K"'/recipe.lm2" "'"$K"'" "'"$K"'/tool-program.lm2" "'"$O"'/out"' > "$O/run.out" 2> "$O/run.err" )
code=$?
echo "the run: exit $code, $(( $(date +%s) - start )) s, $(tail -n 1 "$O/run.time" 2>/dev/null) (KiB s)"
head -n 4 "$O/run.out" "$O/run.err" | cut -c1-200
[ -f "$O/out/lmx.c" ] && { cmp -s "$O/out/lmx.c" "$W/seed/linux/lmx.c" && echo "the C written under the probe is the seed's" || echo "the C written under the probe DIFFERS"; }
[ -f "$O/report.txt" ] || { echo "NO REPORT"; exit 1; }
grep '^P ' "$O/report.txt" | cut -c1-300
echo "    the report: $(grep -c '^A ' "$O/report.txt") touches, $(grep -c '^S ' "$O/report.txt") cells"
timeout 1200 python3 -B "$S/probe_cells.py" "$O/report.txt" "$O/probe/probe.nm" "$O/touched.txt" > "$O/analysis.txt" 2>&1
echo "the analysis: exit $?, $(wc -l < "$O/analysis.txt") lines"
head -n 60 "$O/analysis.txt" | cut -c1-240
date '+%H:%M:%S'
