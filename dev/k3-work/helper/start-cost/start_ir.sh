#!/bin/sh
# start_ir.sh (helper, 29 December 2026; fable_pc's check of the baselines of the start). For each LABEL=FOLDER: the folder's lmx.c, lmx.lmx and lmx.build are copied;
# the C is built by TinyCC with the switches of lmx.build (tools/lmx_dev/target_row.sh, lmx_target) plus -g, exactly as sonnet's rest_and_start.sh does;
# then callgrind runs ./lmx without arguments and the total Ir is the summary line of the run. Nothing else is measured.
# Method check: the 233D folder (/tmp/k3-fifth-v233g/b/3) must give the total that sonnet gave with the same method (13 327 063 089).
# Output: one line per label on stdout. Work folders: /tmp/k3-helper-start-ir/<label> (removed and rebuilt each run).
set -u
TREE=${TREE:-/tmp/k3-tree-sonnet-232}
export TCC=$HOME/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=$HOME/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ulimit -s 524288
W=/tmp/k3-helper-start-ir
[ -f "$TREE/tools/lmx_dev/target_row.sh" ] || { echo "no target_row.sh under $TREE"; exit 2; }
rm -rf "$W"
mkdir -p "$W" || exit 2
for arg in "$@"; do
  L=${arg%%=*}
  G=${arg#*=}
  P=$W/$L
  rm -rf "$P"
  mkdir -p "$P" || continue
  cp "$G/lmx.c" "$G/lmx.lmx" "$G/lmx.build" "$P/" || { echo "$L: no tool at $G"; continue; }
  (cd "$TREE" && . tools/lmx_dev/target_row.sh && lmx_target "$P/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null && $TCC -B"$TCC_LIBDIR" $CFLAGS -g -o "$P/lmx" "$P/lmx.c" $LIBS 2>&1 | head -3)
  [ -x "$P/lmx" ] || { echo "$L: no binary built"; continue; }
  cd "$P" || continue
  valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx > run.out 2> vg.err
  echo "$L: start instructions $(awk '/^totals:/ {print $2}' cg.out) from $G"
  cd "$W" || exit 2
done
echo "== start_ir done $(date +%H:%M:%S)"
