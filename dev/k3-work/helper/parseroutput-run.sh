#!/bin/bash
# The parser_output native solo (helper, 21 December): the same ruling applied to the literals
# sample, the reference holds the canonical name 0x1F. Same layout: the canonical
# kernel-3 first, the files of my folder over it; the entry is ParserOutputCheck\run with the
# reference root in the assembled tree. The run folder goes when its results are read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"
rm -f "$RUN/po.c" "$RUN/po.log" "$RUN/po.bin" "$RUN/po.out"

TREE="$RUN/tree"
rm -rf "$TREE"
mkdir -p "$TREE/lmx-dev/kernel-3"
cp -r lmx-dev/kernel-3/kernel "$TREE/lmx-dev/kernel-3/kernel"
cp -r lmx-dev/kernel-3/tests "$TREE/lmx-dev/kernel-3/tests"
cp -r dev/k3-work/helper/kernel-3/kernel "$TREE/lmx-dev/kernel-3/" 2>/dev/null
cp -r dev/k3-work/helper/kernel-3/tests/. "$TREE/lmx-dev/kernel-3/tests/" 2>/dev/null
mkdir -p "$TREE/tests"
cp tests/*.lmx "$TREE/tests/" 2>/dev/null
cp -r tests/parser "$TREE/tests/"

ulimit -v 4000000
timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py \
  "$TREE/lmx-dev/kernel-3/kernel" "$TREE/lmx-dev/kernel-3/tests" \
  --entry 'ParserOutputCheck\run' --data-model lp64 --target-os linux \
  -o "$RUN/po.c" --timings "$RUN/po-timings.json" > "$RUN/po.log" 2>&1
T=$?
echo "translate rc $T" >> "$RUN/po.log"
if [ $T -ne 0 ]; then tail -20 "$RUN/po.log"; exit $T; fi

TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$RUN/po.bin" "$RUN/po.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$RUN/po.log" 2>&1
T=$?
echo "tcc rc $T" >> "$RUN/po.log"
if [ $T -ne 0 ]; then tail -20 "$RUN/po.log"; exit $T; fi

MODULES=$(ls "$TREE"/lmx-dev/kernel-3/kernel/*.lm2 "$TREE"/lmx-dev/kernel-3/tests/*.lm2 2>/dev/null \
  | sed 's|^'"$TREE"'/||' | paste -sd ';' -)
LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$TREE \
LMX_KERNEL_TEST_MODULES="$MODULES" \
timeout 900 stdbuf -o0 "$RUN/po.bin" > "$RUN/po.out" 2>&1
echo "run rc $?" >> "$RUN/po.out"
