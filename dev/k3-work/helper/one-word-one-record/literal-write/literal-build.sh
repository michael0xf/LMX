#!/bin/sh
# literal-build.sh (helper, 28 December 2026; coder's literal-write probes on the released kernel 230, commit be5e0b91d): the kernel and the tools of the
# archive, the six probes of this folder (literal_*.lm2) in tests/, and the acceptance with the released tool (LMX_RELEASED_TOOL), one case at a time.
# ARCHIVE is the tar of `git archive be5e0b91d lmx-dev/kernel-3 tools`, given in the environment. The tree is made in /tmp; the output goes to
# /tmp/k3-coder-helper-literal230. Through tools/lmx_dev/room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
HERE=$REPO/dev/k3-work/helper/one-word-one-record/literal-write
T=/tmp/k3-helper-literal230/tree
OUT=/tmp/k3-coder-helper-literal230
TOOL=${LMX_RELEASED_TOOL:?set LMX_RELEASED_TOOL to the path of the released tool inside WSL}
: "${ARCHIVE:?set ARCHIVE to the tar of git archive be5e0b91d lmx-dev/kernel-3 tools}"
rm -rf /tmp/k3-helper-literal230 "$OUT"
mkdir -p "$T" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
ln -s "$REPO/third_party" "$T/third_party" || exit 2
cp "$HERE"/literal_*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$HERE/rows.tsv" "$T/rows.tsv" || exit 2
cd "$T" || exit 2
echo "== the released kernel 230 with the literal-write probes; the tool $TOOL"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --table "$T/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null
echo "== done"
