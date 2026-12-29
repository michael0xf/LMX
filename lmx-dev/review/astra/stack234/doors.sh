#!/usr/bin/env bash
# The table requires SIGABRT. Also check the reason and repeat the interleaving.
set -euo pipefail
[[ $# = 3 ]] || { echo "usage: bash $0 PREPARED TOOL NEW_TMP_DIRECTORY" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
work=$(realpath "$1")
dest=$(realpath -m "$3")
rows=(door_text door_input door_turns door_road)
LMX_KEEP=1 bash "$here/check.sh" "$work" "$2" "$dest" "${rows[@]}"
for row in "${rows[@]}"; do
    grep -Fxq "$row"$'\tPASS' "$dest/out/$row/result.tsv"
done
cd "$dest/out"
grep -Fq "A fault of the classification (own or whole), not of the program" door_road/run.err door_road/run.out
grep -Fxq $'door_road\tcompact' starts.tsv
grep -Fxq $'door_turns\twhole' starts.tsv

ulimit -c 0
ulimit -s 65536
cd "$work/tree"
for run in {1..20}; do
    timeout 120 env LD_PRELOAD="$dest/guard.so" "$dest/out/door_turns/product/lmx" \
        > "$dest/repeat-$run.out" 2> "$dest/repeat-$run.err"
    grep -Fxq '    value :int 7' "$dest/repeat-$run.out"
done
echo "door_road diagnostic and 20 repeats of door_turns PASS"
