#!/bin/bash
# keeps163_chain.sh (haiku, 23 December 2026, for opus's rule on the turn cases): the tree of the committed HEAD 2e11a653b of the join163 worktree
# (archived on the Windows side, tar given below: git -C worktree archive 2e11a653b lmx-dev/kernel-3 tools/lmx_dev; the worktree's uncommitted
# changes are NOT in it), the generation-1 tool is the generation-3 tool of j161 (binary and text, without its C beside it), then the generation
# chain on that tree under the name haiku-keeps163. Its generation-3 tool: /tmp/k3-coder-fast-haiku-keeps163/generations/b/3/lmx.
# Runs through the room: bash tools/lmx_dev/room_wsl.sh bash <this>. Processes of this chain are ended by their pids, never by a name.
set -u
TAR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/j163.tar
TREE=/tmp/k3-haiku-keeps163/tree
TOOL1=/tmp/k3-haiku-keeps163-tool1
NAME=haiku-keeps163
[ -e /tmp/k3-haiku-keeps163 ] && { echo "exists: /tmp/k3-haiku-keeps163"; exit 2; }
mkdir -p "$TREE" "$TOOL1" || exit 2
tar -x -C "$TREE" -f "$TAR" || exit 2
cp /tmp/k3-coder-fast-j161/generations/b/3/lmx /tmp/k3-coder-fast-j161/generations/b/3/lmx.lmx "$TOOL1/" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$'); tool1: $(ls "$TOOL1" | tr '\n' ' ')"
echo "KEEPS163-SETUP-END"
bash "$TREE/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$TREE" "$TOOL1" endturn_not_reached
echo "KEEPS163-CHAIN-END $?"
