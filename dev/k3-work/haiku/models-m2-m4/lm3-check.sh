#!/bin/sh
# lm3-check.sh (haiku, 27 Dec 2026): the interpreter product built by lm3-run.sh is reused (no build here). Runs m2_238 alone, then prints the
# beginning of the outputs of m2_227 and m2_238 as they were written. Run through room_wsl_q.sh only.
D=/tmp/k3-haiku-lm3
OUT=$D/OUT
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/models-m2-m4/programs
[ -x "$OUT" ] || { echo "no interpreter product at $OUT"; exit 2; }
echo "== m2_227 output file before the new run:"
head -c 200 "$D/m2_227.out" 2>/dev/null | tr -d '\r'; echo "[end]"
printf '%s\n' "$P/m2_238.lm2" | "$OUT" > "$D/m2_238.out" 2>&1
echo "m2_238 exit $?"
echo "== m2_238 output:"
head -c 300 "$D/m2_238.out" | tr -d '\r'; echo "[end]"
echo "lm3-check done"
