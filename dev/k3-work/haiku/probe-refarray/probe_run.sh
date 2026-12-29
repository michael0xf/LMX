#!/bin/sh
# probe_run.sh (haiku, 28 December 2026): the ten probes of arrays of references (coder's point 48 (a), the store of sys.operators; the
# kernel is not touched). They run on the released 230 tool /home/mtk/k3-tool/lmx, in a copy of the base tree of 230 (Sonnet's export of
# be5e0b91d with apply_words.py) and in a copy of its acceptance table: the rows of the probes are added to that copy only, not to main.
# Through the WSL room: ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh sh <this script>.
set -u
SRC=/tmp/k3-haiku-base230-s/tree
T=/tmp/k3-haiku-probe-refarray/tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-haiku-probe-refarray/out
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/probe-refarray
test -x "$TOOL" || { echo "no released 230 tool $TOOL"; exit 2; }
test -f "$SRC/lmx-dev/kernel-3/tests/sljit_emit.lm2" || { echo "no base tree $SRC (build_base230_s.sh first)"; exit 2; }
test -f "$P/probe-rows.tsv" || { echo "no rows $P/probe-rows.tsv"; exit 2; }
rm -rf /tmp/k3-haiku-probe-refarray
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs/probe_refarray" || exit 2
cp "$P"/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/probe_refarray/" || exit 2
cat "$P/probe-rows.tsv" >> "$T/tools/lmx_dev/acceptance_cases.tsv" || exit 2
NAMES=$(cut -f1 "$P/probe-rows.tsv" | tr '\n' ' ')
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "probe exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-240
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "probe done $(date '+%H:%M:%S')"
