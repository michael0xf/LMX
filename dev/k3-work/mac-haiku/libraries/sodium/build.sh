#!/bin/sh
# dev/k3-work/mac-haiku/libraries/sodium/build.sh (mac-haiku, 24 December 2026): libsodium's portable sources (sodium.sources) compiled by TinyCC into
# objects, and a product's C linked with them. No vendor file is changed. The library and the product are both compiled with the Mac switches of the
# Tool (lmx.build, mac row) and the defines of DEFS (only CONFIGURED=1: see README.md). The include folders are the upstream ones (libsodium_la_CPPFLAGS:
# include/sodium for the private headers, and the build tree's include/sodium for version.h, which is ours here) plus the public include folder.
#   sh dev/k3-work/mac-haiku/libraries/sodium/build.sh <work folder, outside the repository, not there yet> <product C file> <program name>
# Run from the root of the checkout. The product's program text (<product>.lmx, written by the Tool) must be copied beside the program as <program>.lmx.
set -u
ROOT=$(pwd)
W=${1:?the work folder, outside the repository, not there yet}
PRODUCT=${2:?the product C file}
EXE=${3:?the program to make}
D=$ROOT/dev/k3-work/mac-haiku/libraries/sodium
VEN=$ROOT/third_party/lmx_c99_compact/vendor
L=$VEN/libsodium/src/libsodium
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
TOOL=${TOOL:-$ROOT/build/mac-haiku/tool-c81693b3d/b}
ROW=default
case $(uname -s) in
    Darwin) ROW=mac ;;
    Linux) ROW=linux ;;
    MINGW*|MSYS*|CYGWIN*) ROW=win ;;
esac
grep -q "^$ROW\.defines=" "$D/sodium.defines" || ROW=default
DEFS=${DEFS_OVERRIDE:-$(sed -n "s/^$ROW\.defines=//p" "$D/sodium.defines" | tr -d '\r')}
INC="-I$D/include -I$D/include/sodium -I$L/include -I$L/include/sodium"
SW=$(sed -n 's/^mac\.switches=//p' "$TOOL/lmx.build" | tr -d '\r')
case "$W" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $W" >&2; exit 2 ;; esac
[ ! -e "$W" ] || { echo "the work folder is there already: $W" >&2; exit 2; }
mkdir -p "$W/obj" || exit 2
echo "switches of the Tool's Mac row: $SW"
n=0; bad=0
while IFS= read -r line; do
    case "$line" in ''|\#*) continue ;; esac
    n=$((n + 1))
    name=$(echo "$line" | tr '/' '_')
    log="$W/obj/$name.log"
    if ! "$TCC" $SW $DEFS $INC -c "$VEN/$line" -o "$W/obj/$name.o" > "$log" 2>&1; then
        bad=$((bad + 1))
        echo "refused: $line"
        head -n 6 "$log"
    fi
done < "$D/sodium.sources"
echo "compiled $n files by TinyCC, refused $bad"
[ "$bad" = 0 ] || exit 1
"$TCC" $SW $DEFS $INC -o "$W/$EXE" "$PRODUCT" "$W"/obj/*.o > "$W/link.log" 2>&1
s=$?
echo "link of $PRODUCT with the objects: exit $s"
head -n 8 "$W/link.log"
exit "$s"
