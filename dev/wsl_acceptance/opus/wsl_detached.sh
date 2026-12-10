#!/bin/bash
# Start a script detached (setsid nohup) inside WSL and wait for it in this session,
# so that the WSL instance stays up while it runs and a kill of the Windows side does not stop it.
# Usage: wsl_detached.sh SCRIPT LOG
script="$1"
log="$2"
mkdir -p "$(dirname "$log")"
setsid nohup bash "$script" > "$log" 2>&1 < /dev/null &
job=$!
sleep 5
while kill -0 "$job" 2> /dev/null; do
    sleep 20
done
tail -25 "$log"
