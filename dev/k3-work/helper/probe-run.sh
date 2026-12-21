#!/bin/bash
# The one-entry diagnostic probe (helper, 21 December): translate the assembled tree with the
# probe's entry, build with the pinned tcc, run. The run folder goes when its results are read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"

TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc

TREE="$RUN/tree"
rm -rf "$TREE"
mkdir -p "$TREE/lmx-dev/kernel-3" "$TREE/tests"
cp -r lmx-dev/kernel-3/kernel "$TREE/lmx-dev/kernel-3/kernel"
cp -r lmx-dev/kernel-3/tests "$TREE/lmx-dev/kernel-3/tests"
cp -r dev/k3-work/helper/kernel-3/kernel "$TREE/lmx-dev/kernel-3/" 2>/dev/null
cp -r dev/k3-work/helper/kernel-3/tests/. "$TREE/lmx-dev/kernel-3/tests/" 2>/dev/null
cp tests/*.lmx "$TREE/tests/" 2>/dev/null
cp -r tests/parser "$TREE/tests/" 2>/dev/null

NAME=probe
rm -f "$RUN/$NAME.c" "$RUN/$NAME.log" "$RUN/$NAME.bin" "$RUN/$NAME.out"
ulimit -v 4000000
timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py \
  "$TREE/lmx-dev/kernel-3/kernel" "$TREE/lmx-dev/kernel-3/tests" \
  --entry "ProbeRecords\run" --data-model lp64 --target-os linux \
  -o "$RUN/$NAME.c" > "$RUN/$NAME.log" 2>&1
T=$?
echo "translate rc $T" >> "$RUN/$NAME.log"
if [ $T -ne 0 ]; then echo "$NAME translate FAILED"; exit 1; fi
timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 \
  -o "$RUN/$NAME.bin" "$RUN/$NAME.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$RUN/$NAME.log" 2>&1
T=$?
echo "tcc rc $T" >> "$RUN/$NAME.log"
if [ $T -ne 0 ]; then echo "$NAME tcc FAILED"; exit 1; fi
LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$TREE \
  timeout 300 stdbuf -o0 "$RUN/$NAME.bin" > "$RUN/$NAME.out" 2>&1
echo "$NAME rc $?" >> "$RUN/$NAME.out"
echo done
