#!/bin/bash
# succ2_chain.sh (haiku, 23 December 2026, for fifth): the tree of fifth's base f472c8b6b (its lmx-dev/kernel-3 and tools/lmx_dev) with fifth's
# interpreter.lm2, turn.lm2 and walk.lm2 of dev/k3-work/fifth/success/kernel as on a360e0436 laid over kernel/; the generation-1 tool is the
# generation-3 tool of j159 (its binary and its text, without its C beside it); then the generation chain on that tree (generations equal, and
# one case of its acceptance). The tool of generation 3 of this tree is then /tmp/k3-coder-fast-succ2/generations/b/3.
set -u
H=/mnt/c/Nyasha_Planet/LMX
BASE=f472c8b6b
SRC=a360e0436
TREE=/tmp/k3-succ2/tree
TOOL1=/tmp/k3-succ2-tool1
[ -e /tmp/k3-succ2 ] && { echo "exists: /tmp/k3-succ2"; exit 2; }
mkdir -p "$TREE/lmx-dev/kernel-3" "$TOOL1" || exit 2
git -C "$H" archive $BASE lmx-dev/kernel-3 | tar -x -C "$TREE/lmx-dev/kernel-3" --strip-components=2 || exit 2
git -C "$H" archive $BASE tools/lmx_dev | tar -x -C "$TREE" || exit 2
for f in interpreter turn walk; do
  git -C "$H" show $SRC:dev/k3-work/fifth/success/kernel/$f.lm2 > "$TREE/lmx-dev/kernel-3/kernel/$f.lm2" || exit 2
done
cp /tmp/k3-coder-fast-j159/generations/b/3/lmx /tmp/k3-coder-fast-j159/generations/b/3/lmx.lmx "$TOOL1/" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$'); tool1: $(ls "$TOOL1" | tr '\n' ' ')"
echo "SUCC2-SETUP-END"
bash "$TREE/tools/lmx_dev/fast_check_wsl.sh" succ2 "$TREE" "$TOOL1" endturn_not_reached
echo "SUCC2-CHAIN-END $?"
