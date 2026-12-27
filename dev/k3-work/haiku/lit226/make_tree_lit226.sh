#!/bin/sh
# make_tree_lit226.sh (haiku, 26 Dec 2026): the 224 tree of commit a705e6c4e with the literal mend applied, in /tmp/k3-lit226/tree (WSL).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
# The tree is an archive without git: the commit is written to .k3-work beside it (as tools/k3_work.sh reads it).
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-lit226/tree
rm -rf /tmp/k3-lit226/tree || exit 2
mkdir -p "$T" || exit 2
cd "$REPO" || exit 2
git -c safe.directory='*' archive a705e6c4e | tar -x -C "$T" || exit 2
echo a705e6c4e > "$T/.k3-work"
python3 -I -B "$REPO/dev/k3-work/haiku/lit226/apply_literal226.py" "$T" || exit 3
echo "walk.lm2 sha $(sha256sum "$T/lmx-dev/kernel-3/kernel/walk.lm2" | cut -c1-16) lines $(wc -l < "$T/lmx-dev/kernel-3/kernel/walk.lm2")"
echo "tree ready"
