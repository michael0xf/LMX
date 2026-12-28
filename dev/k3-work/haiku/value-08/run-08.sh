#!/bin/sh
# run-08.sh (haiku, 28 Dec 2026): the four field rows of value :int NN (08, 019, 010, 0) on the standing tool (227), one case each through the
# acceptance runner on a WSL-local copy of the 227 tree. Shows what the tool does today with a field that nobody reads. Run through room_wsl_q.sh only.
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/value-08
T=/tmp/k3-haiku-08
OUT=/tmp/k3-coder-08
rm -rf "$T" "$OUT"
cp -r /tmp/k3-tree-opus-j227c "$T" || { echo "copy of the 227 tree failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
while IFS='	' read -r name exp; do
    cp "$H/rows/$name.lm2" "$T/lmx-dev/kernel-3/tests/$name.lm2" || { echo "copy of $name failed"; exit 2; }
    printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$name.lm2" 'Probe\run' "$exp" 'value :int NN, 28 Dec' >> "$C"
done < "$H/rows/rows.tsv"
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /home/mtk/k3-tool/lmx "$OUT" --jobs 1 field_08 field_019 field_010 field_0 > "$OUT.log" 2>&1
echo "runner exit $?"
find "$OUT" -name results.tsv -exec cat {} \; 2>/dev/null | cut -c1-240
echo "--- runner log (tail):"
tail -n 8 "$OUT.log" 2>/dev/null | cut -c1-220
echo "run-08 done"
