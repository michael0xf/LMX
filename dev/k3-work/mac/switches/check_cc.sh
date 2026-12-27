#!/bin/sh
# From the repository root: check_cc.sh ACCEPTANCE_OUT CASE TOOL [CC]. The C of a case that kept its product is built by the platform's own cc with the switches
# of the TOOL's lmx.build (row of this system, else default) and -O1, and run.
set -eu
[ "$#" -ge 3 ] || { echo 'usage: check_cc.sh ACCEPTANCE_OUT CASE TOOL [CC]' >&2; exit 2; }
p=$1/$2/product
[ -f "$p/lmx.c" ] && [ -f "$3.build" ] || { echo "no product in $p (a passed case drops it unless it is kept)" >&2; exit 2; }
. tools/lmx_dev/target_row.sh
lmx_target "$3.build" "${ATOMIC:-}"
"${4:-cc}" -std=c99 -O1 $CFLAGS -o "$p/lmx-cc" "$p/lmx.c" $LIBS
cp "$p/lmx.lmx" "$p/lmx-cc.lmx"
"$p/lmx-cc"
