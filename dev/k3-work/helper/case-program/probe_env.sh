#!/bin/sh
# probe_env.sh (helper, 26 December 2026): reads the trial tool's companion files and the tools this check needs. Light, read-only.
set -u
T=/tmp/k3-coder-fast-j221/generations/b/3
echo "== tool folder"
ls -la "$T" 2>&1 | head -40
echo "== COMMIT beside the tool"
cat "$T/COMMIT" 2>&1 || echo "(no COMMIT file)"
echo "== source export"
ls /tmp/k3-tree-opus-j221 2>&1 | head -30
echo "== python3 and C compilers"
command -v python3 || echo "(no python3)"
command -v gcc || echo "(no gcc)"
command -v clang || echo "(no clang)"
ls -la /home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc 2>&1 || echo "(no tcc)"
echo "== repo case folder"
ls -la /mnt/c/Nyasha_Planet/LMX/tools/lm3/case/ 2>&1 | head -20
echo "== memory"
free -m 2>&1 | head -3
echo "== done"
