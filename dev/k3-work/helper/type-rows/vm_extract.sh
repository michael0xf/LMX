#!/bin/sh
# helper, 24 December 2026: an own extraction of today's main (commit dc29fac81, archive main-src.tar of dev/k3-work/helper/run/astra)
# for one copy of the type-rows check. Usage: sh vm_extract.sh <copy name>  -> /tmp/k3-helper-type-rows/<copy name>/tree
set -u
NAME="${1:?copy name}"
ARCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/astra
R=/tmp/k3-helper-type-rows/$NAME
[ -e "$R" ] && { echo "already there: $R" >&2; exit 2; }
mkdir -p "$R/tree" || exit 2
tar -x -f "$ARCH/main-src.tar" -C "$R/tree" || { echo "extract failed" >&2; exit 2; }
cp "$ARCH/COMMIT.txt" "$R/tree/.k3-work.commit" || exit 2
echo "$(cat "$ARCH/COMMIT.txt")" > "$R/tree/.k3-work" || exit 2
echo "extracted: $R/tree"
echo "tree collection.lm2 sha: $(sha1sum "$R/tree/lmx-dev/kernel-3/kernel/collection.lm2" | cut -c1-40)"
