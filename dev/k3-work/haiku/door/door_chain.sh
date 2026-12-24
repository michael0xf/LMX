#!/bin/bash
# door_chain.sh (haiku, 23 December 2026, for mac-opus's text door): the tree of main 7ff5a2c0a (its lmx-dev/kernel-3 with the door's kernel files,
# and tools/lmx_dev), archived on the Windows side (git archive HEAD lmx-dev/kernel-3 tools/lmx_dev > door.tar); the generation-1 tool is the
# generation-3 tool of j161 (binary and text, without its C beside it); then the generation chain on that tree under the name haiku-door.
# Its generation-3 tool: /tmp/k3-coder-fast-haiku-door/generations/b/3/lmx. Runs through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
set -u
TAR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/door.tar
TREE=/tmp/k3-haiku-door/tree
TOOL1=/tmp/k3-haiku-door-tool1
NAME=haiku-door
[ -e /tmp/k3-haiku-door ] && { echo "exists: /tmp/k3-haiku-door"; exit 2; }
mkdir -p "$TREE" "$TOOL1" || exit 2
tar -x -C "$TREE" -f "$TAR" || exit 2
cp /tmp/k3-coder-fast-j161/generations/b/3/lmx /tmp/k3-coder-fast-j161/generations/b/3/lmx.lmx "$TOOL1/" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$'); tool1: $(ls "$TOOL1" | tr '\n' ' ')"
echo "DOOR-SETUP-END"
bash "$TREE/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$TREE" "$TOOL1" endturn_not_reached
echo "DOOR-CHAIN-END $?"
