#!/bin/sh
# run-pieces.sh (haiku, 28 Dec 2026; opus: is_word_byte in three pieces, one at a time, by the first product of the last marks check (old count):
# piece a: the kernel's own text with its #, backquote, braces and escapes; piece b: the loop over it; piece c: a call beside two comparisons).
# The tree is the proof's copy (/tmp/k3-haiku-proof/tree), the tool is its copy of the first product. Runs through room_wsl_q.sh only.
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/is-word-byte-pieces
T=/tmp/k3-haiku-proof/tree
TOOL=/tmp/k3-haiku-proof/tool1/lmx
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no first product with its text beside it: $TOOL"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
cp "$P"/piece_*.lm2 "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the pieces failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
grep -q '^piece_a	' "$C" || cat "$P/pieces_rows.tsv" >> "$C"
cd "$T" || exit 2
for n in piece_a piece_b piece_c; do
    rm -rf "/tmp/k3-coder-pieces-$n"
    LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "/tmp/k3-coder-pieces-$n" --jobs 1 --list "$n" > "/tmp/k3-haiku-proof/run-$n.log" 2>&1
    echo "$n exit $?"
    cut -c1-240 "/tmp/k3-coder-pieces-$n/results.tsv" 2>/dev/null
done
echo "pieces done $(date '+%H:%M:%S')"
