#!/bin/sh
# run-words.sh (haiku, 28 December 2026; sonnet, for 231): the words must not change any result. Two trees: base (the 229 tree with apply_places.py,
# apply_levels.py and apply_deep.py) and after (the same with apply_words.py). The rows of the table whose names have emit, sljit or translate
# (11 rows: l1_emit_*, sljit_int, sljit_wide, translate_asked, translate_own_init, view_slots_translated, b4_array_input_emitter) are run by the tool of j230a
# on both trees, one job each, and the results are compared row by row. Runs through the WSL room (room_wsl.sh) only.
TOOL=/tmp/k3-coder-fast-j230a/generations/tool-gcc/lmx
B=/tmp/k3-haiku-words/base
ROWS=$(awk -F"\t" '$1 !~ /^#/ && $1 ~ /emit|sljit|translate/ {print $1}' $B/tools/lmx_dev/acceptance_cases.tsv | tr '\n' ' ')
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
test -d "$B/lmx-dev/kernel-3" || { echo "no base tree $B"; exit 2; }
echo "rows: $ROWS"
for tag in base after; do
    T=/tmp/k3-haiku-words/$tag
    O=/tmp/k3-coder-words-$tag
    test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
    # the acceptance makes its own out folder: it must not exist yet (it refuses an existing one); its log stands beside it
    rm -rf "$O" "$O.log"
    cd "$T" || exit 2
    LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list $ROWS > "$O.log" 2>&1
    echo "$tag exit $?"
    cut -c1-200 "$O/results.tsv" 2>/dev/null
done
echo "words runs done $(date '+%H:%M:%S')"
