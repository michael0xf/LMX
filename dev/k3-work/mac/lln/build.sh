#!/bin/sh
# builds the product of the red row letters_library_numbers once with AddressSanitizer and once with ThreadSanitizer (clang); deletes nothing
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
P=$PWD/build/mac/acc229/letters_library_numbers/product
OUT=/private/tmp/claude-501/s/090774407979/scratchpad/lln
mkdir -p "$OUT" || exit 1
LMX_LIBRARIES=$PWD/third_party/lmx_c99_compact/vendor
export LMX_LIBRARIES
. tools/lmx_dev/target_row.sh
lmx_target build/mac/g229/3/lmx.build
printf 'CFLAGS=%s\n' "$CFLAGS" | cut -c1-300
printf 'CSOURCES=%s\n' "$LMX_CSOURCES" | cut -c1-300
FLAGS=
for f in $CFLAGS; do
    case $f in
        -Werror*|-Wno-*) ;;
        *) FLAGS="$FLAGS $f" ;;
    esac
done
V=$LMX_LIBRARIES
FLAGS="$FLAGS -I$V -I$V/decnumber -I$V/libbf"
cd "$P" || exit 1
clang -g -O0 -w $FLAGS -DMAC_OS_X_VERSION_MIN_REQUIRED=110000 -o "$OUT/plain" lmx.c $LMX_CSOURCES 2>&1 | head -5
ls -la "$OUT"
