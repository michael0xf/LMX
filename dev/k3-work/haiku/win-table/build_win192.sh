#!/bin/bash
# build_win192.sh LIST OUT TREE (haiku, 24 December 2026): the Windows rows of join192 (f9373e0f9): each row's C from coder's acceptance folder
# /tmp/k3-coder-fast-j192b/generations/acceptance/<case>/product (read only), built by the pinned win32 TinyCC from WSL; the sqlite rows get the
# sqlite3 folder of TREE (the commit's third_party). The exe and its lmx.lmx go to OUT/<case>/. Status in OUT/build.tsv.
set -u
LIST=$1; OUT=$2; TREE=$3
ACC=/tmp/k3-coder-fast-j192b/generations/acceptance
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
SQ=$TREE/third_party/lmx_c99_compact/vendor/sqlite3
mkdir -p "$OUT" || exit 2
printf 'case\texpected\tbuild\tline\n' > "$OUT/build.tsv"
while IFS=$'\t' read -r case expected; do
  [ -n "$case" ] || continue
  src=$ACC/$case/product; dst=$OUT/$case
  mkdir -p "$dst"
  if [ ! -f "$src/lmx.c" ] || [ ! -f "$src/lmx.lmx" ]; then printf '%s\t%s\tnoC\t-\n' "$case" "$expected" >> "$OUT/build.tsv"; continue; fi
  inc=""; case "$case" in sqlite_*) inc="-I $SQ" ;; esac
  ( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib $inc -o "$dst/lmx.exe" "$src/lmx.c" ) > "$dst/wbuild.out" 2>&1; w=$?
  if [ "$w" = 0 ]; then cp "$src/lmx.lmx" "$dst/lmx.lmx"; printf '%s\t%s\tok\t-\n' "$case" "$expected" >> "$OUT/build.tsv"
  else last=$(grep -v '^[[:space:]]*$' "$dst/wbuild.out" | tail -n 1 | tr '\t' ' ' | cut -c1-160); printf '%s\t%s\tfail\t%s\n' "$case" "$expected" "$last" >> "$OUT/build.tsv"; fi
done < "$LIST"
echo "BUILD-END $(wc -l < "$OUT/build.tsv") lines"
