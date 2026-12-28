#!/bin/sh
# rows_run.sh (haiku, 28 December 2026): the fence rows on the tool of generation gen5 (kernel 231's reader and printer together), through the
# WSL room. The tree is a copy of gen5's tree with the rows in its programs folder and rows-gen5.tsv added to its acceptance table.
set -u
SRC=/tmp/k3-haiku-fence-gen5/tree
T=/tmp/k3-haiku-fence-rows/tree
TOOL=/tmp/k3-haiku-fence-gen5/out/b/3/lmx
OUT=/tmp/k3-coder-haiku-fence-rows/out
ROWS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/fence
test -x "$TOOL" && test -f "$TOOL.lmx" || { echo "no tool with its text: $TOOL"; exit 2; }
rm -rf /tmp/k3-haiku-fence-rows
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs/fence" || exit 2
cp "$ROWS"/rows/*.lmx "$T/lmx-dev/kernel-3/programs/fence/" || exit 2
cat "$ROWS/rows-gen5.tsv" >> "$T/tools/lmx_dev/acceptance_cases.tsv" || exit 2
NAMES=$(cut -f1 "$ROWS/rows-gen5.tsv" | tr '\n' ' ')
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "fence rows exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200
echo "fence rows done $(date '+%H:%M:%S')"
