#!/bin/sh
# Runs the pinned native kernel-3 syntax checker on every file named in a list, in one call (into the WSL VM under Windows).
# Usage: sh syntax_many_wsl.sh <list file, one path a line> <expected-binary-sha256> [<the checker; the one of the VM>]
# The checker prints for each file a line "### <number from 1> <code>" and then what the check of it says.
# Refuses to run when the binary is not the pinned one (exit 3). One start checks them all: the code of each file is in its line.
set -u
LIST="$1"
WANT="$2"
BIN=${3:-/opt/apps/lmx-syntax/syntax_check_kernel3}
here=$(cd "$(dirname "$0")" && pwd)
. "$here/host.sh"
GOT=$($LMX_SHA "$BIN" | cut -d' ' -f 1)
if [ "$GOT" != "$WANT" ]; then
    echo "binary sha256 $GOT differs from the pinned $WANT; nothing run" >&2
    exit 3
fi
if [ ! -f "$LIST" ]; then
    echo "no list of files: $LIST" >&2
    exit 4
fi
# one start reads every file and answers a line for each («### <number from 1> <code>», then what the check of it says)
set --
while IFS= read -r file || [ -n "$file" ]; do
    [ -n "$file" ] && set -- "$@" "$file"
done < "$LIST"
[ "$#" -gt 0 ] || exit 0
exec "$BIN" "$@"
