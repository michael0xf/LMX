#!/bin/sh
# run-entry.sh NAME PROGRAM EXPECTED NOTE ENTRY (haiku, 27 Dec 2026): as run-row.sh, with the entry of the row given (for example M2Interp\run).
# One program run by the acceptance runner with the tool of 227 (/home/mtk/k3-tool/lmx): translate and run. Work happens in a WSL-local copy of
# the 227 tree; only that copy's table gets the row. The expected text is written before the run. Run through room_wsl_q.sh only.
NAME=$1; PROG=$2; EXP=$3; NOTE=$4; ENTRY=$5
[ -n "$NAME" ] && [ -f "$PROG" ] && [ -n "$ENTRY" ] || { echo "usage: run-entry.sh NAME PROGRAM EXPECTED NOTE ENTRY"; exit 2; }
T=/tmp/k3-haiku-entry-$NAME
OUT=/tmp/k3-coder-entry-$NAME
rm -rf "$T" "$OUT"
cp -r /tmp/k3-tree-opus-j227c "$T" || { echo "copy of the 227 tree failed"; exit 2; }
cp "$PROG" "$T/lmx-dev/kernel-3/tests/$NAME.lm2" || { echo "program copy failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
if [ "$(tail -c1 "$C" | wc -l)" = 0 ]; then printf '\n' >> "$C"; fi
printf '%s\t%s\t%s\t%s\t%s\n' "$NAME" "$NAME.lm2" "$ENTRY" "$EXP" "$NOTE" >> "$C"
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /home/mtk/k3-tool/lmx "$OUT" --jobs 1 "$NAME" > "$OUT.log" 2>&1
echo "runner exit $?"
find "$OUT" -name result.tsv -exec cat {} \; 2>/dev/null
echo "--- runner log (tail):"
tail -n 6 "$OUT.log" 2>/dev/null | cut -c1-200
echo "row done: $NAME"
