#!/bin/sh
# probe-build.sh (helper, 28 December 2026; coder's probes of one word, one record, on the released kernel 230, commit be5e0b91d): the kernel and the tools of
# the archive, the probes of this folder (probes/) in tests/, and the acceptance with the released tool (LMX_RELEASED_TOOL), one case at a time. ARCHIVE is the
# tar of `git archive be5e0b91d lmx-dev/kernel-3 tools`, given in the environment. The tree is made in /tmp; the output goes to /tmp/k3-coder-helper-probe230.
# Through tools/lmx_dev/room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
HERE=$REPO/dev/k3-work/helper/one-word-one-record
T=/tmp/k3-helper-probe230/tree
OUT=/tmp/k3-coder-helper-probe230
TOOL=${LMX_RELEASED_TOOL:?set LMX_RELEASED_TOOL to the path of the released tool inside WSL}
: "${ARCHIVE:?set ARCHIVE to the tar of git archive be5e0b91d lmx-dev/kernel-3 tools}"
rm -rf /tmp/k3-helper-probe230 "$OUT"
mkdir -p "$T" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
ln -s "$REPO/third_party" "$T/third_party" || exit 2
cp "$HERE"/probes/*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$HERE/rows.tsv" "$T/rows.tsv" || exit 2
cd "$T" || exit 2
echo "== the released kernel 230 with the probes; the tool $TOOL"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --table "$T/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null
echo "== done"
