#!/bin/sh
# dev/k3-work/mac-haiku/libraries/sodium/build.sh (mac-haiku, 24 December 2026): libsodium's portable sources (sodium.sources) compiled by TinyCC into
# objects, and a product's C linked with them. No vendor file is changed. The flags come from the package's own declarations, read by the rule of
# tools/lmx_dev/packages.sh (packages_write, then packages_apply): the defines, the include folders and the sources of this machine's row of
# sodium.defines. The switches in front are the Tool's Mac row (lmx.build). Nothing here lists an include folder or a define.
#   sh dev/k3-work/mac-haiku/libraries/sodium/build.sh <work folder, outside the repository, not there yet> <product C file> <program name>
# Run from the root of the checkout. The product's program text (<product>.lmx, written by the Tool) must be copied beside the program as <program>.lmx.
# Two optional variables: TOOL (the Tool's folder, for the switches) and DEFS_OVERRIDE (the defines of the row are replaced in the rows file: the
# thread test's negative control, a build without HAVE_PTHREAD). PACKAGES_SH names packages.sh; by default it is the one of the checkout, else the
# helper's copy, which is on main until the lead merges it.
set -u
ROOT=$(pwd)
W=${1:?the work folder, outside the repository, not there yet}
PRODUCT=${2:?the product C file}
EXE=${3:?the program to make}
D=$ROOT/dev/k3-work/mac-haiku/libraries/sodium
VEN=$ROOT/third_party/lmx_c99_compact/vendor
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
TOOL=${TOOL:-$ROOT/build/mac-haiku/tool-c81693b3d/b}
PACKAGES_SH=${PACKAGES_SH:-$ROOT/tools/lmx_dev/packages.sh}
[ -f "$PACKAGES_SH" ] || PACKAGES_SH=$ROOT/dev/k3-work/helper/tools/lmx_dev/packages.sh
[ -f "$PACKAGES_SH" ] || { echo "no packages.sh: $PACKAGES_SH" >&2; exit 2; }
. "$PACKAGES_SH"
# the folder of the C libraries: a package's paths that do not start with ./ are in it
LMX_LIBRARIES=$VEN
export LMX_LIBRARIES
SW=$(sed -n 's/^mac\.switches=//p' "$TOOL/lmx.build" | tr -d '\r')
case "$W" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $W" >&2; exit 2 ;; esac
[ ! -e "$W" ] || { echo "the work folder is there already: $W" >&2; exit 2; }
mkdir -p "$W/obj" || exit 2
# the rows of the package for this machine: defines, include and source, one a line, resolved by packages.sh
ROWS=$W/rows.tsv
packages_write "$D" sodium "$ROWS" || exit 2
if [ -n "${DEFS_OVERRIDE:-}" ]; then
    awk -F'\t' -v d="$DEFS_OVERRIDE" 'BEGIN { OFS = FS } $1 == "defines" { $2 = d } { print }' "$ROWS" > "$ROWS.tmp" && mv "$ROWS.tmp" "$ROWS" || exit 2
fi
CFLAGS=$SW
LIBS=
LMX_CSOURCES=
packages_apply "$ROWS"
echo "switches of the Tool's Mac row: $SW"
echo "rows of the package: $(awk -F'\t' '{ n[$1]++ } END { for (k in n) printf "%s %d; ", k, n[k] }' "$ROWS")"
n=0; bad=0
for src in $LMX_CSOURCES; do
    n=$((n + 1))
    name=$(printf '%03d_%s' "$n" "$(basename "$src")")
    log="$W/obj/$name.log"
    if ! "$TCC" $CFLAGS -c "$src" -o "$W/obj/$name.o" > "$log" 2>&1; then
        bad=$((bad + 1))
        echo "refused: $src"
        head -n 6 "$log"
    fi
done
echo "compiled $n files by TinyCC, refused $bad"
[ "$bad" = 0 ] || exit 1
"$TCC" $CFLAGS -o "$W/$EXE" "$PRODUCT" "$W"/obj/*.o $LIBS > "$W/link.log" 2>&1
s=$?
echo "link of $PRODUCT with the objects: exit $s"
head -n 8 "$W/link.log"
exit "$s"
