#!/bin/sh
# dev/k3-work/mac-haiku/setjmp-probe/run.sh (mac-haiku, 23 December 2026, for mac-opus's probe of the C door): setjmp and longjmp on macOS
# with TinyCC, in three L2 programs (door.lm2 with entry Enter\run, local.lm2 with entry Local\run, setjmp_v3.lm2 = haiku's file from main
# with entry Case\run). Each program: prepare_case with its
# entry; the tool of kernel 539cefe6e (build/mac-haiku/tool539/b, built from that commit's seed by run539.sh; copied first to build/mac-haiku/probe-tool539); the tool translates; TinyCC builds the
# C with the switches of run_examples.sh and mac_shim.h; the program is executed. The same C is also built and executed with the system
# cc beside tcc. One block of lines per program: the tool's exit, TinyCC's exit, the run's exit and the output, cc's exit and its output.
# A refusal or a failure stops that program with its first lines; the next program still runs.
#   sh dev/k3-work/mac-haiku/setjmp-probe/run.sh <work folder, outside the checkout>      (from the root of the checkout)
set -u
ROOT=$(pwd)
W=${1:?work folder}
P=$ROOT/dev/k3-work/mac-haiku/setjmp-probe
TAG=${TAG:-tool539}
TOOLDIR=${TOOLDIR:-$ROOT/build/mac-haiku/tool539/b}
T=$ROOT/build/mac-haiku/probe-$TAG
SHIM=${LMX_SHIM:-$ROOT/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/mac_shim.h}
PREP=${LMX_PREPARE_CASE_SH:-$ROOT/dev/k3-work/mac-haiku/tools/lmx_dev_pinned/prepare_case.sh}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
test -x "$TOOLDIR/lmx" && test -f "$TOOLDIR/lmx.lmx" || { echo "no tool at $TOOLDIR (lmx and lmx.lmx): build it first"; exit 2; }
if [ ! -f "$T/lmx.lmx" ]; then
    rm -rf "$T"
    mkdir -p "$T" && cp "$TOOLDIR/lmx" "$TOOLDIR/lmx.lmx" "$T/" && cp -R "$TOOLDIR/sources" "$T/sources" || exit 2
fi
MODS=$(ls "$T"/sources/kernel/*.lm2 "$T"/sources/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')

one() {  # <program stem> <entry>
    name=$1
    entry=$2
    D=$W/$name
    rm -rf "$D"
    mkdir -p "$D/product" "$D/cc" "$D/out" "$D/cc/out" || return 1
    echo "== $name, entry $entry"
    if ! sh "$PREP" "$T/sources" "$D/sources" "$P/$name.lm2" "$entry" > "$D/prep.out" 2>&1; then
        echo "prepare: $(head -n 1 "$D/prep.out")"
        return 1
    fi
    ( cd "$D" && "$T/lmx" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/program.lm2" "$D/product" > "$D/tool.out" 2> "$D/tool.err" )
    t=$?
    echo "tool exit $t: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^ *$' | head -n 3 | tr '\n' ' ' | cut -c1-300)"
    if [ "$t" != 0 ] || [ ! -f "$D/product/lmx.c" ]; then
        return 1
    fi
    "$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include "$SHIM" -o "$D/product/tcc_run" "$D/product/lmx.c" > "$D/cc.out" 2>&1
    b=$?
    echo "TinyCC exit $b: $(grep -v '^ *$' "$D/cc.out" | head -n 3 | tr '\n' ' ' | cut -c1-300)"
    if [ "$b" = 0 ]; then
        cp "$D/product/lmx.lmx" "$D/product/tcc_run.lmx" || return 1
        ( cd "$D/product" && LMX_KERNEL_TEST_ROOT="$ROOT" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell \
            LMX_KERNEL_TEST_OUT="$D/out" perl -e 'alarm 60; exec @ARGV' ./tcc_run > "$D/run.out" 2> "$D/run.err" )
        r=$?
        echo "run exit $r (TinyCC): $(cat "$D/run.out" "$D/run.err" | grep -v '^ *$' | head -n 3 | tr '\n' ' ' | cut -c1-300)"
    fi
    cc -pthread -D_GNU_SOURCE -o "$D/cc/sys_run" "$D/product/lmx.c" > "$D/cc/cc.out" 2>&1
    c=$?
    echo "system cc exit $c: $(grep -v '^ *$' "$D/cc/cc.out" | head -n 3 | tr '\n' ' ' | cut -c1-300)"
    if [ "$c" = 0 ]; then
        cp "$D/product/lmx.lmx" "$D/cc/sys_run.lmx" || return 1
        ( cd "$D/cc" && LMX_KERNEL_TEST_ROOT="$ROOT" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell \
            LMX_KERNEL_TEST_OUT="$D/cc/out" perl -e 'alarm 60; exec @ARGV' ./sys_run > "$D/cc/run.out" 2> "$D/cc/run.err" )
        s=$?
        echo "run exit $s (system cc): $(cat "$D/cc/run.out" "$D/cc/run.err" | grep -v '^ *$' | head -n 3 | tr '\n' ' ' | cut -c1-300)"
    fi
    return 0
}

mkdir -p "$W" || exit 2
one setjmp_v3 Case\\run
one door Enter\\run
one local Local\\run
