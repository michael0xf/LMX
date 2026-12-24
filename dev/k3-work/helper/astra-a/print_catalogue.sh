#!/bin/sh
# Read-only: the parts of tools/lmx_dev/catalogue.py that set `nodes` and `staleFiles` (own extraction of dc29fac81).
cd /tmp/k3-helper-astra-a/tree || exit 2
region() { echo "== $1 lines $2-$3"; awk -v a="$2" -v b="$3" 'NR>=a && NR<=b { printf "%d: %s\n", NR, $0 }' "$1"; }
grep -nE '"nodes"|nodes=|\bnodes\b' tools/lmx_dev/catalogue.py | head -n 20
region tools/lmx_dev/catalogue.py 543 567
region tools/lmx_dev/catalogue.py 741 760
