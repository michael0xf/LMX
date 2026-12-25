#!/bin/sh
# case_build.sh TAG TREE TESTFILE ENTRY (haiku, 24 December 2026): one build and one run of a kernel test of the tree TREE (a scratch copy of
# the archive), as the acceptance builds it: TESTFILE is a file of the tree's kernel-3/tests folder, ENTRY its entry (Group\method), packages: sljit.
# It is the check that the shared tool and the tree agree on a case of the acceptance (sljit_int, expected exit 0), before the census's own
# result is trusted. Exit: 2 a step before the translation failed; 3 the translation failed; 4 the C did not compile; the run's exit otherwise.
set -u
TAG=${1:?tag}
TREE=${2:?tree}
FILE=${3:?test file in the kernel-3 tests folder of the tree}
ENTRY=${4:?entry}
PREPARE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-haiku-case-$TAG
[ -e "$W" ] && { echo "exists: $W"; exit 2; }
mkdir -p "$W/product" || exit 2
export LMX_CASE_PACKAGES=sljit
export LMX_PACKAGES="$TREE/lmx-dev/libraries"
export LMX_LIBRARIES="$TREE/third_party/lmx_c99_compact/vendor"
sh "$PREPARE" "$TREE/lmx-dev/kernel-3" "$W/sources" "$FILE" "$ENTRY" > "$W/prepare.log" 2>&1 || { echo "prepare failed: $W/prepare.log"; exit 2; }
(cd "$W/product" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" \
    "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err")
TOOLCODE=$?
echo "tool exit $TOOLCODE"
[ "$TOOLCODE" = 0 ] && [ -f "$W/product/lmx.c" ] || { echo "translation failed: $W/tool.out"; exit 3; }
(ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" \
    -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I"$TREE/third_party/sljit/sljit_src" \
    -pthread -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 \
    -o "$W/product/lmx" "$W/product/lmx.c" "$ATOMIC" > "$W/compile.out" 2>&1)
CC=$?
echo "compile exit $CC"
[ "$CC" = 0 ] || { echo "compile failed: $W/compile.out"; exit 4; }
(cd "$W" && ulimit -v $((1212 * 1024)) && exec timeout 120 "$W/product/lmx" > "$W/run.out" 2> "$W/run.err")
RC=$?
echo "run exit $RC"
echo "CASE-BUILD-END $W"
exit "$RC"
