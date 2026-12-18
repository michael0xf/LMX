#!/bin/sh
# Runs the pinned native syntax checker on every fence file of a corpus directory, inside WSL, in one wsl.exe call.
# Usage: sh run_fences.sh <corpus-dir> <expected-binary-sha256>
# Writes <corpus-dir>/results.txt: one line per fence, "<n> <exit code> <first line of the output>".
# Refuses to run if the binary is not the pinned one. It does not stop on a refused fence (exit 2) or on any other exit.
set -u
DIR="$1"
WANT="$2"
BIN=/opt/apps/lmx-syntax/syntax_check_kernel3
GOT=$(sha256sum "$BIN" | cut -d ' ' -f 1)
if [ "$GOT" != "$WANT" ]; then
    echo "binary sha256 $GOT differs from the pinned $WANT; nothing run" >&2
    exit 3
fi
TMP=$(mktemp)
count=0
for file in "$DIR"/f*.lm2; do
    label=${file##*/}
    label=${label%.lm2}
    LMX_SYNTAX_FILE="$file" "$BIN" > "$TMP" 2>&1
    code=$?
    IFS= read -r first < "$TMP" || first=""
    printf '%s %s %s\n' "$label" "$code" "$first"
    count=$((count + 1))
done > "$DIR/results.txt"
rm -f "$TMP"
echo "fences run: $count" >&2
