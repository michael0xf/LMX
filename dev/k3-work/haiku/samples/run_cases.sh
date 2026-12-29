#!/bin/sh
# run_cases.sh BINARY LIST OUT   (haiku, 28 December 2026; the samples of Astra's parser draft by one native syntax checker)
# One start of the checker over every file named in LIST (one path a line, in WSL paths). OUT gets its answer: for each file
# "### <number from 1> <code>" (0 accepted, 2 refused) and what the check says under it; the exit code goes to OUT.code.
# Run through the WSL room: ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh sh dev/k3-work/haiku/samples/run_cases.sh BIN LIST OUT
set -u
BIN="$1"
LIST="$2"
OUT="$3"
test -x "$BIN" || { echo "no checker at $BIN"; exit 2; }
test -f "$LIST" || { echo "no list at $LIST"; exit 2; }
if [ -n "${4:-}" ]; then
    GOT=$(sha256sum "$BIN" | cut -d' ' -f1)
    if [ "$GOT" != "$4" ]; then
        echo "sha256 $GOT differs from the expected $4; nothing run"
        exit 3
    fi
fi
set --
while IFS= read -r f || [ -n "$f" ]; do
    [ -n "$f" ] && set -- "$@" "$f"
done < "$LIST"
"$BIN" "$@" > "$OUT" 2> "$OUT.err"
code=$?
echo "$code" > "$OUT.code"
echo "run done: $(grep -c '^### ' "$OUT") answers for $# files, exit $code"
