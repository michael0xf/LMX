#!/bin/sh
# build-b.sh STAMP (helper, 25 December 2026): the second runner, case-lm3b. It is 2-build.sh with the packages of the runner named:
# LMX_CASE_PACKAGES="crypto json", so the recipe reads `packages: crypto json test`. The packages are staged in <T>/pkgs: crypto is a copy of
# the export's lmx-dev/libraries/crypto; json is the export's lmx-dev/libraries/door/json with json.sources and json.defines from
# probes/b/pkg/json (the cJSON C and its include folder, as lmx-dev/libraries/wwm names them). The kernel tests keep the lm3.lm2 of the
# first build (checked with cmp, not copied again). Everything new goes to <T>/case-lm3b; lm3.lm2 and lmx-dev are not changed.
S=${1:?the stamp}
T=/tmp/k3-helper-lm3-217-$S
REPO=/mnt/c/Nyasha_Planet/LMX
MINE=$REPO/dev/k3-work/helper/lm3-first
TOOLS=$REPO/tools/lmx_dev
TOOL=/home/mtk/k3-tool/lmx
K3=$T/lmx-dev/kernel-3
CASE=$T/case-lm3b
PKG=$T/pkgs
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
# the folder of the C libraries: packages.sh reads it while prepare_case.sh writes the package rows, so it is set before that call
export LMX_LIBRARIES="${LMX_LIBRARIES:-$REPO/third_party/lmx_c99_compact/vendor}"
[ -d "$K3/kernel" ] && [ -d "$K3/tests" ] || { echo "no kernel-3 under $T" >&2; exit 2; }
[ ! -e "$CASE" ] || { echo "the case folder is there already: $CASE" >&2; exit 2; }
[ ! -e "$PKG" ] || { echo "the package folder is there already: $PKG" >&2; exit 2; }
cmp -s "$MINE/lm3.lm2" "$K3/tests/lm3.lm2" || { echo "the kernel tests' lm3.lm2 is not the runner's lm3.lm2" >&2; exit 2; }
mkdir -p "$PKG/crypto" "$PKG/json" "$CASE/product" || exit 2
cp -r "$K3/../libraries/crypto/." "$PKG/crypto/" || exit 2
cp "$K3/../libraries/door/json/values.lm2" "$PKG/json/" || exit 2
cp "$MINE/probes/b/pkg/json/json.sources" "$MINE/probes/b/pkg/json/json.defines" "$PKG/json/" || exit 2
echo "== packages staged:"; ls "$PKG/crypto" "$PKG/json"

echo "== prepare_case.sh, entry lm3.start-run, packages crypto json"
LMX_PACKAGES="$PKG" LMX_CASE_PACKAGES="crypto json" sh "$TOOLS/prepare_case.sh" "$K3" "$CASE/sources" "$K3/tests/lm3.lm2" 'lm3\start\run' 2> "$CASE/prepare.err" || { echo "prepare failed:"; cat "$CASE/prepare.err"; exit 3; }
echo "--- recipe.lm2:"; cat "$CASE/sources/recipe.lm2"
echo "--- program.lm2:"; cat "$CASE/sources/program.lm2"
echo "--- sources.packages:"; cat "$CASE/sources.packages"
echo "--- sources/crypto, sources/json, sources/test:"; ls "$CASE/sources/crypto" "$CASE/sources/json" "$CASE/sources/test"

echo "== tool, four arguments"
( cd "$CASE" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$CASE/sources/recipe.lm2" "$CASE/sources" "$CASE/sources/program.lm2" "$CASE/product" > "$CASE/tool.out" 2> "$CASE/tool.err" )
trc=$?
echo "tool exit $trc"
echo "--- tool.out (first 20 lines):"; head -20 "$CASE/tool.out"
echo "--- tool.err (first 40 lines):"; head -40 "$CASE/tool.err"
[ "$trc" = 0 ] && [ -f "$CASE/product/lmx.c" ] || { echo "the tool did not write product/lmx.c"; exit 4; }

echo "== flags (target_row.sh, packages.sh) and TinyCC"
export TCC TCC_LIBDIR ATOMIC
HERE="$TOOLS"
export HERE
. "$TOOLS/packages.sh" || exit 2
. "$TOOLS/target_row.sh" || exit 2
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
packages_apply "$CASE/sources.packages"
echo "CFLAGS=$CFLAGS"; echo "LIBS=$LIBS"; echo "LMX_CSOURCES=$LMX_CSOURCES"
( ulimit -v $((1212 * 1024)) && exec timeout 600 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$CASE/product/lmx" "$CASE/product/lmx.c" $LMX_CSOURCES $LIBS > "$CASE/compile.out" 2>&1 )
crc=$?
echo "tcc exit $crc"
head -60 "$CASE/compile.out"
[ "$crc" = 0 ] && [ -x "$CASE/product/lmx" ] && echo "BUILT: $CASE/product/lmx"
