#!/bin/sh
# One run of the SLJIT slice-1 test in WSL: the test (sljit_int.lm2) and the emitter it names (sljit_emit.lm2) are copied to
# /tmp/k3-sljit-int-<tag>/tests, the case is prepared by the shared prepare_case.sh, the tool of the tree translates it, the
# pinned TinyCC for Linux builds the product C, and the native program runs. The same ulimit and timeouts as the acceptance.
#   sh run_case.sh <tag> <test file, a WSL path> [<emitter file, a WSL path>]
# Files left in /tmp/k3-sljit-int-<tag>: inputs.sha256, prepare.log, tool.out, tool.err, tool.code, compile.out, compile.code,
# run.out, run.err, run.code. Exit: 3 the machine is not free (nothing run), 2 a step before the run failed, 0 the steps ran.
set -u
TAG=${1:?tag}
TEST=${2:?test file}
EMIT=${3:-/mnt/c/Nyasha_Planet/LMX/dev/k3-work/sonnet/kernel-3/tests/sljit_emit.lm2}
# the tree (its lmx-dev/kernel-3 and third_party) and the tool: the ones named in the order unless TREE and TOOL are set
TREE=${TREE:-/tmp/k3-work-sonnet-424}
TOOL=${TOOL:-/tmp/k3-coder-fast-sonnet424/generations/b/3/lmx}
PREPARE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-sljit-int-$TAG
NAME=$(basename "$TEST")
# the entry of the program: the test's run unless ENTRY names another method (the probe names SljitWait\run)
if [ -z "${ENTRY:-}" ]; then ENTRY='SljitInt\run'; fi

# at least 1500 MiB available and load below 14; otherwise wait (40 tries of 30 seconds) and exit 3 without running
free_ok() {
    mem=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
    load=$(cut -d' ' -f1 /proc/loadavg)
    [ "$mem" -ge 1500 ] && awk -v l="$load" 'BEGIN{exit !(l < 14)}'
}
tries=0
until free_ok; do
    tries=$((tries + 1))
    if [ "$tries" -ge 40 ]; then
        echo "not run: $(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) MiB available, load $(cut -d' ' -f1 /proc/loadavg)"
        exit 3
    fi
    sleep 30
done

rm -rf "$W" && mkdir -p "$W/tests" "$W/product" || exit 2
cp "$TEST" "$W/tests/$NAME" && cp "$EMIT" "$W/tests/sljit_emit.lm2" || exit 2
sha256sum "$W/tests/$NAME" "$W/tests/sljit_emit.lm2" \
    "$TREE/lmx-dev/kernel-3/tests/sljit_int.lm2" "$TREE/lmx-dev/kernel-3/tests/sljit_emit.lm2" > "$W/inputs.sha256" 2>&1

# the folder the tool translates, as the acceptance prepares it; the entry is the program's one root line
sh "$PREPARE" "$TREE/lmx-dev/kernel-3" "$W/sources" "$W/tests/$NAME" "$ENTRY" > "$W/prepare.log" 2>&1 || {
    echo "prepare failed: see $W/prepare.log"
    exit 2
}

# the tool runs inside the product folder with the recipe, the sources, the program and the product folder
(cd "$W/product" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" \
    "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err")
echo $? > "$W/tool.code"

if [ "$(cat "$W/tool.code")" = 0 ] && [ -f "$W/product/lmx.c" ]; then
    (ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" \
        -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I"$TREE/third_party/sljit/sljit_src" \
        -pthread -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 \
        -o "$W/product/lmx" "$W/product/lmx.c" "$ATOMIC" > "$W/compile.out" 2>&1)
    echo $? > "$W/compile.code"
else
    echo skipped > "$W/compile.code"
fi

if [ "$(cat "$W/compile.code")" = 0 ]; then
    # the product is named lmx, as the translator names its C: the program text lmx.lmx lies beside it
    (cd "$W" && ulimit -v $((1212 * 1024)) && exec timeout 120 "$W/product/lmx" > "$W/run.out" 2> "$W/run.err")
    echo $? > "$W/run.code"
else
    echo skipped > "$W/run.code"
fi

echo "tag=$TAG tool=$(cat "$W/tool.code") compile=$(cat "$W/compile.code") run=$(cat "$W/run.code")"
