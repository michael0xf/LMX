#!/bin/bash
# The two natives stand-alone (helper, 21 December): the walk_check and the physical records, each
# its own translate+build+run on the assembled tree (the canonical kernel-3 of BASE first, the files
# my folder still changes over it). The gate driver HelperGates runs both as checks; this script is
# for the rerun after a change of the records' shapes, before anything is shared. The run folder
# goes when its results are read.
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

build_and_run() {
  NAME=$1; ENTRY=$2
  rm -f "$RUN/$NAME.c" "$RUN/$NAME.log" "$RUN/$NAME.bin"
  ulimit -v 4000000
  timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py \
    "$TREE/lmx-dev/kernel-3/kernel" "$TREE/lmx-dev/kernel-3/tests" \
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
  LMX_KERNEL_TEST_ROOT=/mnt/c/Nyasha_Planet/LMX/$TREE \
    timeout 900 stdbuf -o0 "$RUN/$NAME.bin" > "$RUN/$NAME.out" 2>&1
  echo "$NAME rc $?" >> "$RUN/$NAME.out"
}

build_and_run walk 'WalkCheck\run'
build_and_run physical 'PhysicalCheck\run'
echo done
