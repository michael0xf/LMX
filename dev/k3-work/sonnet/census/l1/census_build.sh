#!/bin/sh
# census_build.sh TAG TREE (haiku, 24 December 2026): one build of the SLJIT census against the tree TREE (a folder of the kernel's git archive,
# with lmx-dev/kernel-3, lmx-dev/libraries and third_party). The census program and its emitter copy (this folder) are prepared as a program
# with the entry SljitCensus\run, the way run_case.sh prepares sljit_int; the shared tool translates them; the pinned TinyCC for Linux compiles
# them with the sljit flags of the sljit_int run. The product is /tmp/k3-haiku-census-TAG/product/lmx: run it with
# LMX_CENSUS_PROGRAM=<the program file> in its environment (census_run.sh does that for a list of files).
# Exit: 2 a step before the translation failed; 3 the translation failed; 4 the C did not compile; 0 the product is built.
set -u
TAG=${1:?tag}
TREE=${2:?tree}
HERE=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/census/l1
PREPARE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-haiku-census-$TAG
[ -e "$W" ] && { echo "exists: $W"; exit 2; }
mkdir -p "$W/product" || exit 2
# The census is a kernel test, as sljit_int is: its folder must be the kernel's tests folder (prepare_case reads that folder as kernel code, so the
# kernel's names are visible to it). The census and its emitter copy go into the TREE's tests folder, which is a scratch copy of the archive, never
# the repository. EMIT (optional): the emitter to take instead of this folder's copy, e.g. the tree's own file, to test the tool on the unpatched one.
TESTS="$TREE/lmx-dev/kernel-3/tests"
cp "$HERE/sljit_census.lm2" "$TESTS/sljit_census.lm2" && cp "${EMIT:-$HERE/sljit_emit.lm2}" "$TESTS/sljit_emit.lm2" || exit 2
export LMX_CASE_PACKAGES=sljit
export LMX_PACKAGES="$TREE/lmx-dev/libraries"
export LMX_LIBRARIES="$TREE/third_party/lmx_c99_compact/vendor"

sh "$PREPARE" "$TREE/lmx-dev/kernel-3" "$W/sources" "$TESTS/sljit_census.lm2" 'SljitCensus\run' > "$W/prepare.log" 2>&1 || {
    echo "prepare failed: $W/prepare.log"
    exit 2
}

(cd "$W/product" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" \
    "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err")
TOOLCODE=$?
echo "$TOOLCODE" > "$W/tool.code"
echo "tool exit $TOOLCODE"
[ "$TOOLCODE" = 0 ] && [ -f "$W/product/lmx.c" ] || { echo "translation failed: $W/tool.err"; exit 3; }

(ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" \
    -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I"$TREE/third_party/sljit/sljit_src" \
    -pthread -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 \
    -o "$W/product/lmx" "$W/product/lmx.c" "$ATOMIC" > "$W/compile.out" 2>&1)
CC=$?
echo "$CC" > "$W/compile.code"
echo "compile exit $CC"
[ "$CC" = 0 ] || { echo "compile failed: $W/compile.out"; exit 4; }
echo "CENSUS-BUILD-OK $W"
