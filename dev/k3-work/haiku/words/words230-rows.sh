#!/bin/sh
# words230-rows.sh (haiku, 28 December 2026; sonnet's request: the sljit_* and translate_* rows on the 230 base (be5e0b91d) with apply_words.py,
# by the 230 tool /home/mtk/k3-tool/lmx with its text beside it; products not kept; two rows at a time). Through the WSL room only.
T=/tmp/k3-haiku-words230/tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-haiku-words230/out
test -x "$TOOL" && test -f /home/mtk/k3-tool/lmx.lmx || { echo "no 230 tool with its text"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
NAMES=$(cut -f1 "$T/tools/lmx_dev/acceptance_cases.tsv" | grep -E '^(sljit_|translate_)' | tr '\n' ' ')
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "acceptance exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-160
echo "words230 rows done $(date '+%H:%M:%S')"
