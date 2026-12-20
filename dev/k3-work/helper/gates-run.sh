#!/bin/bash
# The gate loop of the one-constructor slice (helper, 20 December): one translation of the whole
# kernel+tests closure with the combined entry, the pinned tcc build, one run with the reference
# root of the main checkout. The run folder goes when its results are read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"
rm -f "$RUN"/gates.c "$RUN"/gates.log "$RUN"/gates.bin "$RUN"/gates.rc "$RUN"/gates-timings.json "$RUN"/gates.out

ulimit -v 4000000
timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py \
  dev/k3-work/helper/kernel-3/kernel dev/k3-work/helper/kernel-3/tests \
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

cd /mnt/c/Nyasha_Planet/LMX
# the references the run reads: the mirror of my tree (my tests hold the expectations of the ruling),
# under the same lmx-dev/kernel-3/tests paths
ROOT=dev/k3-work/helper/root
rm -rf "$ROOT"
mkdir -p "$ROOT/lmx-dev/kernel-3"
cp -r dev/k3-work/helper/kernel-3/kernel "$ROOT/lmx-dev/kernel-3/kernel"
cp -r dev/k3-work/helper/kernel-3/tests "$ROOT/lmx-dev/kernel-3/tests"
# the parser-set cases read sources under tests/ at the root: the corpus at the top and the parser/ tree
mkdir -p "$ROOT/tests"
cp tests/*.lmx "$ROOT/tests/" 2>/dev/null
cp -r tests/parser "$ROOT/tests/"
# the kernel's own sources, for the census of KernelLinesCheck: the modules of kernel/ and tests/
MODULES=$(ls "$ROOT"/lmx-dev/kernel-3/kernel/*.lm2 "$ROOT"/lmx-dev/kernel-3/tests/*.lm2 2>/dev/null \
  | sed 's|^'"$ROOT"'/||' | paste -sd ';' -)
LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$ROOT \
LMX_KERNEL_TEST_MODULES="$MODULES" \
timeout 900 stdbuf -o0 "$RUN/gates.bin" > "$RUN/gates.out" 2>&1
echo "run rc $?" >> "$RUN/gates.out"
