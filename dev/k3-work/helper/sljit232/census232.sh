#!/bin/sh
# census232.sh (helper, 29 December 2026; sonnet's handover, section «Running the census outside WSL»): the census of the final tree after the six
# parts and the draft (/tmp/k3-helper-sljit232/tree), on a copy of it, with the tool of the last check (generation tool-gcc of part 6).
# run_whole.py writes the harnesses into the copy; the acceptance runs the rows of run_whole.tsv with LMX_CASE_CLOSURE. Through room_wsl.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
S=$REPO/dev/k3-work/sonnet
SRC=/tmp/k3-helper-sljit232/tree
TREE=/tmp/k3-helper-sljit232/census-tree
CORPUS=/tmp/k3-helper-sljit232/corpus
OUT=/tmp/k3-coder-helper-sljit232-census
TOOLDIR=/tmp/k3-coder-fast-s232p6/generations/tool-gcc
TOOL=$TOOLDIR/lmx
test -x "$TOOL" && test -f "$TOOLDIR/lmx.lmx" || { echo "no tool with lmx.lmx at $TOOLDIR"; exit 2; }
rm -rf "$TREE" "$CORPUS" "$OUT"
cp -a "$SRC" "$TREE" || exit 2
mkdir -p "$CORPUS" || exit 2
while read -r n; do
    mkdir -p "$CORPUS/$n" && : > "$CORPUS/$n/aug.lm2" || exit 2
done < "$S/census/corpus-names.txt"
python3 -I "$S/census/run_whole.py" "$TREE" "$CORPUS" > "$OUT.harness.out" 2>&1
code=$?
echo "run_whole.py exit $code; rows: $(wc -l < "$TREE/run_whole.tsv" 2>/dev/null)"
[ "$code" -eq 0 ] || { tail -n 8 "$OUT.harness.out"; exit 2; }
export LMX_CASE_CLOSURE="$TREE/run_whole_closure.sh"
cd "$TREE" || exit 2
LMX_CASE_WAY=short LMX_KEEP=0 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$TREE" "$TOOL" "$OUT" --jobs 2 --table "$TREE/run_whole.tsv" $(cut -f1 "$TREE/run_whole.tsv")
echo "census acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null
echo "== census done"
