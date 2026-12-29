#!/bin/sh
# frozen_writer_run.sh (haiku, 28 December 2026): writer_marks on the WHOLE frozen checkout (refs/opus/frozen231, cb65c958f), with the
# gen6 tool that passed it before the shares of 231. Tests whether the red (exit 4) is a missing file: the whole checkout is extracted,
# nothing is laid over it. Output under /tmp/k3-coder-haiku-frozen-writer/out.
set -u
TAR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/frozen231.tar
T=/tmp/k3-haiku-frozen231/tree
TOOL=/tmp/k3-coder-fast-haiku-gen6/generations/b/3/lmx
OUT=/tmp/k3-coder-haiku-frozen-writer/out
test -x "$TOOL" || { echo "no gen6 tool"; exit 2; }
test -f "$TAR" || { echo "no frozen archive"; exit 2; }
rm -rf /tmp/k3-haiku-frozen231 && mkdir -p "$T" || exit 2
tar xf "$TAR" -C "$T" || { echo "extract failed"; exit 2; }
test -f "$T/lmx-dev/kernel-3/tests/writer_marks.lm2" || { echo "no writer_marks in the frozen tree"; exit 2; }
rm -rf "$(dirname "$OUT")" && mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list writer_marks > "$OUT.log" 2>&1
echo "writer_marks on the whole frozen checkout: exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-240
echo "--- the test's own lines:"
grep -h "writer_marks:\|^different\|^unread\|^refused" "$OUT"/*/run.err "$OUT"/*/*.err 2>/dev/null | head -n 20 | cut -c1-240
echo "--- frozen tree: samples of tests/parser present: $(ls "$T/tests/parser" 2>/dev/null | wc -l)"
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "frozen writer done $(date '+%H:%M:%S')"
