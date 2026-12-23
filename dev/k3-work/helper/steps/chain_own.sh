#!/bin/sh
# chain_own.sh (helper, 22 December 2026): the step of the reader own (Q3) on top of the before step, in WSL.
#   sh chain_own.sh product  -> steps/prod-own1  (shared: the product, the same as before plus own on the list)
#   sh chain_own.sh check    -> run/check/own    (never shared: the check build of the same step)
set -e
MODE=$1
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
if [ "$MODE" = product ]; then
    BASE=$S/steps/prod-before1
    OUT=$S/steps/prod-own1
else
    BASE=$S/run/check/before
    OUT=$S/run/check/own
fi
W=$S/run/chain/own-$MODE
rm -rf "$W"
mkdir -p "$W"
python3 "$S/steps/make_own1.py" "$BASE/kernel-3/kernel/walk.lm2" "$W"
cp "$BASE/kernel-3/kernel/layout.lm2" "$W/kernel-3/kernel/layout.lm2"
rm -rf "$OUT"
mkdir -p "$(dirname "$OUT")"
cp -r "$W" "$OUT"
echo "own $MODE: $OUT ($(wc -l < "$OUT/kernel-3/kernel/walk.lm2") walk lines)"
