#!/bin/sh
# fork_probe/probe.sh (helper, 26 December 2026): translates probe.lm2 with the tool of the earlier fixed point (read only), and greps the
# product's C text for the process calls. Runs in WSL through tools/lmx_dev/room_wsl_q.sh. Output in /tmp/share-trial-helper/cases/fork_probe.
set -u
TOOL=/tmp/k3-coder-fast-helper-l1c/generations/tool-gcc/lmx
KERNEL3=/tmp/helper-gen/lmx-dev/kernel-3
HERE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
SRC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/fork_probe/probe.lm2
W=/tmp/share-trial-helper/cases/fork_probe
rm -rf "$W" && mkdir -p "$W/product" || exit 2
LMX_PACKAGES=/tmp/share-trial-helper/libs LMX_CASE_PACKAGES= sh "$HERE/prepare_case.sh" "$KERNEL3" "$W/sources" "$SRC" 'ForkProbe\run' > "$W/prepare.out" 2>&1
echo "prepare exit $?"; head -n 4 "$W/prepare.out" | cut -c1-200
cd "$W" && ( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err" )
echo "tool exit $?"
head -n 5 "$W/tool.out" "$W/tool.err" | cut -c1-200
echo "--- process calls in the product's C:"
grep -n "fork\|getpid\|unistd" "$W/product/lmx.c" 2>/dev/null | head -n 10 | cut -c1-200
echo "(end)"
