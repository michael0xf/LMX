#!/bin/bash
# The solo run of one check (helper, 21 December): the canonical kernel-3 of the checkout, the files of my folder laid over
# it, one translation with the entry given, the pinned TinyCC, one native with the reference root of the tree. Usage:
#   solo-run.sh NAME 'Entry\run'
# The run files are dev/k3-work/helper/run/NAME.* and the tree dev/k3-work/helper/run/tree-NAME; both go when the result is
# read. Memory: translation about 600 MiB peak; this script does not start before `free -m` shows room (rules of 19 December).
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 9
NAME=$1
ENTRY=$2
RUN=dev/k3-work/helper/run
mkdir -p "$RUN"
rm -f "$RUN/$NAME.c" "$RUN/$NAME.log" "$RUN/$NAME.bin" "$RUN/$NAME.out"
TREE="$RUN/tree-$NAME"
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
  --entry "$ENTRY" --data-model lp64 --target-os linux \
  -o "$RUN/$NAME.c" --timings "$RUN/$NAME-timings.json" > "$RUN/$NAME.log" 2>&1
T=$?
echo "translate rc $T" >> "$RUN/$NAME.log"
if [ $T -ne 0 ]; then tail -20 "$RUN/$NAME.log"; exit $T; fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$RUN/$NAME.bin" "$RUN/$NAME.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$RUN/$NAME.log" 2>&1
T=$?
echo "tcc rc $T" >> "$RUN/$NAME.log"
if [ $T -ne 0 ]; then tail -20 "$RUN/$NAME.log"; exit $T; fi
MODULES=$(ls "$TREE"/lmx-dev/kernel-3/kernel/*.lm2 "$TREE"/lmx-dev/kernel-3/tests/*.lm2 2>/dev/null \
  | sed 's|^'"$TREE"'/||' | paste -sd ';' -)
LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$TREE \
LMX_KERNEL_TEST_MODULES="$MODULES" \
timeout 900 stdbuf -o0 "$RUN/$NAME.bin" > "$RUN/$NAME.out" 2>&1
echo "run rc $?" >> "$RUN/$NAME.out"
