#!/bin/sh
# be5e_pair_run.sh (haiku, 28 December 2026): the pair test alone on the released 230 tool over a clean git archive of be5e0b91d:
# nothing is laid over it. Its purpose: the base that opus's full table calls green, so that the files of the share can be put on it one by one.
set -u
ARCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/be5e0b91d.tar
TOOL=/home/mtk/k3-tool/lmx
T=/tmp/k3-haiku-be5e/tree
OUT=/tmp/k3-coder-haiku-be5e-pair/out
test -x "$TOOL" || { echo "no 230 tool"; exit 2; }
test -f "$ARCH" || { echo "no archive"; exit 2; }
rm -rf /tmp/k3-haiku-be5e
mkdir -p "$T" || exit 2
tar xf "$ARCH" -C "$T" || { echo "extract failed"; exit 2; }
test -f "$T/lmx-dev/kernel-3/tests/pair-refused.lm2" || { echo "no pair files in the archive"; exit 2; }
rm -rf "$(dirname "$OUT")" && mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list pair > "$OUT.log" 2>&1
echo "pair on be5e0b91d exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "be5e_pair done $(date '+%H:%M:%S')"
