#!/bin/sh
# faults_run.sh (haiku, 28 December 2026): the translator fault of a text literal declared @KernelLmx, and the throws probes of the [*]
# call (the controls of the copy and the name in one throws line), on the released 230 tool /home/mtk/k3-tool/lmx, in a copy of the base
# tree of 230 (Sonnet's export with apply_words.py) and a copy of its acceptance table: the rows are added to that copy only, not to main.
# Through the WSL room: ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh sh <this script>.
set -u
SRC=/tmp/k3-haiku-base230-s/tree
T=/tmp/k3-haiku-faults/tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-haiku-faults/out
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/faults
test -x "$TOOL" || { echo "no released 230 tool $TOOL"; exit 2; }
test -f "$SRC/lmx-dev/kernel-3/tests/sljit_emit.lm2" || { echo "no base tree $SRC"; exit 2; }
test -f "$F/faults-rows.tsv" || { echo "no rows $F/faults-rows.tsv"; exit 2; }
rm -rf /tmp/k3-haiku-faults
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs/faults" || exit 2
cp "$F"/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/faults/" || exit 2
cat "$F/faults-rows.tsv" >> "$T/tools/lmx_dev/acceptance_cases.tsv" || exit 2
NAMES=$(cut -f1 "$F/faults-rows.tsv" | tr '\n' ' ')
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "faults exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-260
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "faults done $(date '+%H:%M:%S')"
