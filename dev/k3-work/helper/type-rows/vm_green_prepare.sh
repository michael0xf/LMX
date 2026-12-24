#!/bin/sh
# helper, 24 December 2026: the green copy = today's main (dc29fac81) with Fifth's mend in kernel/collection.lm2.
# First checks that the copy's collection.lm2 equals the mend's base (d0d7bf19f, the same file as main's), then replaces it.
set -u
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/type-rows
RED=/tmp/k3-helper-type-rows/red/tree
G=/tmp/k3-helper-type-rows/green
MEND=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/fifth/type-rows-mark/collection.lm2
[ -e "$G" ] && { echo "already there: $G" >&2; exit 2; }
mkdir -p "$G" || exit 2
cp -a "$RED" "$G/tree" || { echo "copy failed" >&2; exit 2; }
C="$G/tree/lmx-dev/kernel-3/kernel/collection.lm2"
b=$(sha1sum "$H/base-d0d7bf19f-collection.lm2" | cut -c1-40)
t=$(sha1sum "$C" | cut -c1-40)
echo "base d0d7bf19f sha1: $b"
echo "copy collection.lm2 sha1: $t"
if [ "$b" != "$t" ]; then echo "THE COPY'S FILE IS NOT THE MEND'S BASE" >&2; exit 3; fi
cp "$MEND" "$C" || exit 2
echo "mend sha1 in the copy: $(sha1sum "$C" | cut -c1-40)"
echo "dc29fac816175f00ca031c12dc2e91a237c1efc8 with fifth type-rows-mark (collection.lm2 of 47477e762)" > "$G/tree/.k3-work"
echo "prepared: $G/tree"
