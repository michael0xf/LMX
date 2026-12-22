#!/bin/bash
# Run one entry of a test tree in WSL /tmp (helper, 21 December): translate the tree's kernel and tests with the entry given,
# compile with the pinned TinyCC, run with LMX_KERNEL_TEST_ROOT = the tree and its modules listed. Usage:
#   tree-check.sh TREE NAME 'Entry\run'
# TREE is an absolute path inside WSL (for example /tmp/main-tree), made by `git archive <commit> lmx-dev tests tools`
# (plus the overlay files for a changed tree). Files: TREE/../NAME.c, NAME.log, NAME.bin, NAME.out; NAME.out ends with its rc.
set -u
TREE=$1
NAME=$2
ENTRY=$3
OUT=$(dirname "$TREE")
cd "$TREE" || exit 9
ulimit -v 4000000
rm -f "$OUT/$NAME.c" "$OUT/$NAME.log" "$OUT/$NAME.bin" "$OUT/$NAME.out"
timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests \
  --entry "$ENTRY" --data-model lp64 --target-os linux -o "$OUT/$NAME.c" > "$OUT/$NAME.log" 2>&1
T=$?
echo "translate rc $T" >> "$OUT/$NAME.log"
if [ $T -ne 0 ]; then tail -5 "$OUT/$NAME.log"; exit $T; fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
timeout 300 "$TCC" -B"$TCCB" -O0 -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/$NAME.bin" "$OUT/$NAME.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm -pthread >> "$OUT/$NAME.log" 2>&1
T=$?
echo "tcc rc $T" >> "$OUT/$NAME.log"
if [ $T -ne 0 ]; then tail -5 "$OUT/$NAME.log"; exit $T; fi
MODULES=$(ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 2>/dev/null | paste -sd ';' -)
LMX_KERNEL_TEST_ROOT="$TREE" LMX_KERNEL_TEST_MODULES="$MODULES" \
  timeout 900 stdbuf -o0 "$OUT/$NAME.bin" > "$OUT/$NAME.out" 2>&1
echo "run rc $?" >> "$OUT/$NAME.out"
