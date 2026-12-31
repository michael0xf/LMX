#!/bin/sh
set -eu
c2m=/home/mtk/.local/opt/mir-b1360f38/c2m
root=/mnt/c/Nyasha_Planet/LMX
ports=$root/dev/k3-work/grok/ports
# The tool reads the graph beside the running executable. Under c2m that is c2m.
cp "$root/seed/linux/lmx.lmx" /home/mtk/.local/opt/mir-b1360f38/c2m.lmx
cp "$root/seed/linux/lmx.c" /home/mtk/.local/opt/mir-b1360f38/c2m.c
echo "=== MIR seed ==="
set +e
"$c2m" -D_GNU_SOURCE "$root/seed/linux/lmx.c" "$ports/mir_atomic.c" -ei
echo "seed exit $?"
echo "=== MIR compact ==="
"$c2m" -D_GNU_SOURCE -I/tmp/lmx-ports/compact-stage /tmp/lmx-ports/compact-stage/embedded.c "$ports/mir_atomic.c" -ei
echo "compact exit $?"
