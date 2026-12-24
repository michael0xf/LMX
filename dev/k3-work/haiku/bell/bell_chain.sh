#!/bin/bash
# bell_chain.sh (haiku, 23 December 2026, for speed's bell on Windows): the tree of main fd82aa407 (its lmx-dev/kernel-3 and tools/lmx_dev) with
# speed's kernel/platform.lm2 and tests/bell.lm2 of dev/k3-work/speed/kernel-3 laid over it; the generation-1 tool is the generation-3 tool of
# j161 (binary and text, without its C beside it); then the generation chain on that tree (generations equal, one case of its acceptance).
# The generation-3 tool of this tree is /tmp/k3-coder-fast-bell/generations/b/3. Runs through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
set -u
H=/mnt/c/Nyasha_Planet/LMX
# the base is the shared commit 2716ce893 (opus, 23 December: the tool of it refuses older trees); speed's two files are taken from fd82aa407
BASE=2716ce893
SPEED=fd82aa407
TREE=/tmp/k3-bell/tree
TOOL1=/tmp/k3-bell-tool1
[ -e /tmp/k3-bell ] && { echo "exists: /tmp/k3-bell"; exit 2; }
mkdir -p "$TREE/lmx-dev/kernel-3" "$TOOL1" || exit 2
git -C "$H" archive $BASE lmx-dev/kernel-3 | tar -x -C "$TREE/lmx-dev/kernel-3" --strip-components=2 || exit 2
git -C "$H" archive $BASE tools/lmx_dev | tar -x -C "$TREE" || exit 2
git -C "$H" show $SPEED:dev/k3-work/speed/kernel-3/kernel/platform.lm2 > "$TREE/lmx-dev/kernel-3/kernel/platform.lm2" || exit 2
git -C "$H" show $SPEED:dev/k3-work/speed/kernel-3/tests/bell.lm2 > "$TREE/lmx-dev/kernel-3/tests/bell.lm2" || exit 2
cp /tmp/k3-coder-fast-j161/generations/b/3/lmx /tmp/k3-coder-fast-j161/generations/b/3/lmx.lmx "$TOOL1/" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$'); tool1: $(ls "$TOOL1" | tr '\n' ' ')"
echo "BELL-SETUP-END"
bash "$TREE/tools/lmx_dev/fast_check_wsl.sh" bell "$TREE" "$TOOL1" endturn_not_reached
echo "BELL-CHAIN-END $?"
