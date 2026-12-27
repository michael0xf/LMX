#!/bin/sh
# told-chain2.sh WAIT_PID (helper, 27 December 2026): one chain of the helper's heavy checks, one at a time. It waits until the queued release check
# (WAIT_PID, clean-check3 on ae6ce71a4) has ended; then runs the corrected check of the conditional patch through the room (told-check.sh starts its
# fast check detached); waits until that fast check has written FAST-DONE; then the two book examples on the tool before the patch and on the tool of
# the patched check (generation 3), through the room. Outputs in /tmp/k3-helper-*. The repository is only read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 2
SCRATCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
WAIT_PID=$1
while kill -0 "$WAIT_PID" 2>/dev/null; do sleep 30; done
echo "release check ended: $(date +%H:%M:%S)"
env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/conditional-type/told-check.sh "$SCRATCH/base-226-min.tar" "$SCRATCH/interp-told-crlf.lm2" > /tmp/k3-helper-told-start2.out 2>&1
echo "corrected check started rc=$?"
i=0
while ! grep -q FAST-DONE /tmp/k3-coder-fast-helper-told227/log 2>/dev/null; do
    sleep 30
    i=$((i + 1))
    if [ "$i" -gt 240 ]; then echo "the corrected fast check did not finish in two hours"; exit 3; fi
done
echo "corrected fast check: $(tail -n 1 /tmp/k3-coder-fast-helper-told227/log | cut -c1-120)"
env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/conditional-type/told-books.sh /tmp/k3-opus-t226c/lmx /tmp/k3-helper-books-before.out > /tmp/k3-helper-books-before.room 2>&1
echo "books before rc=$?"
AFTER=/tmp/k3-coder-fast-helper-told227/generations/b/3/lmx
if [ -x "$AFTER" ]; then
    env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/conditional-type/told-books.sh "$AFTER" /tmp/k3-helper-books-after.out > /tmp/k3-helper-books-after.room 2>&1
    echo "books after rc=$?"
else
    echo "no patched tool at $AFTER"
fi
echo "=== chain2 done"
