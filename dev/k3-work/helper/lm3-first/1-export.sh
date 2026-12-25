#!/bin/sh
# 1-export.sh STAMP: exports the kernel 217 sources (commit 9685b27632) into a new folder under /tmp (helper, 25 December 2026).
# It runs inside WSL, through room_wsl.sh. The folder must not exist yet.
S=${1:?the stamp}
T=/tmp/k3-helper-lm3-217-$S
[ ! -e "$T" ] || { echo "the folder is there already: $T" >&2; exit 2; }
mkdir "$T" || exit 2
git -c safe.directory='*' -C /mnt/c/Nyasha_Planet/LMX archive 9685b27632 -- . ':(exclude)dev' ':(exclude)html/search-index' ':(exclude)lmx-dev/old' | tar -x -C "$T" || exit 2
echo "folder: $T"
echo "tool COMMIT: $(cat /home/mtk/k3-tool/COMMIT)"
ls -la /home/mtk/k3-tool
ls "$T/lmx-dev/kernel-3"
echo "kernel files: $(ls "$T/lmx-dev/kernel-3/kernel" | wc -l); test files: $(ls "$T/lmx-dev/kernel-3/tests" | wc -l)"
