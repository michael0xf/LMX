#!/bin/bash
# build_be50_win.sh (haiku, 23 December 2026, for opus's whole table of be50a6b6c on Windows): each row of the list (case, expected) gets its C
# from opus's acceptance folder /tmp/k3-coder-fast-j163/generations/acceptance/<case>/product (the three rows refused_rows_b, _f, _g from this
# folder's own translations in /tmp/k3-haiku-be50-three), is built by the pinned win32 TinyCC (cross, from WSL), and the .exe with its
# lmx.lmx goes to the Windows folder <out>/<case>/. Build status in <out>/build.tsv: case, expected, build (ok, fail, noC), last compiler line.
# Usage: build_be50_win.sh <list .tsv (WSL path)> <out folder (WSL /mnt/c path)>
set -u
LIST=$1
OUT=$2
ACC=/tmp/k3-coder-fast-j163/generations/acceptance
THREE=/tmp/k3-haiku-be50-three
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
mkdir -p "$OUT" || exit 2
printf 'case\texpected\tbuild\tline\n' > "$OUT/build.tsv"
while IFS=$'\t' read -r case expected; do
    [ -n "$case" ] || continue
    if [ -f "$THREE/$case/product/lmx.c" ]; then src=$THREE/$case/product; else src=$ACC/$case/product; fi
    dst=$OUT/$case
    mkdir -p "$dst"
    if [ ! -f "$src/lmx.c" ]; then
        printf '%s\t%s\tnoC\t-\n' "$case" "$expected" >> "$OUT/build.tsv"
        continue
    fi
    ( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -o "$dst/lmx.exe" "$src/lmx.c" ) > "$dst/wbuild.out" 2>&1; w=$?
    if [ "$w" = 0 ] && [ -f "$src/lmx.lmx" ]; then
        cp "$src/lmx.lmx" "$dst/lmx.lmx"
        printf '%s\t%s\tok\t-\n' "$case" "$expected" >> "$OUT/build.tsv"
    else
        last=$(grep -v '^[[:space:]]*$' "$dst/wbuild.out" | tail -n 1 | tr '\t' ' ' | cut -c1-160)
        printf '%s\t%s\tfail\t%s\n' "$case" "$expected" "$last" >> "$OUT/build.tsv"
    fi
done < "$LIST"
echo "BUILD-END $(wc -l < "$OUT/build.tsv") lines; ok $(awk -F'\t' '$3=="ok"' "$OUT/build.tsv" | wc -l); fail $(awk -F'\t' '$3=="fail"' "$OUT/build.tsv" | wc -l); noC $(awk -F'\t' '$3=="noC"' "$OUT/build.tsv" | wc -l)"
