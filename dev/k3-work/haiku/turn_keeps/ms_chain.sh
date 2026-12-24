#!/bin/bash
# ms_chain.sh (haiku, 23 December 2026, for mac-sonnet's read of \count): the tree of main 8c9fff2d0 (its lmx-dev/kernel-3 and tools/lmx_dev, archived
# on the Windows side: git archive 8c9fff2d0 lmx-dev/kernel-3 tools/lmx_dev > ms.tar) with mac-sonnet's interpreter.lm2 of its folder at that commit
# laid over kernel/ (saved as ms-interpreter.lm2 on the Windows side). The generation-1 tool is the generation-3 tool of haiku-be50 (binary and text,
# without its C beside it); then the generation chain under the name haiku-ms. Its generation-3 tool: /tmp/k3-coder-fast-haiku-ms/generations/b/3/lmx.
# Runs through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
set -u
S=${HAIKU_SCRATCH:?set HAIKU_SCRATCH to the scratch folder, a WSL path}
TREE=/tmp/k3-haiku-ms/tree
TOOL1=/tmp/k3-haiku-ms-tool1
NAME=haiku-ms
[ -e /tmp/k3-haiku-ms ] && { echo "exists: /tmp/k3-haiku-ms"; exit 2; }
mkdir -p "$TREE" "$TOOL1" || exit 2
tar -x -C "$TREE" -f "$S/ms.tar" || exit 2
cp "$S/ms-interpreter.lm2" "$TREE/lmx-dev/kernel-3/kernel/interpreter.lm2" || exit 2
cp /tmp/k3-coder-fast-haiku-be50/generations/b/3/lmx /tmp/k3-coder-fast-haiku-be50/generations/b/3/lmx.lmx "$TOOL1/" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$'); tool1: $(ls "$TOOL1" | tr '\n' ' ')"
echo "MS-SETUP-END"
bash "$TREE/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$TREE" "$TOOL1" endturn_not_reached
echo "MS-CHAIN-END $?"
