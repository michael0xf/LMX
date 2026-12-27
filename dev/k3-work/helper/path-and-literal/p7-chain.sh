#!/bin/sh
# p7-chain.sh PATCHED (helper, 27 December 2026; item 7 of finder's sheets, one heavy job at a time): one room job makes the copy of the 226 commit with
# the candidate interpreter (the conditional patch and the path change, PATCHED) and starts its fast check (named cases: interpreter_check and the two
# untaken rows); after FAST-DONE, the book examples of the family with the tool of the candidate (generation 3), through the room, on both roads.
# Outputs: /tmp/k3-helper-p7-*.out. The repository is only read.
set -u
cd /mnt/c/Nyasha_Planet/LMX || exit 2
SCRATCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
PATCHED=$1
env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/path-and-literal/p7-check.sh "$SCRATCH/base-226-min.tar" "$PATCHED" > /tmp/k3-helper-p7-start.out 2>&1
echo "candidate check started rc=$?"
i=0
while ! grep -q FAST-DONE /tmp/k3-coder-fast-helper-p7/log 2>/dev/null; do
    sleep 30
    i=$((i + 1))
    if [ "$i" -gt 240 ]; then echo "the candidate fast check did not finish in two hours"; exit 3; fi
done
echo "candidate fast check: $(tail -n 1 /tmp/k3-coder-fast-helper-p7/log | cut -c1-120)"
TOOL=/tmp/k3-coder-fast-helper-p7/generations/b/3/lmx
if [ -x "$TOOL" ]; then
    env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/helper/path-and-literal/fam-books.sh "$TOOL" /tmp/k3-helper-p7-fam.out s3320/02a.lm2 s2499/02a.lm2 s2499/02b.lm2 s0405/01a.lm2 s0405/01b.lm2 s2542/01a.lm2 s0536/03a.lm2 s0536/03b.lm2 > /tmp/k3-helper-p7-fam.room 2>&1
    echo "family rc=$?"
else
    echo "no candidate tool at $TOOL"
fi
echo "=== p7 chain done"
