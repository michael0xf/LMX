#!/bin/sh
# verify-draft.sh (helper, 28 December 2026; opus's request before 231 goes out): my runtime-server draft over the final tool. The tree is
# refs/opus/graph5 (kernel, tools, seed, libraries/sljit) with main's docs/runtime_server/sljit laid beside it; my apply_draft.py is run over that copy;
# my draft-check/run.sh is placed at docs/runtime_server/sljit/check/run.sh (run.sh finds the checkout root four folders up); then run.sh is run with
# the final tool (tg5, generation tool-gcc). The first line of run.out says PASS or the step that failed. Through room_wsl_q.sh only.
# TREE_TAR is git archive refs/opus/graph5 lmx-dev tools seed; SLJIT_TAR is git archive main docs/runtime_server/sljit.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-draft-check/tree
OUT=/tmp/k3-coder-helper-draft-check
TOOL=/tmp/k3-coder-fast-tg5/generations/tool-gcc/lmx
: "${TREE_TAR:?set TREE_TAR to the tar of git archive refs/opus/graph5 lmx-dev tools seed}"
: "${SLJIT_TAR:?set SLJIT_TAR to the tar of git archive main docs/runtime_server/sljit}"
rm -rf /tmp/k3-helper-draft-check "$OUT"
mkdir -p "$T" "$OUT" || exit 2
tar -x -f "$TREE_TAR" -C "$T" || exit 2
tar -x -f "$SLJIT_TAR" -C "$T" || exit 2
mkdir -p "$T/docs/runtime_server/sljit/check" || exit 2
cp "$REPO/dev/k3-work/helper/draft-check/run.sh" "$T/docs/runtime_server/sljit/check/run.sh" || exit 2
echo "== apply_draft.py over the tree copy (the draft is docs/runtime_server/sljit)"
python3 -I "$REPO/dev/k3-work/helper/draft-state/apply_draft.py" "$T" > "$OUT/apply.out" 2>&1
echo "apply_draft exit $?"
tail -n 3 "$OUT/apply.out"
echo "== run.sh with the final tool tg5 (tool-gcc)"
sh "$T/docs/runtime_server/sljit/check/run.sh" "$TOOL" "$OUT/run" > "$OUT/run.out" 2>&1
echo "run.sh exit $?"
echo "== run.out, first line and the last three lines"
head -n 1 "$OUT/run.out"
tail -n 3 "$OUT/run.out"
echo "== done"
