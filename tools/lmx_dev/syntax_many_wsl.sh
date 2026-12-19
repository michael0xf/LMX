#!/bin/sh
# Runs the pinned native kernel-3 syntax checker on every file named in a list, inside WSL, in one wsl.exe call.
# Usage: sh syntax_many_wsl.sh <list file, one path of the VM a line> <expected-binary-sha256>
# For each file prints a line "### <number from 1> <exit code>" and then the lines the checker printed.
# Refuses to run when the binary is not the pinned one (exit 3). It does not stop on a refused file (exit 2) or on any
# other exit of the checker: the exit code is reported for each file.
set -u
LIST="$1"
WANT="$2"
BIN=/opt/apps/lmx-syntax/syntax_check_kernel3
GOT=$(sha256sum "$BIN" | cut -d' ' -f 1)
if [ "$GOT" != "$WANT" ]; then
    echo "binary sha256 $GOT differs from the pinned $WANT; nothing run" >&2
    exit 3
fi
if [ ! -f "$LIST" ]; then
    echo "no list of files: $LIST" >&2
    exit 4
fi
n=0
while IFS= read -r file || [ -n "$file" ]; do
    [ -n "$file" ] || continue
    n=$((n + 1))
    out=$(LMX_SYNTAX_FILE="$file" "$BIN" 2>&1)
    code=$?
    printf '### %s %s\n' "$n" "$code"
    if [ -n "$out" ]; then
        printf '%s\n' "$out"
    fi
done < "$LIST"
