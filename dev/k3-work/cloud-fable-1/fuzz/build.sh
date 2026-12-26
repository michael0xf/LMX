#!/bin/sh
# build.sh [<out folder>] : builds the programs of the tool with the kernel's tool and TinyCC.
#   <out>/gen/lmx   the generator (gen.lm2 with its parts g_*.lm2), a program of its own
#   <out>/reduce/lmx  the reduction of a find (reduce.lm2 with the same parts)
#   <out>/jit/lmx   the runner of the sys.translate road (jit.lm2), kernel code built with tests/sljit_emit.lm2 and the package sljit
# TOOL is the kernel's tool with lmx.c, lmx.lmx and lmx.build beside it (default /home/mtk/k3-tool/lmx, as dev/k3-work/CLOUD.md says).
# Exit: 0 both built; 2 not.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
OUT=${1:-$REPO/build/cloud-fable-1/fuzz}
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
TCC="$R/usr/bin/tcc -B$R/usr/lib/x86_64-linux-gnu/tcc"
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
[ -x "$TOOL" ] || { echo "no tool: $TOOL" >&2; exit 2; }
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
one() { # <name> <recipe word> <root line> <extra flags> <files...>
    name=$1; word=$2; line=$3; extra=$4; shift 4
    rm -rf "$OUT/$name"; mkdir -p "$OUT/$name/sources/test" || exit 2
    cp "$@" "$OUT/$name/sources/test/" || exit 2
    printf 'recipe:\n    %s: test\n    product: "lmx.c"\n    checks:\n' "$word" > "$OUT/$name/sources/recipe.lm2"
    printf '%s\n' "$line" > "$OUT/$name/sources/program.lm2"
    ( cd "$OUT/$name" && "$TOOL" "$OUT/$name/sources/recipe.lm2" "$OUT/$name/sources" "$OUT/$name/sources/program.lm2" "$OUT/$name" > tool.out 2>&1 ) \
        || { echo "the tool refused $name:"; grep -v '^tool: text' "$OUT/$name/tool.out" | head -n 12; exit 2; }
    $TCC $CFLAGS $extra -o "$OUT/$name/lmx" "$OUT/$name/lmx.c" $LIBS > "$OUT/$name/compile.out" 2>&1 \
        || { echo "TinyCC refused $name:"; head -n 8 "$OUT/$name/compile.out"; exit 2; }
    echo "built $OUT/$name/lmx"
}
one gen program 'Gen\run()' "" "$HERE/gen.lm2" "$HERE/g_state.lm2" "$HERE/g_make.lm2" "$HERE/g_eval.lm2" "$HERE/g_emit.lm2" "$HERE/g_main.lm2"
[ ! -f "$HERE/reduce.lm2" ] || one reduce program 'Reduce\run()' "" "$HERE/reduce.lm2" "$HERE/g_state.lm2" "$HERE/g_make.lm2" "$HERE/g_eval.lm2" "$HERE/g_emit.lm2" "$HERE/g_main.lm2"
one jit packages 'JitRun.run()' "-I$REPO/third_party/sljit/sljit_src" "$HERE/jit.lm2" "$REPO/lmx-dev/kernel-3/tests/sljit_emit.lm2"
