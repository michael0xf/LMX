#!/bin/bash
# run_parent.sh (haiku, 24 December 2026): the parent check (parent_cells.lm2, with its two lists) on a copy of the kernel tree (T, from 3626c468f),
# run by the shared translator through the acceptance driver with its own table (parent_table.tsv). The out folder stands under /tmp/k3-coder-*.
set -u
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/parent-check
T=${T:-/tmp/k3-haiku-parent-tree}
SRC=${SRC:-/tmp/k3-haiku-tree-3626c468f}
OUT=${OUT:-/tmp/k3-coder-haiku-parent-1}
if [ ! -d "$T" ]; then cp -a "$SRC" "$T" || exit 2; fi
cp "$P/parent_cells.lm2" "$T/lmx-dev/kernel-3/tests/parent_cells.lm2" || exit 2
cp "$P/parent-kernel.txt" "$T/lmx-dev/kernel-3/tests/parent-kernel.txt" || exit 2
cp "$P/parent-programs.txt" "$T/lmx-dev/kernel-3/tests/parent-programs.txt" || exit 2
if [ ! -d "$OUT" ]; then
  bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /home/mtk/k3-tool/lmx "$OUT" --table "$P/parent_table.tsv" ${CASES:-parent_kernel parent_programs}
  echo "PARENT-END $(date +%H:%M:%S) exit $?"
fi
