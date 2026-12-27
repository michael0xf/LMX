#!/bin/sh
# told-chain.sh (helper, 27 December 2026): one chain of the helper's heavy checks, one at a time (each through the room). It waits until the fast
# check of the conditional patch has written FAST-DONE; then clean-check3 on the second 226 commit (ae6ce71a4); then the two book examples on the tool
# before the patch (/tmp/k3-opus-t226c/lmx) and on the tool of the patched check (generation 3). Outputs: /tmp/k3-helper-*.out. Repository only read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 2
LOG=/tmp/k3-coder-fast-helper-told227/log
i=0
while ! grep -q FAST-DONE "$LOG" 2>/dev/null; do
    sleep 60
    i=$((i + 1))
    if [ "$i" -gt 240 ]; then echo "the fast check did not finish in four hours"; exit 3; fi
done
echo "fast check: $(tail -n 1 "$LOG" | cut -c1-200)"
env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh bash dev/k3-work/helper/checks/clean-check3.sh ae6ce71a4 > /tmp/k3-helper-clean3.out 2>&1
echo "clean-check3 rc=$?"
env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/conditional-type/told-books.sh /tmp/k3-opus-t226c/lmx /tmp/k3-helper-books-before.out > /tmp/k3-helper-books-before.room 2>&1
echo "books before rc=$?"
AFTER=/tmp/k3-coder-fast-helper-told227/generations/b/3/lmx
if [ -x "$AFTER" ]; then
    env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/conditional-type/told-books.sh "$AFTER" /tmp/k3-helper-books-after.out > /tmp/k3-helper-books-after.room 2>&1
    echo "books after rc=$?"
else
    echo "no patched tool at $AFTER"
fi
echo "=== chain done"
