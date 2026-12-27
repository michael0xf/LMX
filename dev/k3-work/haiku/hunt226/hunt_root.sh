#!/bin/sh
# hunt_root.sh (haiku, 27 Dec 2026): the kernel tree of the 226 commit ae6ce71a4 for the hunt, the part the case preparer and the table need:
# lmx-dev/kernel-3 and tools/lmx_dev. Made by git archive into /tmp/k3-haiku-hunt/root226 (WSL scratch, not in the repository).
set -u
H=/tmp/k3-haiku-hunt
R=/mnt/c/Nyasha_Planet/LMX
mkdir -p "$H/root226" || exit 2
git -C "$R" archive ae6ce71a4 lmx-dev/kernel-3 tools/lmx_dev | tar -x -C "$H/root226" || { echo "ARCHIVE FAILED"; exit 3; }
for f in tools/lmx_dev/prepare_case.sh tools/lmx_dev/acceptance_cases.tsv lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests; do
  [ -e "$H/root226/$f" ] || { echo "MISSING $f"; exit 4; }
done
echo "root226 ready: table rows $(grep -vc '^#' "$H/root226/tools/lmx_dev/acceptance_cases.tsv"), kernel files $(ls "$H/root226/lmx-dev/kernel-3/kernel" | wc -l), test files $(ls "$H/root226/lmx-dev/kernel-3/tests" | wc -l)"
