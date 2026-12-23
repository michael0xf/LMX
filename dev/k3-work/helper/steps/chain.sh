#!/bin/sh
# chain.sh (helper, 22 December 2026): the chain of the steps of WALK-ONE-QUESTION from the base of commit f70d5bec1
# (run/f70/walk.lm2 and layout.lm2, unmarked). Run in WSL. Every step is a generator (python3) that writes
# kernel-3/kernel/{walk,layout}.lm2 into its folder; the intermediate folders stay in run/chain/ (never shared).
#   sh chain.sh product readers   -> steps/prod-readers1-n0 (shared): places, readers, named0, without check code
#   sh chain.sh product before    -> steps/prod-before1     (shared): the same and before on the list
#   sh chain.sh check readers     -> run/check/readers1-n0  (never shared): with the check build
#   sh chain.sh check before      -> run/check/before1      (never shared)
set -e
MODE=$1
LAST=$2
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
R=$S/run/f70
W=$S/run/chain/$MODE
if [ "$MODE" = product ]; then
    P=--product
    if [ "$LAST" = before ]; then OUT=$S/steps/prod-before1; else OUT=$S/steps/prod-readers1-n0; fi
else
    P=
    OUT=$S/run/check/$LAST
fi
rm -rf "$W"
mkdir -p "$W"
python3 "$S/steps/make_places1.py" "$R/walk.lm2" "$R/layout.lm2" "$W/places" $P
python3 "$S/steps/make_readers1.py" "$W/places" "$W/readers"
python3 "$S/steps/make_named0.py" "$W/readers" "$W/named0"
if [ "$LAST" = before ]; then
    C=
    if [ "$MODE" = check ]; then C=--check; fi
    python3 "$S/steps/make_before1.py" "$W/named0/kernel-3/kernel/walk.lm2" "$W/before" $C
    cp "$W/named0/kernel-3/kernel/layout.lm2" "$W/before/kernel-3/kernel/layout.lm2"
    SRC=$W/before
else
    SRC=$W/named0
fi
rm -rf "$OUT"
mkdir -p "$(dirname "$OUT")"
cp -r "$SRC" "$OUT"
echo "chain $MODE $LAST: $OUT ($(wc -l < "$OUT/kernel-3/kernel/walk.lm2") walk lines)"
