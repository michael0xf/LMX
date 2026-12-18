#!/bin/sh
# Option 1 for the fence corpus, in one wsl.exe call: unpack the corpus tar once onto the Linux file system (ext4),
# then run the pinned checker over every fence there with run_fences.sh. The results are copied back next to the tar.
# Usage: sh unpack_and_run.sh <tar in /mnt/...> <new directory on ext4> <expected-binary-sha256>
# The destination must not exist yet; nothing is deleted.
set -eu
TAR="$1"
DEST="$2"
WANT="$3"
BIN=/opt/apps/lmx-syntax/syntax_check_kernel3
GOT=$(sha256sum "$BIN" | cut -d ' ' -f 1)
if [ "$GOT" != "$WANT" ]; then
    echo "binary sha256 $GOT differs from the pinned $WANT; nothing run" >&2
    exit 3
fi
if [ -e "$DEST" ]; then
    echo "$DEST already exists; choose a new directory" >&2
    exit 4
fi
mkdir -p "$DEST"
tar -xf "$TAR" -C "$DEST"
HERE=$(dirname "$0")
sh "$HERE/run_fences.sh" "$DEST" "$WANT"
cp "$DEST/results.txt" "$(dirname "$TAR")/results-ext4.txt"
echo "results copied to $(dirname "$TAR")/results-ext4.txt" >&2
