#!/bin/sh
# run_twins.sh (haiku, 27 December 2026): lit_twins.py on the 225 tool, through the room. The TinyCC wrapper goes into /tmp/k3-twins (WSL).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p /tmp/k3-twins/shims || exit 2
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > /tmp/k3-twins/shims/cc && chmod +x /tmp/k3-twins/shims/cc || exit 2
TOOL=/tmp/k3-haiku-225-tool/lmx
CC=/tmp/k3-twins/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
export TOOL CC ATOMIC
echo "tool 225: $(sha256sum "$TOOL" | cut -c1-12) $(cat /tmp/k3-haiku-225-tool/COMMIT 2>/dev/null)"
cd /mnt/c/Nyasha_Planet/LMX || exit 2
python3 -B dev/k3-work/haiku/lit226/lit_twins.py
echo "twins done rc $? at $(date '+%H:%M:%S')"
