#!/bin/bash
# win_packages_build.sh OUT TREE DRV PKGROOT TABLE CASE... (haiku, 24 December 2026): the win32 products of cases that name packages.
# The product lmx.c of each case (DRV/CASE/product/lmx.c, from the Linux run of the driver on the same tree) is compiled by the pinned win32
# TinyCC with the win switches of the kernel recipe, and with the rows of the case's packages. The rows come from tools/lmx_dev/packages.sh (the
# code the driver uses) with the machine taken as win: the defines and the libraries of the win row (or default's), the include folders of
# default and of the win row, and the package's C sources. PKGROOT is a folder of packages (a copy of the tree's libraries, with any patch).
# Nothing is removed; OUT must be a new folder under /tmp.
set -u
OUT=$1; TREE=$2; DRV=$3; PKGROOT=$4; TABLE=$5; shift 5
W32=/home/mtk/.local/opt/lmx-tcc-win32
RECIPE=$TREE/lmx-dev/kernel-3/recipe.lm2
VENDOR=$TREE/third_party/lmx_c99_compact/vendor
WIN_SWITCHES=$(sed -n '/^ *win:[[:space:]]*$/,/^ *mac:[[:space:]]*$/ s/^ *switches: *"\(.*\)"[[:space:]]*$/\1/p' "$RECIPE" | tr -d '\r' | head -n 1)
[ -x "$W32/x86_64-win32-tcc" ] && [ -d "$W32/rt" ] && [ -n "$WIN_SWITCHES" ] || { echo "no win32 compiler, or no switches of the win row in $RECIPE"; exit 2; }
test ! -e "$OUT" || { echo "OUT exists: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
. "$TREE/tools/lmx_dev/packages.sh"
packages_machine() { printf 'win'; }        # the machine row of this build is win; the shell that runs it is Linux
export LMX_LIBRARIES="$VENDOR"
echo "switches: $WIN_SWITCHES"
for c in "$@"; do
  note=$(awk -F'\t' -v c="$c" '$1 == c { print $5; exit }' "$TABLE")
  pkgs=$(printf '%s' "$note" | sed -n 's/^packages: \([^;]*\);.*/\1/p')
  rows="$OUT/$c.rows"; : > "$rows"
  ok=1
  for p in $pkgs; do
    packages_write "$PKGROOT/$p" "$p" "$rows" > "$OUT/$c.rows.log" 2>&1 || { ok=0; echo "$c: packages_write $p refused: $(head -n 2 "$OUT/$c.rows.log" | tr '\n' ' ')"; break; }
  done
  CFLAGS="$WIN_SWITCHES"; LIBS=""; LMX_CSOURCES=""
  [ "$ok" = 1 ] && packages_apply "$rows"
  src="$DRV/$c/product/lmx.c"
  if [ "$ok" != 1 ]; then continue; fi
  if [ ! -f "$src" ]; then echo "$c NO-PRODUCT at $src"; continue; fi
  "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" \
      $CFLAGS -o "$OUT/$c.exe" "$src" $LMX_CSOURCES $LIBS > "$OUT/$c.build.log" 2>&1
  rc=$?
  echo "$c build exit $rc; packages [$pkgs]; rows $(wc -l < "$rows"); libraries [$LIBS]; sources $(printf '%s' "$LMX_CSOURCES" | wc -w); log $(wc -c < "$OUT/$c.build.log") bytes"
done
echo "BUILD-END $(date +%H:%M:%S)"
