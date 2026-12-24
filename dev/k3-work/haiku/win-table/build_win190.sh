#!/bin/bash
# build_win190.sh (haiku, 24 December 2026, the new Windows rows of join190 4bc257d23: the table's diff against c3282ae20): each row of the list
# (case, expected) gets its C from coder's acceptance folder /tmp/k3-coder-fast-j190/generations/acceptance/<case>/product (read only), is built
# by the pinned win32 TinyCC (cross, from WSL) with the same command as build_be50_win.sh, and the .exe with its lmx.lmx goes to <out>/<case>/.
# A decimal row adds the decNumber include folder of the join190 tree (its product's C already holds the decNumber sources: decimal_win.sh).
# Build status in <out>/build.tsv: case, expected, build (ok, fail, noC), last compiler line.
# Usage: build_win190.sh <list .tsv (WSL path)> <out folder (WSL /mnt/c path)> <join190 tree (WSL path)>
set -u
LIST=$1
OUT=$2
TREE=$3
ACC=/tmp/k3-coder-fast-j190/generations/acceptance
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
VEND=$TREE/third_party/lmx_c99_compact/vendor
DEC=$TREE/third_party/lmx_c99_compact/vendor/decnumber
mkdir -p "$OUT" || exit 2
printf 'case\texpected\tbuild\tline\n' > "$OUT/build.tsv"
while IFS=$'\t' read -r case expected; do
    [ -n "$case" ] || continue
    src=$ACC/$case/product
    dst=$OUT/$case
    mkdir -p "$dst"
    if [ ! -f "$src/lmx.c" ] || [ ! -f "$src/lmx.lmx" ]; then
        printf '%s\t%s\tnoC\t-\n' "$case" "$expected" >> "$OUT/build.tsv"
        continue
    fi
    inc=""
    inc="-I $VEND -I $DEC"
    ( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib $inc -o "$dst/lmx.exe" "$src/lmx.c" ) > "$dst/wbuild.out" 2>&1; w=$?
    if [ "$w" = 0 ]; then
        cp "$src/lmx.lmx" "$dst/lmx.lmx"
        printf '%s\t%s\tok\t-\n' "$case" "$expected" >> "$OUT/build.tsv"
    else
        last=$(grep -v '^[[:space:]]*$' "$dst/wbuild.out" | tail -n 1 | tr '\t' ' ' | cut -c1-160)
        printf '%s\t%s\tfail\t%s\n' "$case" "$expected" "$last" >> "$OUT/build.tsv"
    fi
done < "$LIST"
echo "BUILD-END $(wc -l < "$OUT/build.tsv") lines"
