#!/bin/sh
# run_cast.sh TOOL OUT (haiku, 26 Dec 2026): the cast rows cast_direct and cast_place on both roads with the tool TOOL, the interpreter road's C kept in OUT.
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script> TOOL OUT
cd /mnt/c/Nyasha_Planet/LMX || exit 2
TOOL="$1"
export TOOL
CC=/tmp/k3-haiku-otherwise/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export CC ATOMIC
echo "tool $TOOL: $(head -c 12 "$TOOL.c" >/dev/null && sha256sum "$TOOL" | cut -c1-12) COMMIT $(cat "$(dirname "$TOOL")/COMMIT" 2>/dev/null)"
python3 -B dev/k3-work/haiku/cast-arg/cast_probe.py --keep "$2" cast_direct.lm2 cast_place.lm2
echo "run_cast done rc=$?"
