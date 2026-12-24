#!/bin/bash
# j162_chain.sh (haiku, 23 December 2026, for the turn cases through join162's interpreter): the tree of the committed join162 commit 1a47c49fa
# (its lmx-dev/kernel-3 and tools/lmx_dev, read from the worktree with git archive; the worktree's uncommitted changes are NOT taken), the
# generation-1 tool is the generation-3 tool of j161 (binary and text, without its C beside it), then the generation chain on that tree.
# The generation-3 tool of this tree is /tmp/k3-coder-fast-j162/generations/b/3. Runs through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
set -u
# the archive is made on the Windows side (git archive 1a47c49fa of the worktree, its own .git path is a Windows path WSL cannot follow):
#   git -C "C:/Nyasha_Planet/worktrees/join162" archive 1a47c49fa lmx-dev/kernel-3 tools/lmx_dev > <scratch>/j162.tar
TAR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/j162.tar
TREE=/tmp/k3-j162/tree
TOOL1=/tmp/k3-j162-tool1
[ -e /tmp/k3-j162 ] && { echo "exists: /tmp/k3-j162"; exit 2; }
mkdir -p "$TREE" "$TOOL1" || exit 2
tar -x -C "$TREE" -f "$TAR" || exit 2
cp /tmp/k3-coder-fast-j161/generations/b/3/lmx /tmp/k3-coder-fast-j161/generations/b/3/lmx.lmx "$TOOL1/" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$'); tool1: $(ls "$TOOL1" | tr '\n' ' ')"
echo "J162-SETUP-END"
bash "$TREE/tools/lmx_dev/fast_check_wsl.sh" j162 "$TREE" "$TOOL1" endturn_not_reached
echo "J162-CHAIN-END $?"
