#!/bin/sh
# run_lit226.sh TOOL (haiku, 26 Dec 2026): the rows of ROWS.tsv on both roads with the tool TOOL (lit_probe.py).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script> TOOL
cd /mnt/c/Nyasha_Planet/LMX || exit 2
TOOL="$1"
export TOOL
CC=/tmp/k3-haiku-otherwise/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export CC ATOMIC
echo "tool $TOOL sha $(sha256sum "$TOOL" | cut -c1-12)"
python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv
echo "run_lit226 done rc=$?"
