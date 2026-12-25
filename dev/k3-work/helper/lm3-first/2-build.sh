#!/bin/sh
# 2-build.sh STAMP: builds the runner lm3 through the acceptance steps of tools/lmx_dev (helper, 25 December 2026).
# The runner is copied beside the kernel's tests in the export. prepare_case.sh makes the case with the entry lm3\start\run,
# so that program.lm2 is one line. The tool runs with its four arguments, as acceptance_by_tool_wsl.sh runs it. The flags come
# from target_row.sh and packages.sh, and TinyCC compiles product/lmx.c. Everything goes into the new case folder under /tmp.
S=${1:?the stamp}
T=/tmp/k3-helper-lm3-217-$S
REPO=/mnt/c/Nyasha_Planet/LMX
MINE=$REPO/dev/k3-work/helper/lm3-first
TOOLS=$REPO/tools/lmx_dev
TOOL=/home/mtk/k3-tool/lmx
K3=$T/lmx-dev/kernel-3
CASE=$T/case-lm3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -d "$K3/kernel" ] && [ -d "$K3/tests" ] || { echo "no kernel-3 under $T" >&2; exit 2; }
[ ! -e "$CASE" ] || { echo "the case folder is there already: $CASE" >&2; exit 2; }
[ ! -e "$K3/tests/lm3.lm2" ] || { echo "the kernel tests have lm3.lm2 already" >&2; exit 2; }
cp "$MINE/lm3.lm2" "$K3/tests/lm3.lm2" || exit 2
mkdir -p "$CASE/product" || exit 2

echo "== prepare_case.sh, entry lm3.start-run"
sh "$TOOLS/prepare_case.sh" "$K3" "$CASE/sources" "$K3/tests/lm3.lm2" 'lm3\start\run' 2> "$CASE/prepare.err" || { echo "prepare failed:"; cat "$CASE/prepare.err"; exit 3; }
echo "--- recipe.lm2:"; cat "$CASE/sources/recipe.lm2"
echo "--- program.lm2:"; cat "$CASE/sources/program.lm2"
echo "--- sources/test:"; ls "$CASE/sources/test"

echo "== tool, four arguments"
( cd "$CASE" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$CASE/sources/recipe.lm2" "$CASE/sources" "$CASE/sources/program.lm2" "$CASE/product" > "$CASE/tool.out" 2> "$CASE/tool.err" )
trc=$?
echo "tool exit $trc"
echo "--- tool.out (first 20 lines):"; head -20 "$CASE/tool.out"
echo "--- tool.err (first 40 lines):"; head -40 "$CASE/tool.err"
[ "$trc" = 0 ] && [ -f "$CASE/product/lmx.c" ] || { echo "the tool did not write product/lmx.c"; exit 4; }

echo "== flags (target_row.sh, packages.sh) and TinyCC"
export LMX_LIBRARIES="${LMX_LIBRARIES:-$REPO/third_party/lmx_c99_compact/vendor}"
export TCC TCC_LIBDIR ATOMIC
HERE="$TOOLS"
export HERE
. "$TOOLS/packages.sh" || exit 2
. "$TOOLS/target_row.sh" || exit 2
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
packages_apply "$CASE/sources.packages"
echo "CFLAGS=$CFLAGS"; echo "LIBS=$LIBS"; echo "LMX_CSOURCES=$LMX_CSOURCES"
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$CASE/product/lmx" "$CASE/product/lmx.c" $LMX_CSOURCES $LIBS > "$CASE/compile.out" 2>&1 )
crc=$?
echo "tcc exit $crc"
head -60 "$CASE/compile.out"
[ "$crc" = 0 ] && [ -x "$CASE/product/lmx" ] && echo "BUILT: $CASE/product/lmx"
