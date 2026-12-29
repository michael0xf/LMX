#!/bin/sh
# g1138-repro.sh (helper, 28 December 2026; opus: the translator does not end on g1138/01a and 01b with the tool of 227; "gdb or perf on it, which loop").
# Reproduces the check of the book's own run (check.py's run_one): a folder with examples/probe.lm2 (the program), recipe.lm2 (its recipe), program.lm2
# (the root Probe\run()), and the tool run as the Tool stage does: TOOL recipe src program bin. The tool of 227 (/home/mtk/k3-tool/lmx) is run with a
# 60 s limit, and the time and the exit code are written. The book is read, never written.
set -u
TOOL=/home/mtk/k3-tool/lmx
BK=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-web/books
for c in 01a 01b; do
  F=/tmp/k3-g1138/$c
  rm -rf "$F" && mkdir -p "$F/examples" "$F/bin" || exit 2
  cp "$BK/g1138/$c.lm2" "$F/examples/probe.lm2" || exit 2
  printf 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n' > "$F/recipe.lm2"
  printf 'Probe\\run()\n' > "$F/program.lm2"
  s=$(date +%s.%N)
  (cd "$F" && timeout 60 "$TOOL" "$F/recipe.lm2" "$F" "$F/program.lm2" "$F/bin" > "$F/tool.out" 2>&1; echo "$?" > "$F/tool.code")
  e=$(date +%s.%N)
  echo "g1138/$c: tool exit $(cat "$F/tool.code"), $(awk -v a="$e" -v b="$s" 'BEGIN{printf "%.1f", a-b}') s; output: $(tail -c 300 "$F/tool.out" | tr '\n' ' ')"
done
