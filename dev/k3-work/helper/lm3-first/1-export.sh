#!/bin/sh
# 1-export.sh STAMP: exports the kernel sources of one commit into a new folder under /tmp (helper, 25 December 2026). The commit is C (default
# 9685b27632, kernel 217); the kernel number K (default 217) names the folder: K=218 C=05ae3c39d2 sh 1-export.sh 20261225-218 gives /tmp/k3-helper-lm3-218-...
# It runs inside WSL, through room_wsl.sh. The folder must not exist yet; the tool (/home/mtk/k3-tool) must be built from the same commit.
S=${1:?the stamp}
K=${K:-217}
C=${C:-9685b27632}
T=/tmp/k3-helper-lm3-$K-$S
[ ! -e "$T" ] || { echo "the folder is there already: $T" >&2; exit 2; }
mkdir "$T" || exit 2
git -c safe.directory='*' -C /mnt/c/Nyasha_Planet/LMX archive "$C" -- . ':(exclude)dev' ':(exclude)html/search-index' ':(exclude)lmx-dev/old' | tar -x -C "$T" || exit 2
echo "folder: $T"
echo "tool COMMIT: $(cat /home/mtk/k3-tool/COMMIT)"
ls -la /home/mtk/k3-tool
ls "$T/lmx-dev/kernel-3"
echo "kernel files: $(ls "$T/lmx-dev/kernel-3/kernel" | wc -l); test files: $(ls "$T/lmx-dev/kernel-3/tests" | wc -l)"
