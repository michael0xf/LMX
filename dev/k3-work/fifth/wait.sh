#!/bin/sh
# Fifth: waits for a run started by start.sh and prints its verdicts. usage: sh wait.sh <label>
L="$1"; i=0
while [ $i -lt 190 ]; do grep -q '^DONE' "/tmp/k3-fifth-$L.log" 2>/dev/null && break; sleep 3; i=$((i+1)); done
cat "/tmp/k3-fifth-$L.log"
for f in /tmp/k3-fifth-$L/*/run.out; do
    n=$(basename "$(dirname "$f")")
    case "$n" in
        probe) echo "--- probe"; head -c 3000 "$f" ;;
        reader) echo "--- reader"; grep -E "^(tests|not yet|records|equal|wrong|cases|operations)|^  not yet" "$f" | grep -vE "not yet written, record" ;;
        *) echo "--- $n"; tail -8 "$f" ;;
    esac
done
