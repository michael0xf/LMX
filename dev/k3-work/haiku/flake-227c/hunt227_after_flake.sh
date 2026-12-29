#!/bin/sh
# hunt227_after_flake.sh (haiku, 27 Dec 2026; Opus: the flake first, before the thirty rows of the tool's memcheck; then the tables over the candidate,
# one at a time): one room job, after hunt227_flake_job.sh has finished. 1. the thirty rows under the memcheck, the candidate tool (refmem-cand/);
# 2. the candidate acceptance table with the plain tool (cand); 3. the same table with the twin, the five TYPE-index hashes at 0 (candz), never
# at the same time as 2. Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_after_flake.sh
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
sh "$HERE/hunt227_refmem_cand.sh" /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/hunt227/refmem-rows.txt
sh "$HERE/cand_table.sh" /tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx cand
sh "$HERE/cand_table.sh" /tmp/k3-haiku-flake/twin/lmx candz
echo "after flake done $(date '+%H:%M:%S')"
