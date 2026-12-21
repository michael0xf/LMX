#!/bin/bash
# The parser_stream native solo (helper, 21 December): the question of the lead, whether the numeral
# slice changes the exit of parser_stream at dot_numbers. Same layout as the gates: the canonical
# kernel-3 first, the files of my folder over it; the entry is ParserStreamCheck\run with the
# reference root in the assembled tree. The run folder goes when its results are read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"
rm -f "$RUN/ps.c" "$RUN/ps.log" "$RUN/ps.bin" "$RUN/ps.out"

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
  --entry 'ParserStreamCheck\run' --data-model lp64 --target-os linux \
  -o "$RUN/ps.c" --timings "$RUN/ps-timings.json" > "$RUN/ps.log" 2>&1
T=$?
echo "translate rc $T" >> "$RUN/ps.log"
if [ $T -ne 0 ]; then tail -20 "$RUN/ps.log"; exit $T; fi

TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$RUN/ps.bin" "$RUN/ps.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$RUN/ps.log" 2>&1
T=$?
echo "tcc rc $T" >> "$RUN/ps.log"
if [ $T -ne 0 ]; then tail -20 "$RUN/ps.log"; exit $T; fi

MODULES=$(ls "$TREE"/lmx-dev/kernel-3/kernel/*.lm2 "$TREE"/lmx-dev/kernel-3/tests/*.lm2 2>/dev/null \
  | sed 's|^'"$TREE"'/||' | paste -sd ';' -)
LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$TREE \
LMX_KERNEL_TEST_MODULES="$MODULES" \
timeout 900 stdbuf -o0 "$RUN/ps.bin" > "$RUN/ps.out" 2>&1
echo "run rc $?" >> "$RUN/ps.out"
