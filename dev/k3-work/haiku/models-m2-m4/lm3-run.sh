#!/bin/sh
# lm3-run.sh PROGRAM... (haiku, 27 Dec 2026): the interpreter road of the M2 programs. The LM3 interpreter product OUT is built once from a
# WSL-local copy of the 227 tree with helper's README line: sh tools/lm3/build.sh TOOL OUT (TOOL = /home/mtk/k3-tool). Each program then runs
# as helper gave it: printf '%s\n' PROGRAM | OUT. The exit code and the first characters of the output are printed. Run through room_wsl_q.sh only.
D=/tmp/k3-haiku-lm3
T=$D/tree
OUT=$D/OUT
mkdir -p "$D" || exit 2
if [ ! -x "$OUT" ]; then
  rm -rf "$T"
  cp -r /tmp/k3-tree-opus-j227c "$T" || { echo "copy of the 227 tree failed"; exit 2; }
  (cd "$T" && sh tools/lm3/build.sh /home/mtk/k3-tool/lmx "$OUT") > "$D/build.log" 2>&1
  echo "build exit $? (log $D/build.log)"
fi
[ -x "$OUT" ] || { echo "no interpreter product at $OUT"; tail -n 8 "$D/build.log" 2>/dev/null; exit 2; }
for p in "$@"; do
  b=$(basename "$p" .lm2)
  printf '%s\n' "$p" | "$OUT" > "$D/$b.out" 2>&1
  echo "$b exit $?"
  head -c 300 "$D/$b.out" | tr -d '\r'
  echo
done
echo "lm3-run done"
