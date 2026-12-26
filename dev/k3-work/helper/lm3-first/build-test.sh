#!/bin/sh
# build-test.sh STAMP CASE PROGRAM ENTRY (helper, 25 December 2026): builds one test program of the crypto package (PROGRAM, an L2 file of the
# repository, for example lmx-dev/libraries/crypto/tests/sha256_vectors.lm2; ENTRY its run method, for example SHA256Vectors\run) on kernel 217 of the
# export STAMP, as build-c.sh does for the runner: the export of 1-export.sh is REUSED, the package crypto is copied from the repository, and the case
# and its package folder go under /tmp/k3-helper-lm3-217-STAMP. The kernel tests of the export are not touched. Run the product afterwards: its exit
# code is the result of the test (0 where all checks pass). A retry takes a new CASE name, since a case folder is never reused.
S=${1:?the stamp}
CASE_NAME=${2:?the case name}
PROGRAM=${3:?the program file of the repository}
ENTRY=${4:?the entry method, for example SHA256Vectors\\run}
REPO=/mnt/c/Nyasha_Planet/LMX
MINE=$REPO/dev/k3-work/helper/lm3-first
TOOLS=$REPO/tools/lmx_dev
TOOL=/home/mtk/k3-tool/lmx
T=/tmp/k3-helper-lm3-${K:-217}-$S
K3=$T/lmx-dev/kernel-3
CASE=$T/$CASE_NAME
PKG=$T/pkgs-$CASE_NAME
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export LMX_LIBRARIES="${LMX_LIBRARIES:-$REPO/third_party/lmx_c99_compact/vendor}"
[ -d "$K3/kernel" ] && [ -d "$K3/tests" ] || { echo "no kernel-3 under $T" >&2; exit 2; }
[ -f "$PROGRAM" ] || { echo "no program file: $PROGRAM" >&2; exit 2; }
[ ! -e "$CASE" ] || { echo "the case folder is there already: $CASE" >&2; exit 2; }
[ ! -e "$PKG" ] || { echo "the package folder is there already: $PKG" >&2; exit 2; }
mkdir -p "$PKG/crypto" "$CASE/product" || exit 2
# the crypto package from the repository, as build-c.sh stages it
cp -r "$REPO/lmx-dev/libraries/crypto/." "$PKG/crypto/" || exit 2
echo "== packages staged:"; ls "$PKG/crypto" | tr '\n' ' '; echo

printf '%s\n' "== prepare_case.sh, entry $ENTRY, packages crypto"
LMX_PACKAGES="$PKG" LMX_CASE_PACKAGES="crypto" sh "$TOOLS/prepare_case.sh" "$K3" "$CASE/sources" "$PROGRAM" "$ENTRY" 2> "$CASE/prepare.err" || { echo "prepare failed:"; cat "$CASE/prepare.err"; exit 3; }
echo "--- sources.packages:"; cat "$CASE/sources.packages"

echo "== tool, four arguments"
( cd "$CASE" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$CASE/sources/recipe.lm2" "$CASE/sources" "$CASE/sources/program.lm2" "$CASE/product" > "$CASE/tool.out" 2> "$CASE/tool.err" )
trc=$?
echo "tool exit $trc"
echo "--- tool.out (first 5 lines):"; head -5 "$CASE/tool.out"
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
( ulimit -v $((1212 * 1024)) && exec timeout 600 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$CASE/product/lmx" "$CASE/product/lmx.c" $LMX_CSOURCES $LIBS > "$CASE/compile.out" 2>&1 )
crc=$?
echo "tcc exit $crc"
head -60 "$CASE/compile.out"
[ "$crc" = 0 ] && [ -x "$CASE/product/lmx" ] && echo "BUILT: $CASE/product/lmx"

echo "== run the product (its exit code is the test's result)"
if [ -x "$CASE/product/lmx" ]; then
    ( ulimit -v $((1212 * 1024)) && cd "$CASE" && timeout 120 "$CASE/product/lmx" > "$CASE/run.out" 2> "$CASE/run.err" )
    echo "run exit $?"
    echo "--- run.out:"; head -20 "$CASE/run.out"
    echo "--- run.err:"; head -20 "$CASE/run.err"
fi
