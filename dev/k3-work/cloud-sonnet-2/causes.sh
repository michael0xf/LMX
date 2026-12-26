#!/bin/sh
# causes.sh [<name> ...] : every short program of causes/ (all where none is named) by the translator and, where it translates, by
# TinyCC and by a run; one line each: <name> TAB <answer>. The file is the whole program, with its own root line.
# `# road: interpreter` in the first line: the program's root asks by a letter, the answer is the interpreter's.
# Environment: TOOL, LMX_TCC_ROOT, ATOMIC, OUT.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../.." && pwd)
TOOL=${TOOL:?the translator built from seed/linux}
OUT=${OUT:-$REPO/build/cloud-sonnet-2/causes}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
. "$REPO/tools/lmx_dev/target_row.sh"
[ $# -gt 0 ] || set -- $(cd "$HERE/causes" && ls *.lm2 | sed 's/\.lm2$//')
for n in "$@"; do
    W=$OUT/$n; rm -rf "$W"; mkdir -p "$W/examples" "$W/bin"
    if head -1 "$HERE/causes/$n.lm2" | grep -q 'road: interpreter'; then
        # the program declares `ZProbe:` and the root asks its own Thread for ZProbe\run() by a letter
        sed 1d "$HERE/causes/$n.lm2" > "$W/examples/zcheck.lm2"
        sed -n '/^BookDriver:/,/^LETTER$/p' "$HERE/run.sh" | sed '/^LETTER$/d' > "$W/program.lm2"
    else
        cp "$HERE/causes/$n.lm2" "$W/program.lm2"
        printf 'Nothing:\n' > "$W/examples/nothing.lm2"
    fi
    printf 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n' > "$W/recipe.lm2"
    ( cd "$W" && timeout 120 "$TOOL" recipe.lm2 . program.lm2 bin > tool.out 2>&1 ); rc=$?
    if [ $rc = 0 ]; then
        lmx_target "$W/bin/lmx.build" "$ATOMIC"
        "$R/usr/bin/tcc" "-B$R/usr/lib/x86_64-linux-gnu/tcc" $CFLAGS -o "$W/bin/lmx" "$W/bin/lmx.c" $LIBS > "$W/tcc.out" 2>&1 || { printf '%s\tTinyCC: %s\n' "$n" "$(head -3 "$W/tcc.out" | tr '\n' ' ')"; continue; }
        ( cd "$W" && timeout 30 ./bin/lmx > run.out 2>&1 ); rc=$?
        printf '%s\trun %s %s\n' "$n" "$rc" "$(tr '\n' ' ' < "$W/run.out")"
    else
        printf '%s\tTool %s: %s\n' "$n" "$rc" "$(grep -v -e '^tool: ' -e '^every method is walked' -e '^the graph has no text' -e '^L1Unit prints' -e '^[[:space:]]*$' "$W/tool.out" | tr '\n' ' ')"
    fi
done
