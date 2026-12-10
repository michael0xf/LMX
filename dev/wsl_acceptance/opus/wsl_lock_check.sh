#!/bin/bash
# Inspect the shared WSL machine lock; remove it only when its owner process is not alive.
# Usage: wsl_lock_check.sh [remove]
lock_dir=/opt/apps/LMX/build2/lmx_dev/machine.lock.d
echo "uptime: $(uptime)"
if [ ! -d "$lock_dir" ]; then
    echo "no lock"
    exit 0
fi
echo "lock entries:"
ls -la "$lock_dir"
owner_pid=""
for entry in "$lock_dir"/*; do
    [ -f "$entry" ] || continue
    echo "== $entry"
    head -c 600 "$entry"
    echo
    found=$(grep -oE '"?pid"?[^0-9]{0,4}[0-9]+' "$entry" | grep -oE '[0-9]+' | head -1)
    if [ -n "$found" ]; then
        owner_pid="$found"
    fi
done
echo "owner pid: ${owner_pid:-unknown}"
alive=0
if [ -n "$owner_pid" ] && kill -0 "$owner_pid" 2> /dev/null; then
    alive=1
fi
running=$(pgrep -f 'check_kernel_draft.py|lmx_dev' | wc -l)
echo "owner alive: $alive; lmx_dev or acceptance processes: $running"
if [ "$1" = "remove" ]; then
    if [ "$alive" = "0" ] && [ "$running" = "0" ]; then
        rm -rf -- /opt/apps/LMX/build2/lmx_dev/machine.lock.d
        echo "removed stale lock"
    else
        echo "NOT removed: owner alive or a run is active"
    fi
fi
