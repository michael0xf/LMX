#!/bin/sh
set -eu
c2m=/home/mtk/.local/opt/mir-b1360f38/c2m
root=/mnt/c/Nyasha_Planet/LMX
ports=$root/dev/k3-work/grok/ports
echo "=== MIR seed with atomic doors ==="
set +e
"$c2m" -D_GNU_SOURCE "$root/seed/linux/lmx.c" "$ports/mir_atomic.c" -lm -ei
status=$?
set -e
echo "seed exit $status"
echo "=== MIR compact with atomic doors ==="
set +e
"$c2m" -D_GNU_SOURCE -I/tmp/lmx-ports/compact-stage /tmp/lmx-ports/compact-stage/embedded.c "$ports/mir_atomic.c" -lm -ei
status=$?
set -e
echo "compact exit $status"
