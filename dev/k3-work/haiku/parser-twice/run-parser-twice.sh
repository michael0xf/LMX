#!/bin/sh
# run-parser-twice.sh (haiku, 28 December 2026; sonnet, for 231): the row parser_twice (parser_twice.lm2 in my folder) on a copy of sonnet's 231 tree
# (/tmp/k3-tree-sonnet-231), with the tool of its generation 3 (/tmp/k3-coder-fast-sonnet231/generations/b/3/lmx). It waits for GENERATIONS EQUAL in the
# log of that check first. The copy is mine: nothing is written into sonnet's tree. Runs through the WSL room (room_wsl.sh) only.
TOOL=/tmp/k3-coder-fast-sonnet231/generations/b/3/lmx
LOG=/tmp/k3-coder-fast-sonnet231/log
SRC=/tmp/k3-tree-sonnet-231
D=/tmp/k3-haiku-parser-twice
T=$D/tree
O=/tmp/k3-coder-haiku-parser-twice/out
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/parser-twice
grep -q "GENERATIONS EQUAL" "$LOG" 2>/dev/null || { echo "no GENERATIONS EQUAL in $LOG yet"; exit 2; }
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
test -d "$SRC/lmx-dev/kernel-3" || { echo "no tree $SRC"; exit 2; }
test -f "$S/parser_twice.lm2" || { echo "no program $S/parser_twice.lm2"; exit 2; }
rm -rf "$D" "$O" "$O.log"
mkdir -p "$T" "$(dirname "$O")" || { echo "mkdir failed"; exit 2; }
(cd "$SRC" && tar cf - .) 2> "$D/tar.err" | (cd "$T" && tar xf - 2>> "$D/tar.err")
n=$(find "$T" | wc -l)
m=$(find "$SRC" | wc -l)
[ "$n" = "$m" ] || { echo "copy incomplete: $n of $m entries"; exit 2; }
cp "$S/parser_twice.lm2" "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the program failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
test -f "$C" || { echo "no table $C"; exit 2; }
echo "neighbour row (format of the entry column): $(grep '^parser_service' "$C" | head -n 1 | cut -c1-160)"
if ! grep -q "^parser_twice[[:space:]]" "$C"; then
    [ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
    printf 'parser_twice\tparser_twice.lm2\tParserTwiceCheck\\run\t0\ttwo parsers of one context (haiku, 28 December)\n' >> "$C"
fi
cd "$T" || { echo "no cd"; exit 2; }
LMX_KEEP=0 LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list parser_twice > "$O.log" 2>&1
echo "parser_twice exit $?"
cut -c1-240 "$O/results.tsv" 2>/dev/null
echo "parser_twice done $(date '+%H:%M:%S')"
