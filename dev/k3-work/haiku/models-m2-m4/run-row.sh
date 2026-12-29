#!/bin/sh
# run-row.sh NAME PROGRAM EXPECTED NOTE (haiku, 27 Dec 2026): one program of M2/M4 run by the acceptance runner with the tool of 227
# (/home/mtk/k3-tool/lmx: the translator and the run). Work happens in a WSL-local copy of the 227 tree; only that copy's table gets the row.
# The expected text is written before the run; the runner prints what the tool actually does. Run through room_wsl_q.sh only.
NAME=$1; PROG=$2; EXP=$3; NOTE=$4
[ -n "$NAME" ] && [ -f "$PROG" ] || { echo "usage: run-row.sh NAME PROGRAM EXPECTED NOTE"; exit 2; }
T=/tmp/k3-haiku-m2tree-$NAME
OUT=/tmp/k3-coder-m2-$NAME
rm -rf "$T" "$OUT"
cp -r /tmp/k3-tree-opus-j227c "$T" || { echo "copy of the 227 tree failed"; exit 2; }
cp "$PROG" "$T/lmx-dev/kernel-3/programs/$NAME.lm2" || { echo "program copy failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
if [ "$(tail -c1 "$C" | wc -l)" = 0 ]; then printf '\n' >> "$C"; fi
printf '%s\t%s\t%s\t%s\t%s\n' "$NAME" "../programs/$NAME.lm2" 'Probe\run' "$EXP" "$NOTE" >> "$C"
sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /home/mtk/k3-tool/lmx "$OUT" --jobs 1 "$NAME" > "$OUT.log" 2>&1
echo "runner exit $?"
find "$OUT" -name result.tsv -exec cat {} \; 2>/dev/null
echo "--- runner log (tail):"
tail -n 6 "$OUT.log" 2>/dev/null | cut -c1-200
echo "row done: $NAME"
