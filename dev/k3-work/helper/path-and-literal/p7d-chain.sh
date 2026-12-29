#!/bin/sh
# p7d-chain.sh PATCHED (helper, 27 December 2026; item 7 for 228): one chain of the heavy checks, one at a time: the candidate check through the room
# (p7d-check.sh); after its FAST-DONE, the book example s3320/02a and the regression examples on both roads with the candidate tool (generation 3),
# through the room. Outputs: /tmp/k3-helper-p7d-*. The repository is only read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 2
SCRATCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
PATCHED=$1
env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/path-and-literal/p7d-check.sh "$SCRATCH/base-226-min.tar" "$PATCHED" > /tmp/k3-helper-p7d-start.out 2>&1
echo "candidate check started rc=$?"
i=0
while ! grep -q FAST-DONE /tmp/k3-coder-fast-helper-p7d/log 2>/dev/null; do
    sleep 30
    i=$((i + 1))
    if [ "$i" -gt 240 ]; then echo "the candidate fast check did not finish in two hours"; exit 3; fi
done
echo "candidate fast check: $(tail -n 1 /tmp/k3-coder-fast-helper-p7d/log | cut -c1-120)"
TOOL=/tmp/k3-coder-fast-helper-p7d/generations/b/3/lmx
if [ -x "$TOOL" ]; then
    env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/path-and-literal/fam-books.sh "$TOOL" /tmp/k3-helper-p7d-fam.out s3320/02a.lm2 s2499/02a.lm2 s2499/02b.lm2 s0536/03a.lm2 s0536/03b.lm2 > /tmp/k3-helper-p7d-fam.room 2>&1
    echo "family rc=$?"
else
    echo "no candidate tool at $TOOL"
fi
echo "=== p7d chain done"
