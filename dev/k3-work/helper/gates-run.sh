#!/bin/bash
# The gate loop of the one-constructor slice (helper, 20 December): one translation of the whole
# kernel+tests closure with the combined entry, the pinned tcc build, one run with the reference
# root. The tree of the run is laid together here: the canonical kernel-3 of BASE first, then the
# files my folder still changes (the agent folders rule: my folder holds only its changed files).
# The assembled tree doubles as the reference root, and the run folder goes when its results are
# read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"
rm -f "$RUN"/gates.c "$RUN"/gates.log "$RUN"/gates.bin "$RUN"/gates.rc "$RUN"/gates-timings.json "$RUN"/gates.out

TREE="$RUN/tree"
rm -rf "$TREE"
mkdir -p "$TREE/lmx-dev/kernel-3"
cp -r lmx-dev/kernel-3/kernel "$TREE/lmx-dev/kernel-3/kernel"
cp -r lmx-dev/kernel-3/tests "$TREE/lmx-dev/kernel-3/tests"
cp -r dev/k3-work/helper/kernel-3/kernel "$TREE/lmx-dev/kernel-3/" 2>/dev/null
cp -r dev/k3-work/helper/kernel-3/tests/. "$TREE/lmx-dev/kernel-3/tests/" 2>/dev/null
# the parser-set cases read sources under tests/ at the root: the corpus at the top and the parser/ tree
mkdir -p "$TREE/tests"
cp tests/*.lmx "$TREE/tests/" 2>/dev/null
cp -r tests/parser "$TREE/tests/"

ulimit -v 4000000
# the walk_check and the physical records in the driver make the closure far wider than the eleven
# checks alone: the translate of 21 December ran past half an hour, the cap is an hour now
timeout 3600 python3 -B lmx-dev/bootstrap/bootstrap.py \
  "$TREE/lmx-dev/kernel-3/kernel" "$TREE/lmx-dev/kernel-3/tests" \
  --entry 'HelperGates\run' --data-model lp64 --target-os linux \
  -o "$RUN/gates.c" --timings "$RUN/gates-timings.json" > "$RUN/gates.log" 2>&1
T=$?
echo "translate rc $T" >> "$RUN/gates.log"
if [ $T -ne 0 ]; then exit $T; fi

TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$RUN/gates.bin" "$RUN/gates.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$RUN/gates.log" 2>&1
T=$?
echo "tcc rc $T" >> "$RUN/gates.log"
if [ $T -ne 0 ]; then exit $T; fi

# the references the run reads sit in the assembled tree under lmx-dev/kernel-3/tests
MODULES=$(ls "$TREE"/lmx-dev/kernel-3/kernel/*.lm2 "$TREE"/lmx-dev/kernel-3/tests/*.lm2 2>/dev/null \
  | sed 's|^'"$TREE"'/||' | paste -sd ';' -)
LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$TREE \
LMX_KERNEL_TEST_MODULES="$MODULES" \
timeout 900 stdbuf -o0 "$RUN/gates.bin" > "$RUN/gates.out" 2>&1
echo "run rc $?" >> "$RUN/gates.out"
