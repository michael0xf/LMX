#!/bin/bash
# The rerun after the fold_number and reference fixes (helper, 21 December): walk_check, then
# the full gate suite of the slice; the run folder goes when its results are read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"

TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc

build_and_run() {
  NAME=$1; ENTRY=$2
  rm -f "$RUN/$NAME.c" "$RUN/$NAME.log" "$RUN/$NAME.bin"
  ulimit -v 4000000
  timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py \
    dev/k3-work/helper/kernel-3/kernel dev/k3-work/helper/kernel-3/tests \
    --entry "$ENTRY" --data-model lp64 --target-os linux \
    -o "$RUN/$NAME.c" > "$RUN/$NAME.log" 2>&1
  T=$?
  echo "translate rc $T" >> "$RUN/$NAME.log"
  if [ $T -ne 0 ]; then echo "$NAME translate FAILED"; return 1; fi
  timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 \
    -o "$RUN/$NAME.bin" "$RUN/$NAME.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$RUN/$NAME.log" 2>&1
  T=$?
  echo "tcc rc $T" >> "$RUN/$NAME.log"
  if [ $T -ne 0 ]; then echo "$NAME tcc FAILED"; return 1; fi
  return 0
}

# --- walk_check ---
ROOT=dev/k3-work/helper/root
rm -rf "$ROOT"
mkdir -p "$ROOT/lmx-dev/kernel-3"
cp -r dev/k3-work/helper/kernel-3/kernel "$ROOT/lmx-dev/kernel-3/kernel"
cp -r dev/k3-work/helper/kernel-3/tests "$ROOT/lmx-dev/kernel-3/tests"
mkdir -p "$ROOT/tests"
cp dev/k3-work/helper/kernel-3/tests/*.lmx "$ROOT/tests/" 2>/dev/null
cp -r dev/k3-work/helper/kernel-3/tests/parser "$ROOT/tests/" 2>/dev/null

if build_and_run walk 'WalkCheck\run'; then
  LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$ROOT \
    timeout 900 stdbuf -o0 "$RUN/walk.bin" > "$RUN/walk.out" 2>&1
  echo "walk rc $?" >> "$RUN/walk.out"
fi

# --- the full gate suite ---
rm -f "$RUN"/gates.c "$RUN"/gates.log "$RUN"/gates.bin "$RUN"/gates.rc "$RUN"/gates-timings.json "$RUN"/gates.out
if build_and_run gates 'HelperGates\run'; then
  LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$ROOT \
  LMX_KERNEL_TEST_MODULES="$(ls "$ROOT"/lmx-dev/kernel-3/kernel/*.lm2 "$ROOT"/lmx-dev/kernel-3/tests/*.lm2 2>/dev/null | sed 's|^'"$ROOT"'/||' | paste -sd ';' -)" \
    timeout 900 stdbuf -o0 "$RUN/gates.bin" > "$RUN/gates.out" 2>&1
  echo "gates rc $?" >> "$RUN/gates.out"
fi

echo done
