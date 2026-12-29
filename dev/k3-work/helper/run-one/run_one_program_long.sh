#!/bin/bash
# run_one_program.sh: one LMX program, translated by the kernel tool, compiled by the pinned TinyCC and run ONCE; prints its stdout.
# Run it only inside the room, from WSL:
#   ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh bash <this file> <checkout> <tool> <program.lm2> <entry|-> [direct|case]
# direct (default): the road of dev/k3-work/astra-web/books/check.py. The file becomes examples/probe.lm2, the recipe says `program: examples`,
#   the root line is `<entry>()`. No preparation program. One self-contained file; the entry is required.
# case: the acceptance's road. prepare_case.sh makes the folder (the file's module closure, `components: kernel`). The preparation program is built
#   by <tool>, which needs <tool>.c, <tool>.lmx and lmx.build beside it (tools/lm3/build.sh). The entry may be - for a file with root code.
# stdout: the program's own standard output, byte for byte. stderr: status lines and the work folder.
# exit: 0 the program ran (its exit code is on the status line); 2 bad call or preparation refused; 3 the tool refused; 4 the C compiler refused.
set -u
[ $# -ge 4 ] || { echo "usage: run_one_program.sh <checkout> <tool> <program.lm2> <entry|-> [direct|case]" >&2; exit 2; }
CHECKOUT=$(cd "$1" && pwd) || exit 2
TOOL=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
FILE=$(cd "$(dirname "$3")" && pwd)/$(basename "$3")
ENTRY=$4
MODE=${5:-direct}
[ -x "$TOOL" ] || { echo "no executable tool: $TOOL" >&2; exit 2; }
[ -f "$FILE" ] || { echo "no program file: $FILE" >&2; exit 2; }
case "$MODE" in
    direct) [ "$ENTRY" != - ] || { echo "the direct road needs an entry, for instance Probe\\run" >&2; exit 2; } ;;
    case) ;;
    *) echo "the mode is direct or case, not $MODE" >&2; exit 2 ;;
esac
# the pinned TinyCC, its library folder and libatomic, as acceptance_by_tool_wsl.sh lines 100-102 set them
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export LMX_LIBRARIES="$CHECKOUT/third_party/lmx_c99_compact/vendor"
W=$(mktemp -d /tmp/k3-helper-run.XXXXXX) || exit 2
mkdir -p "$W/sources" "$W/product" || exit 2
echo "work folder, kept for reading (its owner removes it): $W" >&2

# 1. prepare: the folder the tool reads
if [ "$MODE" = direct ]; then
    mkdir -p "$W/sources/examples" || exit 2
    cp "$FILE" "$W/sources/examples/probe.lm2" || exit 2
    printf 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2" || exit 2
    printf '%s()\n' "$ENTRY" > "$W/sources/program.lm2" || exit 2
else
    env -u LMX_CASE_CLOSURE -u LMX_PREPARE LMX_PREPARE_TOOL="$TOOL" \
        sh "$CHECKOUT/tools/lmx_dev/prepare_case.sh" "$CHECKOUT/lmx-dev/kernel-3" "$W/sources" "$FILE" "$ENTRY" \
        > "$W/prepare.out" 2> "$W/prepare.err" < /dev/null
    prepared=$?
    if [ "$prepared" != 0 ]; then echo "PREPARE exit $prepared: $(grep -m1 . "$W/prepare.err")" >&2; exit 2; fi
fi

# 2. translate: the tool with the four arguments of its start, under the acceptance's cap of 1212 MiB of address space
( cd "$W" && ulimit -c 0 && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) \
    > "$W/tool.out" 2> "$W/tool.err" < /dev/null
told=$?
if [ "$told" != 0 ] || [ ! -f "$W/product/lmx.c" ]; then
    said=$(cat "$W/tool.out" "$W/tool.err" | grep -v '^tool: exit' | grep -m1 .)
    echo "REFUSED the tool's exit $told: ${said:-no words}" >&2
    exit 3
fi

# 3. compile: the flags and libraries that the tool's own lmx.build names (target_row.sh), by the pinned TinyCC
. "$CHECKOUT/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$W/product/lmx" "$W/product/lmx.c" $LMX_CSOURCES $LIBS ) \
    > "$W/compile.out" 2>&1 < /dev/null
built=$?
if [ "$built" != 0 ]; then echo "TCC exit $built: $(grep -m1 . "$W/compile.out")" >&2; exit 4; fi

# 4. run: once, from the work folder, with an empty stdin; stdout and stderr kept apart, as the acceptance keeps them
( cd "$W" && ulimit -c 0 && ulimit -v $((1212 * 1024)) && exec timeout 600 stdbuf -oL "$W/product/lmx" ) > "$W/run.out" 2> "$W/run.err" < /dev/null
ran=$?
cat "$W/run.out"
echo "program exit $ran (124: the timeout ended it; 134: abort; files in $W)" >&2
head -n 20 "$W/run.err" >&2
exit 0
