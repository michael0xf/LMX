#!/bin/sh
# The generations of the kernel in ONE command (docs/spec/CORE.md:219-223 and :249-251; dev/k3-actors/fable/AFTER-THE-BOOTSTRAP-20261221.md,
# sections 2 and 8): every step that changes the kernel is proven by it. One script for the daily loop and for the check before a
# publication.
#   generation 1  THE TOOL, not made from the sources: the seed's (seed/linux: its C compiled, its text beside it), or a tool that
#                 stands already, or — until the bootstrap leaves — the one the Python bootstrap translates (by a switch);
#   product 1     generation 1 translates the kernel's sources (build folder a/2);
#   product 2     product 1's binary translates them (build folder b/3, whose absolute path is another one);
#   product 3     product 2's binary translates them once more (b/4);
#   the verdict   products 2 and 3 compared byte for byte, the C and the text of the program: the fixed point. Product 1 is compared with
#                 product 2 and said: they differ where the change alters what the translator writes (generation 1 writes as before).
# It runs INSIDE WSL Ubuntu, on a checkout with nothing uncommitted under lmx-dev/kernel-3, or on a small checkout without git
# (tools/k3_work.sh: the commit is read from its file .k3-work).
# Usage: sh generations_wsl.sh <the checkout> [<out folder: build/generations of the checkout>] [all | <case> …]
#   With cases (or `all`), the acceptance by product 2's binary follows (acceptance_by_tool_wsl.sh of the checkout).
# Which tool is generation 1, the first that is named or there:
#   LMX_GENERATIONS_FROM_BINARY=<a tool: a binary with its text <binary>.lmx beside it>
#   LMX_GENERATIONS_BOOTSTRAP=1                              the Python bootstrap translates ToolEntry\run (the last commit removes it)
#   LMX_GENERATIONS_SEED=<a folder with lmx.c, and lmx.lmx where the tool reads a text>   else <the checkout>/seed/linux where it is there, else /home/mtk/k3-tool
# LMX_GENERATIONS_BOUND=<seconds>: the bound of one run of the tool (1800).
# Exit: 0 the fixed point holds; 1 it does not; 2 a step did not end as it should (what it said is printed, and kept in the out folder).
set -u
CHECKOUT="${1:-}"
[ -d "$CHECKOUT/lmx-dev/kernel-3" ] || { echo "usage: sh generations_wsl.sh <the checkout> [<out folder>] [all | <case> …]" >&2; exit 2; }
case "$CHECKOUT" in /*) ;; *) CHECKOUT="$(pwd)/$CHECKOUT" ;; esac
SOURCES="$CHECKOUT/lmx-dev/kernel-3"
OUT="${2:-$CHECKOUT/build/generations}"
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
[ "$#" -ge 2 ] && shift 2 || shift "$#"
A="$OUT/a"
B="$OUT/b"

# The pinned TinyCC 0.9.27 (Ubuntu 22.04, LP64) and the flags of the kernel natives, as tools/lmx_dev/native_syntax.py has them
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_SHA256=fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
ATOMIC_SHA256=d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36
CFLAGS="-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
PYTHON="${LMX_GENERATIONS_PYTHON:-python3}"
RUN_BOUND="${LMX_GENERATIONS_BOUND:-1800}"

# git of the checkout: the VM's own, or Windows' for a checkout of its disk. A tree with no .git, or a run folder (.k3-work), has
# none to ask: git.exe on a \\wsl.localhost path of such a tree can hang for minutes. Each call of it is bounded.
git_of() {
    if git -C "$CHECKOUT" rev-parse HEAD > /dev/null 2>&1; then git -C "$CHECKOUT" "$@"; return; fi
    [ -e "$CHECKOUT/.git" ] && [ ! -e "$CHECKOUT/.k3-work" ] && command -v git.exe > /dev/null 2>&1 || return 1
    timeout 10 git.exe -C "$(wslpath -w "$CHECKOUT")" rev-parse HEAD > /dev/null 2>&1 || return 1
    timeout 10 git.exe -C "$(wslpath -w "$CHECKOUT")" "$@"
}
# a step with its bounds: <MiB of address space> <seconds> <the file of the measures> <command…>; its exit is answered
bounded() {
    limit="$1"; seconds="$2"; measures="$3"; shift 3
    ( ulimit -v "$((limit * 1024))" && exec /usr/bin/time -f "%M %e" -o "$measures" timeout "$seconds" "$@" )
}
measure() {  # <the file of the measures> <what the step is> <its exit>: one line said, one line in verdict.txt
    last=$(tail -n 1 "$1" 2> /dev/null)
    if [ -n "$last" ]; then
        line="--- $2: exit $3, the greatest resident set $(printf '%s\n' "$last" | cut -d' ' -f1) KiB, $(printf '%s\n' "$last" | cut -d' ' -f2) s"
    else
        line="--- $2: exit $3 (it ended before /usr/bin/time could write its measures)"
    fi
    echo "$line"
    echo "step: $line" >> "$OUT/verdict.txt"
}
sha() { sha256sum "$1" | cut -d' ' -f1; }
refuse() { echo "$1" >&2; echo "verdict=REFUSED: $1" >> "$OUT/verdict.txt" 2>/dev/null; exit 2; }
build() {  # <the C> <the binary> <the folder of the measures> <what>
    ( ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$3/compile.time" timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS \
        -o "$2" "$1" "$ATOMIC" -pthread > "$3/compile.out" 2>&1 )
    code=$?
    measure "$3/compile.time" "$4 built by TinyCC ($(grep -c warning "$3/compile.out" 2>/dev/null) warnings)" "$code"
    [ "$code" = 0 ] || { head -20 "$3/compile.out"; refuse "the C of $4 is not built"; }
}
translate() {  # <the tool> <the folder of the run and the product> <what>: the four arguments of the tool
    ( cd "$2" && bounded 1212 "$RUN_BOUND" "$2/run.time" "$1" "$SOURCES/recipe.lm2" "$SOURCES" "$SOURCES/tool-program.lm2" "$2" > "$2/run.out" 2> "$2/run.err" )
    code=$?
    measure "$2/run.time" "$3" "$code"
    cat "$2/run.out" "$2/run.err" | head -20 | cut -c1-300
    [ "$code" = 0 ] && [ -f "$2/lmx.c" ] && [ -f "$2/lmx.lmx" ] || refuse "$3: no C or no text of the program"
}

echo "=== the generations of $CHECKOUT"
HEAD=$(git_of rev-parse HEAD 2>/dev/null || sed -n 's/^base=//p' "$CHECKOUT/.k3-work" 2>/dev/null | head -n 1)
[ -n "$HEAD" ] || HEAD=none
echo "the commit: $HEAD"
if [ -n "$(git_of status --porcelain -- lmx-dev/kernel-3 2>/dev/null)" ]; then
    echo "the checkout has changes not committed under lmx-dev/kernel-3: commit them first, the verdict names a commit" >&2
    exit 2
fi
[ -f "$SOURCES/recipe.lm2" ] && [ -f "$SOURCES/tool-program.lm2" ] || { echo "no recipe.lm2 or tool-program.lm2 under lmx-dev/kernel-3" >&2; exit 2; }
for file in "$TCC" "$ATOMIC"; do [ -f "$file" ] || { echo "the pinned toolchain is not at $file" >&2; exit 2; }; done
[ "$(sha "$TCC")" = "$TCC_SHA256" ] || { echo "the pinned tcc does not have the recorded SHA-256" >&2; exit 2; }
[ "$(sha "$ATOMIC")" = "$ATOMIC_SHA256" ] || { echo "libatomic does not have the recorded SHA-256" >&2; exit 2; }

FROM="${LMX_GENERATIONS_FROM_BINARY:-}"
SEED="${LMX_GENERATIONS_SEED:-}"
[ -z "$SEED" ] && [ -f "$CHECKOUT/seed/linux/lmx.c" ] && SEED="$CHECKOUT/seed/linux"
[ -z "$FROM" ] && [ "${LMX_GENERATIONS_BOOTSTRAP:-0}" != 1 ] && [ -z "$SEED" ] && FROM=/home/mtk/k3-tool/lmx
need=900
[ "${LMX_GENERATIONS_BOOTSTRAP:-0}" = 1 ] && need=2500
available=$(free -m | awk '/^Mem:/ {print $7}')
[ "$available" -ge "$need" ] || { echo "less than $need MiB available ($available): start the generations when memory is free" >&2; exit 2; }
rm -rf "$OUT"
mkdir -p "$A/1" "$A/2" "$B/3" "$B/4" || exit 2
{ echo "checkout=$CHECKOUT"; echo "commit=$HEAD"; echo "tcc_sha256=$TCC_SHA256"; echo "libatomic_sha256=$ATOMIC_SHA256"; } > "$OUT/verdict.txt"

# 1. GENERATION 1: the tool
if [ -n "$FROM" ]; then
    [ -x "$FROM" ] && [ -f "$FROM.lmx" ] || refuse "no tool at $FROM (a binary with $FROM.lmx beside it)"
    cp "$FROM" "$A/1/lmx" && cp "$FROM.lmx" "$A/1/lmx.lmx" || exit 2
    echo "--- generation 1: the tool that stands, $FROM (sha256 $(sha "$A/1/lmx"))$([ -f "$(dirname "$FROM")/COMMIT" ] && echo ", the kernel of main $(cat "$(dirname "$FROM")/COMMIT")"); a tree older than that kernel may lack a method its C calls"
    echo "generation1=$FROM $(sha "$A/1/lmx")" >> "$OUT/verdict.txt"
elif [ "${LMX_GENERATIONS_BOOTSTRAP:-0}" = 1 ]; then
    ( cd "$CHECKOUT" && bounded 2048 1800 "$A/1/translate.time" "$PYTHON" -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel \
        lmx-dev/kernel-3/tests/tool_entry.lm2 --entry 'ToolEntry\run' --data-model lp64 --target-os linux -o "$A/1/lmx.c" \
        > "$A/1/translate.out" 2>&1 )
    code=$?
    measure "$A/1/translate.time" "generation 1 translated by the Python bootstrap" "$code"
    [ "$code" = 0 ] && [ -f "$A/1/lmx.c" ] || { head -40 "$A/1/translate.out"; refuse "the bootstrap did not write the C of generation 1"; }
    build "$A/1/lmx.c" "$A/1/lmx" "$A/1" "generation 1"
else
    # a tool with its imprint reads no text: a seed may be lmx.c alone
    [ -f "$SEED/lmx.c" ] || refuse "no seed at $SEED (lmx.c)"
    text=none; [ ! -f "$SEED/lmx.lmx" ] || text=$(sha "$SEED/lmx.lmx")
    echo "--- generation 1: the seed's tool, $SEED (C sha256 $(sha "$SEED/lmx.c"), text $text)"
    echo "generation1=$SEED C $(sha "$SEED/lmx.c") text $text" >> "$OUT/verdict.txt"
    build "$SEED/lmx.c" "$A/1/lmx" "$A/1" "generation 1"
    [ ! -f "$SEED/lmx.lmx" ] || cp "$SEED/lmx.lmx" "$A/1/lmx.lmx" || exit 2
fi

# 2. the three products
if [ "${LMX_GENERATIONS_BOOTSTRAP:-0}" = 1 ] && [ -z "$FROM" ]; then
    # the tool the bootstrap makes takes its four values by the environment
    ( cd "$A/2" && LMX_TOOL_RECIPE="$SOURCES/recipe.lm2" LMX_TOOL_SOURCES="$SOURCES" LMX_TOOL_PROGRAM="$SOURCES/tool-program.lm2" \
        LMX_TOOL_PRODUCT="$A/2" bounded 1212 "$RUN_BOUND" "$A/2/run.time" "$A/1/lmx" > "$A/2/run.out" 2> "$A/2/run.err" )
    code=$?
    measure "$A/2/run.time" "product 1, by generation 1" "$code"
    cat "$A/2/run.out" "$A/2/run.err" | head -20 | cut -c1-300
    [ "$code" = 0 ] && [ -f "$A/2/lmx.c" ] && [ -f "$A/2/lmx.lmx" ] || refuse "generation 1 wrote no C or no text of the program"
else
    translate "$A/1/lmx" "$A/2" "product 1, by generation 1"
fi
build "$A/2/lmx.c" "$A/2/lmx" "$A/2" "product 1"
translate "$A/2/lmx" "$B/3" "product 2, by product 1"
build "$B/3/lmx.c" "$B/3/lmx" "$B/3" "product 2"
translate "$B/3/lmx" "$B/4" "product 3, by product 2"

# 3. THE VERDICT
for n in a/2 b/3 b/4; do
    echo "$n: C $(sha "$OUT/$n/lmx.c") ($(wc -c < "$OUT/$n/lmx.c") bytes), text $(sha "$OUT/$n/lmx.lmx") ($(wc -c < "$OUT/$n/lmx.lmx") bytes)"
done | tee -a "$OUT/verdict.txt"
if cmp -s "$A/2/lmx.c" "$B/3/lmx.c" && cmp -s "$A/2/lmx.lmx" "$B/3/lmx.lmx"; then
    echo "product 1 = product 2" | tee -a "$OUT/verdict.txt"
else
    echo "product 1 differs from product 2: the change alters what the translator writes; lines of the C that differ: $(diff "$A/2/lmx.c" "$B/3/lmx.c" | grep -c '^[<>]')" | tee -a "$OUT/verdict.txt"
fi
if cmp -s "$B/3/lmx.c" "$B/4/lmx.c" && cmp -s "$B/3/lmx.lmx" "$B/4/lmx.lmx"; then
    echo "=== GENERATIONS EQUAL"; echo "verdict=GENERATIONS EQUAL" >> "$OUT/verdict.txt"; code=0
else
    echo "=== GENERATIONS DIFFER"; cmp "$B/3/lmx.c" "$B/4/lmx.c" | head -2; cmp "$B/3/lmx.lmx" "$B/4/lmx.lmx" | head -2
    echo "verdict=GENERATIONS DIFFER" >> "$OUT/verdict.txt"; code=1
fi
if [ "$#" -gt 0 ] && [ "$code" = 0 ]; then
    [ "$1" = all ] && shift
    bash "$CHECKOUT/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CHECKOUT" "$B/3/lmx" "$OUT/acceptance" --jobs 3 "$@" 2>&1 | cut -c1-240
    code=$?
fi
exit $code
