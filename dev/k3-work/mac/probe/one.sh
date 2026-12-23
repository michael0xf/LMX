#!/bin/sh
# one step instead of the generations, for a try: the tool of a gen folder translates its sources with the files of
# dev/k3-work/mac/kernel-3 (or with main's, "main") laid over, and the product is built. From the root of the checkout:
#   sh dev/k3-work/mac/probe/one.sh <gen folder> <out gen folder, not there yet> [main]
# The out folder has 3/lmx and sources, as cases.sh and sums.sh read them. It is no proof: the generations are.
set -eu
G=$(cd "$1" && pwd)
O=$2
[ ! -e "$O" ] || { echo "the out folder is there already: $O"; exit 2; }
mkdir -p "$O/sources" "$O/3"
O=$(cd "$O" && pwd)
cp -R lmx-dev/kernel-3/. "$O/sources/"
[ -z "${EXTRA:-}" ] || cp -R "$EXTRA/." "$O/sources/"
[ "${3:-}" = main ] || cp -R dev/k3-work/mac/kernel-3/. "$O/sources/"
(cd "$O/3" && "$G/3/lmx" "$O/sources/recipe.lm2" "$O/sources" "$O/sources/tool-program.lm2" "$O/3" > out 2>&1) || { head -5 "$O/3/out"; exit 2; }
"${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}" -pthread -D_GNU_SOURCE -o "$O/3/lmx" "$O/3/lmx.c"
