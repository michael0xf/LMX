#!/bin/sh
# hunt_root.sh (haiku, 27 Dec 2026): the tree of the 226 commit ae6ce71a4 for the hunt, the part the case preparer and the table need:
# lmx-dev/kernel-3 (kernel and tests), tools/lmx_dev (the preparer and the table), tools/lm3 (the preparation program's sources and build)
# and lmx-dev/libraries (the packages the table's rows name). Made by git archive into /tmp/k3-haiku-hunt/root226 (WSL scratch, not in the repository).
set -u
H=/tmp/k3-haiku-hunt
R=/mnt/c/Nyasha_Planet/LMX
mkdir -p "$H/root226" || exit 2
git -C "$R" archive ae6ce71a4 lmx-dev/kernel-3 tools/lmx_dev tools/lm3 lmx-dev/libraries | tar -x -C "$H/root226" || { echo "ARCHIVE FAILED"; exit 3; }
for f in tools/lmx_dev/prepare_case.sh tools/lmx_dev/prepare_program.sh tools/lmx_dev/acceptance_cases.tsv tools/lm3/build.sh tools/lm3/case/prepare.lm2 tools/lm3/case/case.lm2 lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests lmx-dev/libraries; do
  [ -e "$H/root226/$f" ] || { echo "MISSING $f"; exit 4; }
done
echo "root226 ready: table rows $(grep -vc '^#' "$H/root226/tools/lmx_dev/acceptance_cases.tsv"), kernel files $(ls "$H/root226/lmx-dev/kernel-3/kernel" | wc -l), test files $(ls "$H/root226/lmx-dev/kernel-3/tests" | wc -l), library folders $(ls "$H/root226/lmx-dev/libraries" | wc -l)"
