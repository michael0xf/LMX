#!/bin/sh
# probe2-build.sh (helper, 28 December 2026; round 2 of coder's one-word probes on the released kernel 230, commit be5e0b91d): the probes of
# probes-v2/ in tests/, rows-v2.tsv, and the acceptance with the released tool (LMX_RELEASED_TOOL), one case at a time. ARCHIVE is the tar of
# `git archive be5e0b91d lmx-dev/kernel-3 tools`. The tree is made in /tmp; the output goes to /tmp/k3-coder-helper-probe230b.
# Through tools/lmx_dev/room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
HERE=$REPO/dev/k3-work/helper/one-word-one-record/probes-v2
T=/tmp/k3-helper-probe230b/tree
OUT=/tmp/k3-coder-helper-probe230b
TOOL=${LMX_RELEASED_TOOL:?set LMX_RELEASED_TOOL to the path of the released tool inside WSL}
: "${ARCHIVE:?set ARCHIVE to the tar of git archive be5e0b91d lmx-dev/kernel-3 tools}"
rm -rf /tmp/k3-helper-probe230b "$OUT"
mkdir -p "$T" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
ln -s "$REPO/third_party" "$T/third_party" || exit 2
cp "$HERE"/probe_*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$HERE/rows-v2.tsv" "$T/rows.tsv" || exit 2
cd "$T" || exit 2
echo "== the released kernel 230, round 2 of the one-word probes; the tool $TOOL"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --table "$T/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null
echo "== done"
