#!/bin/sh
# run-books.sh (haiku, 28 Dec 2026; opus: «run by your tree's tool, the two texts … the four rows stay; two more»). The tool of the run-08-tree
# tree (main HEAD plus apply_08, built by fast_check in /tmp/k3-coder-fast-haiku-08) runs: book_03b and book_01d (the two texts of origin/main
# s0056: `Doc: value :int 08`, length(@Doc); expected 1), field_08_measured (the same text by the tool; expected 1), field_08_text (the same text
# read by gives in the interpreter; expected 77 where the gives answers 1). One case each through the acceptance runner. WSL /tmp only.
# Run through room_wsl_q.sh only.
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/value-08/rows
T=/tmp/k3-haiku-08t/tree
TOOL=/tmp/k3-coder-fast-haiku-08/generations/tool-gcc/lmx
OUT=/tmp/k3-coder-books
rm -rf "$OUT"
test -x "$TOOL" || { echo "no tool at $TOOL"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree at $T"; exit 2; }
for n in book_03b book_01d field_08_measured field_08_text; do
    cp "$H/$n.lm2" "$T/lmx-dev/kernel-3/tests/$n.lm2" || { echo "copy of $n failed"; exit 2; }
done
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
printf '%s\t%s\t%s\t%s\t%s\n' book_03b book_03b.lm2 'Probe\run' 1 'book s0056/03b, 28 Dec' >> "$C"
printf '%s\t%s\t%s\t%s\t%s\n' book_01d book_01d.lm2 'Probe\run' 1 'book s0056/01d, 28 Dec' >> "$C"
printf '%s\t%s\t%s\t%s\t%s\n' field_08_measured field_08_measured.lm2 'Probe\run' 1 'the book text by the tool, 28 Dec' >> "$C"
printf '%s\t%s\t%s\t%s\t%s\n' field_08_text field_08_text.lm2 'ValueText\run' 77 'the book text read by gives, 28 Dec' >> "$C"
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 1 book_03b book_01d field_08_measured field_08_text > "$OUT.log" 2>&1
echo "runner exit $?"
find "$OUT" -name results.tsv -exec cat {} \; 2>/dev/null | cut -c1-240
echo "--- runner log (tail):"
tail -n 8 "$OUT.log" 2>/dev/null | cut -c1-220
echo "run-books done $(date +%H:%M:%S)"
