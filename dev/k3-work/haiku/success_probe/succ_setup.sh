#!/bin/bash
# succ_setup.sh (haiku, 23 December 2026, for fifth): a tree of origin/main (its lmx-dev/kernel-3 and tools/lmx_dev), with fifth's kernel files
# turn.lm2 and walk.lm2 of dev/k3-work/fifth/success/kernel laid over kernel/. Fifth's interpreter.lm2 is NOT on origin/main (there is none in that
# folder), so the interpreter of this tree is main's. Usage: succ_setup.sh <tag>   (makes /tmp/k3-succ-<tag>/tree)
set -u
T=$1
H=/mnt/c/Nyasha_Planet/LMX
TREE=/tmp/k3-succ-$T/tree
[ -e "/tmp/k3-succ-$T" ] && { echo "exists: /tmp/k3-succ-$T"; exit 2; }
mkdir -p "$TREE/lmx-dev/kernel-3" || exit 2
git -C "$H" archive origin/main lmx-dev/kernel-3 | tar -x -C "$TREE/lmx-dev/kernel-3" --strip-components=2 || exit 2
git -C "$H" archive origin/main tools/lmx_dev | tar -x -C "$TREE" || exit 2
git -C "$H" show origin/main:dev/k3-work/fifth/success/kernel/turn.lm2 > "$TREE/lmx-dev/kernel-3/kernel/turn.lm2" || exit 2
git -C "$H" show origin/main:dev/k3-work/fifth/success/kernel/walk.lm2 > "$TREE/lmx-dev/kernel-3/kernel/walk.lm2" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$')"
echo "SUCC-SETUP-END $T"
