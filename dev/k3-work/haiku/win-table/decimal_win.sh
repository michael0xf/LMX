#!/bin/bash
# decimal_win.sh (haiku, 23 December 2026, for opus's whole table of be50a6b6c on Windows): the four decimal rows were not built in the first
# pass, because the win32 link had no decNumber sources. Their .sources lists (decimal_add, decimal_input, decimal_local, decimal_result:
# decnumber/decContext.c and decnumber/decQuad.c) are named relative to third_party/lmx_c99_compact/vendor of be50a6b6c (extracted here
# from the archive vendor.tar). Each row's C is taken from opus's acceptance folder (read only) and built by the pinned win32 TinyCC with
# the decnumber include folder (the product's lmx.c already holds those two files: the translator writes the sources of a `sources:` row into it); the .exe and lmx.lmx go to <out>/<case>/ and the build status to <out>/decimal.tsv.
# Usage: decimal_win.sh <vendor archive, a WSL /mnt/c path> <out folder, a WSL /mnt/c path>
set -u
VENDOR_TAR=$1
OUT=$2
ACC=/tmp/k3-coder-fast-j163/generations/acceptance
V=/tmp/k3-haiku-be50-third
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
mkdir -p "$V" "$OUT" || exit 2
tar -x -C "$V" -f "$VENDOR_TAR" || exit 2
printf 'case\tbuild\tline\n' > "$OUT/decimal.tsv"
for case in decimal_add decimal_input decimal_local decimal_result; do
    src=$ACC/$case/product
    dst=$OUT/$case
    mkdir -p "$dst"
    if [ ! -f "$src/lmx.c" ]; then
        printf '%s\tnoC\t-\n' "$case" >> "$OUT/decimal.tsv"
        continue
    fi
    ( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib \
        -I "$V/third_party/lmx_c99_compact/vendor/decnumber" -o "$dst/lmx.exe" "$src/lmx.c" ) > "$dst/wbuild.out" 2>&1; w=$?
    if [ "$w" = 0 ] && [ -f "$src/lmx.lmx" ]; then
        cp "$src/lmx.lmx" "$dst/lmx.lmx"
        printf '%s\tok\t-\n' "$case" >> "$OUT/decimal.tsv"
    else
        last=$(grep -v '^[[:space:]]*$' "$dst/wbuild.out" | tail -n 1 | tr '\t' ' ' | cut -c1-160)
        printf '%s\tfail\t%s\n' "$case" "$last" >> "$OUT/decimal.tsv"
    fi
done
echo "DECIMAL-END"
