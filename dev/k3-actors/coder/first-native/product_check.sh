#!/bin/sh
# The C that the probe of the tool's next phase printed (the unit with its stand-ins), compiled by the pinned TinyCC on WSL: first the
# unit alone (`tcc -c`), then the link with libatomic. The messages of the compiler are kept whole in the folder and said here by
# counts: each message without its line number, with its number; then the first lines.
# Usage: sh product_check.sh <the output of the probe, a path in the VM> <a folder in the VM for the C and the logs>
set -u
SOURCE="$1"
OUT="$2"
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
FLAGS="-B$TCC_LIBDIR -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
[ -f "$SOURCE" ] || { echo "no C: $SOURCE" >&2; exit 2; }
rm -rf "$OUT"
mkdir -p "$OUT"
# the C ends at the last line that is a closing brace alone: what the printer of the probe wrote past the end of the text is left out
awk '{ lines[NR] = $0 } /^[}]$/ { last = NR } END { for (i = 1; i <= last; i++) print lines[i] }' "$SOURCE" > "$OUT/product.c"
echo "the C: $(wc -l < "$OUT/product.c") lines, $(wc -c < "$OUT/product.c") bytes (the probe's output: $(wc -c < "$SOURCE") bytes)"
cd "$OUT" || exit 2
start=$(date +%s)
( ulimit -v 2097152; timeout 300 "$TCC" $FLAGS -c product.c -o product.o > compile.out 2>&1 )
echo "tcc -c exit $?, $(( $(date +%s) - start )) seconds; $(wc -l < compile.out) lines said"
echo "--- each message with its number (the file name and the line left out):"
sed 's/^product\.c:[0-9]*: //' compile.out | cut -c1-200 | sort | uniq -c | sort -rn | head -60
echo "--- the first 40 lines said:"
head -40 compile.out | cut -c1-260
if [ -f product.o ]
then
    ( ulimit -v 2097152; timeout 300 "$TCC" $FLAGS -o product product.o "$ATOMIC" -pthread > link.out 2>&1 )
    echo "link exit $?; $(wc -l < link.out) lines said"
    echo "--- each message with its number:"
    sed 's/^[^ ]*://' link.out | cut -c1-200 | sort | uniq -c | sort -rn | head -40
    echo "--- the first 40 lines said:"
    head -40 link.out | cut -c1-260
    ls -la product 2>/dev/null
fi
