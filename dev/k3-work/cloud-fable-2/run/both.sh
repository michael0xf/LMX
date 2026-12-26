#!/bin/sh
# both.sh TOOL PROGRAM.lm2 [OUT]: one program on both roads, as dev/k3-work/astra-web/books/check.py does it.
#   road 1 (translator): the root calls Probe\run(); road 2 (interpreter): the root posts it to its own Thread.
# Prints: <program> <TAB> <road 1> <TAB> <road 2>; the folders of both products stay under OUT.
TOOL=$1; P=$2; OUT=${3:-/tmp/k3-cf2/one/$(basename "$P" .lm2)}
R=$(cd "$(dirname "$0")" && pwd)
ROOT=${LMX_ROOT:-/home/user/lmx}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0}
. "$ROOT/tools/lmx_dev/target_row.sh"
lmx_target "$TOOL.build" "$ATOMIC"
rm -rf "$OUT"; mkdir -p "$OUT"
road() {  # <name> <root file>
    F=$OUT/$1; mkdir -p "$F/examples" "$F/bin"
    cp "$P" "$F/examples/probe.lm2"
    printf 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n' > "$F/recipe.lm2"
    cp "$2" "$F/program.lm2"
    ( cd "$F" && timeout 120 "$TOOL" "$F/recipe.lm2" "$F" "$F/program.lm2" "$F/bin" > tool.out 2>&1 ); c=$?
    if [ $c != 0 ]; then printf 'Tool %s %s' "$c" "$(grep -v -e '^tool: text:' -e '^tool: exit' "$F/tool.out" | tr '\n' ' ' | sed "s#$F/##g" | cut -c1-230)"; return; fi
    ( cd "$F" && timeout 120 tcc $CFLAGS -o bin/lmx bin/lmx.c $LIBS > cc.out 2>&1 ); c=$?
    if [ $c != 0 ]; then printf 'TinyCC %s %s' "$c" "$(head -3 "$F/cc.out" | tr '\n' ' ' | cut -c1-230)"; return; fi
    ( cd "$F" && timeout 60 ./bin/lmx > run.out 2>&1 ); c=$?
    printf '%s %s' "$c" "$(tr '\n' ' ' < "$F/run.out" | cut -c1-200)"
}
printf '%s\t' "$P"
road direct "$R/direct.lm2"; printf '\t'; road letter "$R/letter.lm2"; printf '\n'
