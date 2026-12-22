#!/bin/sh
# Fifth: waits for a run started by start.sh and prints its verdicts. usage: sh wait.sh <label>
L="$1"; i=0
while [ $i -lt 190 ]; do grep -q '^DONE' "/tmp/k3-fifth-$L.log" 2>/dev/null && break; sleep 3; i=$((i+1)); done
grep -E '\| |PASS|FAIL|REFUSED|TCC|DONE' "/tmp/k3-fifth-$L.log" | grep -v "^---" | head -12
for f in /tmp/k3-fifth-$L/acc/*/run.out; do
    n=$(basename "$(dirname "$f")")
    case "$n" in
        probe|each) ;;
        reader) echo "--- reader"; grep -E "^(records|cases|equal|not yet written|operations|wrong)" "$f" ;;
        *) echo "--- $n"; tail -6 "$f" ;;
    esac
done
