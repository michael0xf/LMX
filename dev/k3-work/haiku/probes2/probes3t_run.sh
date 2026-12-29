#!/bin/sh
# probes3t_run.sh (haiku, 28 December 2026): the coder's probes on the 230 tool: whether a text read by sys.fromLmx sees a method of the running
# program by name (and by a reference passed into the read graph), and the throws controls of book 10.3. The tool /home/mtk/k3-tool/lmx;
# a copy of the base tree of 230 (Sonnet's export with apply_words.py) and a copy of its acceptance table; the rows go to the copy only.
set -u
SRC=/tmp/k3-haiku-base230-s/tree
T=/tmp/k3-haiku-probes3t/tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-haiku-probes3t/out
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/probes2
test -x "$TOOL" || { echo "no released 230 tool"; exit 2; }
test -f "$SRC/lmx-dev/kernel-3/tests/sljit_emit.lm2" || { echo "no base tree $SRC"; exit 2; }
test -f "$P/probes3-tests-rows.tsv" || { echo "no rows"; exit 2; }
rm -rf /tmp/k3-haiku-probes3t
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs/probes2" || exit 2
cp "$P"/programs/*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
cat "$P/probes3-tests-rows.tsv" >> "$T/tools/lmx_dev/acceptance_cases.tsv" || exit 2
NAMES=$(cut -f1 "$P/probes3-tests-rows.tsv" | tr '\n' ' ')
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "probes2 exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-260
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "probes2 done $(date '+%H:%M:%S')"
