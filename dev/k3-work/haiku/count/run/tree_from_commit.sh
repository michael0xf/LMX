#!/bin/sh
# tree_from_commit.sh COMMIT (haiku, 24 December 2026, Git Bash on Windows): the kernel tree of COMMIT for one interpreted count: git archive of its
# lmx-dev/kernel-3, tools, seed and third_party, kept as a tar in the agent's scratch folder and extracted in WSL to /tmp/k3-haiku-tree-COMMIT.
# Nothing is removed; if the WSL folder exists, it is kept as it is.
set -u
C=${1:?commit}
S=C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/count
mkdir -p "$S" || exit 2
git -C "C:/Nyasha_Planet/LMX" archive --format=tar "$C" lmx-dev/kernel-3 lmx-dev/libraries tools seed third_party > "$S/tree-$C.tar" || exit 3
wsl.exe -d Ubuntu --exec bash -c "if [ -e /tmp/k3-haiku-tree-$C ]; then echo 'tree exists: /tmp/k3-haiku-tree-$C'; else mkdir -p /tmp/k3-haiku-tree-$C && tar -x -C /tmp/k3-haiku-tree-$C -f /mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/count/tree-$C.tar && echo 'extracted /tmp/k3-haiku-tree-$C'; fi; ls /tmp/k3-haiku-tree-$C/lmx-dev/kernel-3/kernel | wc -l"
