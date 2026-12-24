#!/bin/bash
# run_variants.sh — haiku, 24 December 2026, for Opus: three of the 16 programs that my run found «different» (lexer, pair, parser_stream)
# and the crash l1_emit_header, run (1) by the acceptance driver's own one.sh (acceptance_by_tool_wsl.sh, one case each, the join184 tree and
# its generation-3 tool), and (2) by my way, with one factor changed at a time. Product: join184 (generations/acceptance/<case>/product).
# Output: one line per case and variant: exit code, the first lines of stdout and stderr. Nothing in the tree is changed; every run is in its own folder.
set -u
TREE=/tmp/k3-tree-opus-j184
TOOL=/tmp/k3-coder-fast-j184/generations/b/3/lmx
BUILD=/tmp/k3-coder-fast-j184/generations/b/3/lmx.build
ACC=/tmp/k3-coder-fast-j184/generations/acceptance
TABLE=$TREE/tools/lmx_dev/acceptance_cases.tsv
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
CASES="lexer pair parser_stream l1_emit_header"
STAMP=$(date +%H%M%S)
W=/tmp/k3-haiku-diff-$STAMP
OUT=/tmp/k3-coder-haiku-diff-$STAMP
mkdir -p "$W"
# the driver's flags: the default row of the tool's lmx.build, and the -I of the checkout's sljit and decnumber (one.sh adds them)
SW=$(sed -n 's/^default\.switches=//p' "$BUILD" | tr -d '\r')
DRV_CFLAGS="$SW -I$TREE/third_party/sljit/sljit_src -I$TREE/third_party/lmx_c99_compact/vendor/decnumber"
DRV_LIBS="$AT -lm"
MY_CFLAGS="-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
MY_LIBS="$AT"
MODULES=$(cd "$TREE" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
echo "driver flags: $DRV_CFLAGS | libs: $DRV_LIBS"
echo "my flags: $MY_CFLAGS | libs: $MY_LIBS"
echo "== E0 the driver's own one.sh, one case each (the driver translates and builds again):"
bash "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$TOOL" "$OUT" --jobs 2 --table "$TABLE" $CASES > "$W/driver.out" 2>&1
echo "driver exit $?"
grep ' | ' "$W/driver.out" | cut -c1-200
# a view of the tree for the working directory of the driver's runs: links to the tree's entries, so that files a program writes stay out of the tree
mkdir -p "$W/treeview"
for e in "$TREE"/*; do b=$(basename "$e"); [ -e "$W/treeview/$b" ] || ln -s "$e" "$W/treeview/$b"; done
run_one() { # $1 = variant, $2 = case, $3 = binary directory, $4 = command text
  local v=$1 c=$2 d=$3
  local code
  code=$(eval "$4" > "$d/$v.out" 2> "$d/$v.err"; echo $?)
  printf '%s\t%s\texit %s\tout: %s\terr: %s\n' "$c" "$v" "$code" "$(head -c 160 "$d/$v.out" | tr '\n\t' '  ')" "$(head -c 160 "$d/$v.err" | tr '\n\t' '  ')"
}
for c in $CASES; do
  P=$ACC/$c/product
  if [ ! -f "$P/lmx.c" ] || [ ! -f "$P/lmx.lmx" ]; then echo "$c: no product C or text in join184"; continue; fi
  d1=$W/$c/mine; d2=$W/$c/driverflags; mkdir -p "$d1" "$d2"
  cp "$P/lmx.c" "$P/lmx.lmx" "$d1/" && cp "$P/lmx.c" "$P/lmx.lmx" "$d2/"
  ( cd "$d1" && $TCC -B"$LIB" $MY_CFLAGS -o lmx lmx.c $MY_LIBS > compile.out 2>&1 ); echo "$c: my compile exit $? $(head -c 120 "$d1/compile.out" | tr '\n' ' ')"
  ( cd "$d2" && $TCC -B"$LIB" $DRV_CFLAGS -o lmx lmx.c $DRV_LIBS > compile.out 2>&1 ); echo "$c: driver-flags compile exit $? $(head -c 120 "$d2/compile.out" | tr '\n' ' ')"
  ENV="env LMX_KERNEL_TEST_ROOT=$TREE LMX_KERNEL_TEST_MODULES='$MODULES' LMX_KERNEL_TEST_CASE=$c LMX_KERNEL_TEST_OUT=$d2/built"
  mkdir -p "$d2/built"
  run_one E1-mine "$c" "$d1" "cd $d1 && timeout 60 ./lmx < /dev/null"
  run_one F1-mine-cwd-treeview "$c" "$d1" "cd $W/treeview && timeout 60 $d1/lmx < /dev/null"
  run_one F2-mine-driver-env "$c" "$d1" "cd $d1 && $ENV timeout 60 ./lmx < /dev/null"
  run_one F3-mine-ulimit-v "$c" "$d1" "cd $d1 && ulimit -v $((1212 * 1024)) && timeout 60 ./lmx < /dev/null"
  run_one F4-mine-stdin-inherited "$c" "$d1" "cd $d1 && timeout 60 ./lmx"
  run_one E2-driverflags "$c" "$d2" "cd $d2 && timeout 60 ./lmx < /dev/null"
  run_one E3-driver-run "$c" "$d2" "cd $W/treeview && ulimit -v $((1212 * 1024)) && $ENV timeout 120 $d2/lmx"
done
echo "folder: $W  (driver outputs: $OUT)"
