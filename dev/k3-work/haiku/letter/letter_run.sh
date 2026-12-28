#!/bin/sh
# letter_run.sh (haiku, 28 December 2026): the two book programs of the LETTER check, DIRECT and LETTER (make_letter.py), on the tool of
# generation gen5 (kernel 231 with the fence and the printer: b/3 of /tmp/k3-haiku-fence-gen5), through the WSL room.
# The tree is a copy of gen5's tree with the four programs in programs/letter and letter-rows.tsv added to its acceptance table.
set -u
SRC=/tmp/k3-haiku-fence-gen5/tree
T=/tmp/k3-haiku-letter-rows/tree
TOOL=/tmp/k3-haiku-fence-gen5/out/b/3/lmx
OUT=/tmp/k3-coder-haiku-letter-rows/out
ROWS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/letter
test -x "$TOOL" && test -f "$TOOL.lmx" || { echo "no tool with its text: $TOOL"; exit 2; }
test -d "$SRC/lmx-dev/kernel-3" || { echo "no gen5 tree: $SRC"; exit 2; }
rm -rf /tmp/k3-haiku-letter-rows
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs/letter" || exit 2
cp "$ROWS"/book230_*.lm2 "$T/lmx-dev/kernel-3/programs/letter/" || exit 2
cat "$ROWS/letter-rows.tsv" >> "$T/tools/lmx_dev/acceptance_cases.tsv" || exit 2
NAMES=$(cut -f1 "$ROWS/letter-rows.tsv" | tr '\n' ' ')
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "letter rows exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200
echo "letter rows done $(date '+%H:%M:%S')"
