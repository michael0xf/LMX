#!/bin/bash
# build_win.sh OUT CASE... (haiku, 24 December 2026): the product of each case of the driver run /tmp/k3-coder-haiku-new12-1 (its product/lmx.c, which
# the driver built and ran on Linux) cross-compiled to win32 by the pinned win32 TinyCC, with the win switches of the kernel recipe of the tree of
# b8bea8c2b and the -I folders of the libraries that the driver gives (decnumber, sqlite3). One OUT/CASE.exe per case, a build log beside it.
# Nothing is removed; OUT must be a new folder under /tmp.
set -u
OUT=$1; shift
SRCROOT=${SRCROOT:-/tmp/k3-coder-haiku-new12-1}
TREE=${TREE:-/tmp/k3-haiku-tree-b8bea8c2b}
W32=/home/mtk/.local/opt/lmx-tcc-win32
RECIPE=$TREE/lmx-dev/kernel-3/recipe.lm2
LIBS_DIR=$TREE/third_party/lmx_c99_compact/vendor   # the folder the driver gives as LMX_LIBRARIES (acceptance_by_tool_wsl.sh line 54)
WIN_SWITCHES=$(sed -n '/^ *win:[[:space:]]*$/,/^ *mac:[[:space:]]*$/ s/^ *switches: *"\(.*\)"[[:space:]]*$/\1/p' "$RECIPE" | tr -d '\r' | head -n 1)
[ -x "$W32/x86_64-win32-tcc" ] && [ -d "$W32/rt" ] || { echo "no win32 cross compiler at $W32"; exit 2; }
[ -n "$WIN_SWITCHES" ] || { echo "no switches of the win row in $RECIPE"; exit 2; }
INC=""
[ -d "$LIBS_DIR/decnumber" ] && INC="$INC -I$LIBS_DIR/decnumber"
[ -d "$LIBS_DIR/sqlite3" ] && INC="$INC -I$LIBS_DIR/sqlite3"
mkdir -p "$OUT" || exit 2
echo "switches: $WIN_SWITCHES"
echo "includes: $INC"
for c in "$@"; do
  src="$SRCROOT/$c/product/lmx.c"
  if [ ! -f "$src" ]; then echo "$c NO-PRODUCT"; continue; fi
  "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" $INC $WIN_SWITCHES -o "$OUT/$c.exe" "$src" > "$OUT/$c.build.log" 2>&1
  rc=$?
  echo "$c build exit $rc, log $(wc -c < "$OUT/$c.build.log") bytes"
done
echo "BUILD-END $(date +%H:%M:%S)"
