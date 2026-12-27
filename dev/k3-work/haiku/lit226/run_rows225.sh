#!/bin/sh
# run_rows225.sh (haiku, 27 December 2026): the five literal rows of ROWS.tsv on the 225 tool, both roads, through lit_probe.py (the rows with
# the written forms: lit_declared_pointer uses d :lmx, lit_argument uses v :lmx). The TinyCC wrapper is in /tmp/k3-rows225 (WSL). Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p /tmp/k3-rows225/shims || exit 2
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > /tmp/k3-rows225/shims/cc && chmod +x /tmp/k3-rows225/shims/cc || exit 2
TOOL=/tmp/k3-haiku-225-tool/lmx
CC=/tmp/k3-rows225/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
export TOOL CC ATOMIC
echo "tool 225: $(sha256sum "$TOOL" | cut -c1-12) $(cat /tmp/k3-haiku-225-tool/COMMIT 2>/dev/null)"
cd /mnt/c/Nyasha_Planet/LMX || exit 2
python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv
echo "rows done rc $? at $(date '+%H:%M:%S')"
