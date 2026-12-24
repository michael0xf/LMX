#!/bin/bash
# wait_sqlite_build.sh (haiku, 24 December 2026): waits (up to 45 minutes) for the product of sqlite_purchases in /tmp/k3-coder-fast-t192 (coder's
# join192 acceptance; read only), then builds it for win32 with the sqlite3 and decNumber folders of the join190 tree beside its C, and adds its line
# to <out>/build.tsv as the other rows. Expected exit 0 (the row sqlite_purchases of texts/sqlite/ACCEPTANCE-ROWS.tsv).
set -u
OUT=$1
TREE=$2
P=/tmp/k3-coder-fast-t192/generations/acceptance/sqlite_purchases/product
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
V=$TREE/third_party/lmx_c99_compact/vendor
i=0
while [ ! -f "$P/lmx.c" ] || [ ! -f "$P/lmx.lmx" ]; do
    i=$((i + 1)); [ "$i" -ge 90 ] && { echo "sqlite_purchases product did not appear in 45 minutes"; exit 3; }
    sleep 30
done
dst=$OUT/sqlite_purchases
mkdir -p "$dst"
( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -I "$V/sqlite3" -I "$V" -I "$V/decnumber" -o "$dst/lmx.exe" "$P/lmx.c" ) > "$dst/wbuild.out" 2>&1; w=$?
if [ "$w" = 0 ]; then cp "$P/lmx.lmx" "$dst/lmx.lmx"; printf 'sqlite_purchases\t0\tok\t-\n' >> "$OUT/build.tsv"; echo "sqlite_purchases built for win32"; else last=$(grep -v '^[[:space:]]*$' "$dst/wbuild.out" | tail -n 1 | cut -c1-160); printf 'sqlite_purchases\t0\tfail\t%s\n' "$last" >> "$OUT/build.tsv"; echo "sqlite_purchases build failed: $last"; fi
echo SQLITE-END
