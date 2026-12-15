#!/bin/bash
# Start a script detached (setsid nohup) inside WSL and wait for it in this session,
# so that the WSL instance stays up while it runs and a kill of the Windows side does not stop it.
# Usage: wsl_detached.sh SCRIPT LOG [SCRIPT-ARG ...]
if [ "$#" -lt 2 ]; then
    echo "Usage: $0 SCRIPT LOG [SCRIPT-ARG ...]" >&2
    exit 2
fi
script="$1"
log="$2"
shift 2
mkdir -p "$(dirname "$log")"
setsid nohup bash "$script" "$@" > "$log" 2>&1 < /dev/null &
job=$!
wait "$job"
rc=$?
tail -25 "$log"
exit "$rc"
