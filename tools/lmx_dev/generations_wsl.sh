#!/bin/sh
# The generations of the kernel in ONE command (docs/spec/CORE.md:219-223 and :249-251; dev/k3-actors/fable/AFTER-THE-BOOTSTRAP-20261221.md,
# sections 2 and 8): every step that changes the kernel is proven by it. One script for the daily loop and for the check before a
# publication.
#   generation 1  THE TOOL, not made from the sources: the seed's (seed/linux: its C compiled, its text beside it),
#                 or a tool that stands already;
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
#   LMX_GENERATIONS_SEED=<a folder with lmx.c and lmx.lmx>   else <the checkout>/seed/linux where it is there, else /home/mtk/k3-tool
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
RUN_BOUND="${LMX_GENERATIONS_BOUND:-300}"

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
refuse() { printf '%s\n' "$1" >&2; printf '%s\n' "verdict=REFUSED: $1" >> "$OUT/verdict.txt" 2>/dev/null; exit 2; }
build() {  # <the C> <the binary> <the folder of the measures> <what>
    lmx_target "$(dirname "$1")/lmx.build" "$ATOMIC"
    ( ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$3/compile.time" timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS \
        -o "$2" "$1" $LIBS > "$3/compile.out" 2>&1 )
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
. "$CHECKOUT/tools/lmx_dev/target_row.sh"
for file in "$TCC" "$ATOMIC"; do [ -f "$file" ] || { echo "the pinned toolchain is not at $file" >&2; exit 2; }; done
[ "$(sha "$TCC")" = "$TCC_SHA256" ] || { echo "the pinned tcc does not have the recorded SHA-256" >&2; exit 2; }
[ "$(sha "$ATOMIC")" = "$ATOMIC_SHA256" ] || { echo "libatomic does not have the recorded SHA-256" >&2; exit 2; }

FROM="${LMX_GENERATIONS_FROM_BINARY:-}"
SEED="${LMX_GENERATIONS_SEED:-}"
[ -z "$SEED" ] && [ -f "$CHECKOUT/seed/linux/lmx.c" ] && SEED="$CHECKOUT/seed/linux"
[ -z "$FROM" ] && [ -z "$SEED" ] && FROM=/home/mtk/k3-tool/lmx
need=900
available=$(free -m | awk '/^Mem:/ {print $7}')
[ "$available" -ge "$need" ] || { echo "less than $need MiB available ($available): start the generations when memory is free" >&2; exit 2; }
rm -rf "$OUT"
mkdir -p "$A/1" "$A/2" "$B/3" "$B/4" || exit 2
{ echo "checkout=$CHECKOUT"; echo "commit=$HEAD"; echo "tcc_sha256=$TCC_SHA256"; echo "libatomic_sha256=$ATOMIC_SHA256"; } > "$OUT/verdict.txt"

# 1. GENERATION 1: the tool
if [ -n "$FROM" ]; then
    [ -x "$FROM" ] && [ -f "$FROM.lmx" ] || refuse "no tool at $FROM (a binary with $FROM.lmx beside it)"
    cp "$FROM" "$A/1/lmx" && cp "$FROM.lmx" "$A/1/lmx.lmx" || exit 2
    printf '%s\n' "--- generation 1: the tool that stands, $FROM (sha256 $(sha "$A/1/lmx"))$([ -f "$(dirname "$FROM")/COMMIT" ] && printf ', the kernel of main %s' "$(cat "$(dirname "$FROM")/COMMIT")"); a tree older than that kernel may lack a method its C calls"
    echo "generation1=$FROM $(sha "$A/1/lmx")" >> "$OUT/verdict.txt"
else
    # the tool reads its graph at its start from the text beside it
    [ -f "$SEED/lmx.c" ] && [ -f "$SEED/lmx.lmx" ] || refuse "no seed at $SEED (lmx.c and lmx.lmx)"
    text=$(sha "$SEED/lmx.lmx")
    echo "--- generation 1: the seed's tool, $SEED (C sha256 $(sha "$SEED/lmx.c"), text $text)"
    echo "generation1=$SEED C $(sha "$SEED/lmx.c") text $text" >> "$OUT/verdict.txt"
    build "$SEED/lmx.c" "$A/1/lmx" "$A/1" "generation 1"
    cp "$SEED/lmx.lmx" "$A/1/lmx.lmx" || exit 2
fi

# 2. the three products
translate "$A/1/lmx" "$A/2" "product 1, by generation 1"
build "$A/2/lmx.c" "$A/2/lmx" "$A/2" "product 1"
translate "$A/2/lmx" "$B/3" "product 2, by product 1"
build "$B/3/lmx.c" "$B/3/lmx" "$B/3" "product 2"
translate "$B/3/lmx" "$B/4" "product 3, by product 2"

# The second line of the C names the kernel that wrote it (the text of its graph). Where a change alters how the tool writes its OWN text, product 2 is
# still written by the older writer's text and product 3 by the new one: their texts are equal and their C differ in that line alone. One generation
# more settles it, and the verdict is asked of that pair. Any other difference stays a difference.
if ! cmp -s "$B/3/lmx.c" "$B/4/lmx.c" && cmp -s "$B/3/lmx.lmx" "$B/4/lmx.lmx" && [ "$(diff "$B/3/lmx.c" "$B/4/lmx.c" | grep -v '^[<>-]')" = 2c2 ]; then
    echo "product 2 and product 3 differ in the mark of their writer alone (line 2): one generation more" | tee -a "$OUT/verdict.txt"
    build "$B/4/lmx.c" "$B/4/lmx" "$B/4" "product 3"
    mv "$B/3" "$A/3" && mv "$B/4" "$B/3" && mkdir "$B/4" || exit 2
    translate "$B/3/lmx" "$B/4" "product 4, by product 3"
fi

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
# THE GRAPH INPUTS (27 December, Opus, by mac-opus): every kernel method that takes the graph has the hidden input `lm0_graph`. 228 has 48 such
# methods; a share of 26 December made them 959, three rows of letters fell and Mix grew by 16 %. One line of the C tells it before any row runs:
# the definitions (not the prototypes, which end with `;`) of `KernelLmx * lm0_graph` in generation 3's C, beside the same count in the C of the
# tool that stands. More than 10 over that count stops the step as the strict step does; LMX_GRAPH_INPUTS=ok lets a meant jump pass.
graph_inputs() { grep -E '^static .*KernelLmx \* lm0_graph' "$1" | grep -v ';[[:space:]]*$' | wc -l | tr -d ' '; }
if [ "$code" = 0 ]; then
    GI_N=$(graph_inputs "$B/3/lmx.c")
    if [ -n "$FROM" ]; then GI_STAND="${FROM%/*}/lmx.c"; else GI_STAND="$SEED/lmx.c"; fi
    if [ -f "$GI_STAND" ]; then
        GI_M=$(graph_inputs "$GI_STAND")
        echo "kernel methods that take the graph: $GI_N (the tool that stands: $GI_M)" | tee -a "$OUT/verdict.txt"
        if [ "$GI_N" -gt $((GI_M + 10)) ]; then
            if [ "${LMX_GRAPH_INPUTS:-}" = ok ]; then
                echo "GRAPH INPUTS JUMP allowed by LMX_GRAPH_INPUTS=ok" | tee -a "$OUT/verdict.txt"
            else
                echo "=== GRAPH INPUTS JUMP: $GI_N methods take the graph, the tool that stands has $GI_M (LMX_GRAPH_INPUTS=ok lets a meant jump pass)"
                echo "verdict=REFUSED: GRAPH INPUTS JUMP ($GI_N methods take the graph; the tool that stands has $GI_M)" >> "$OUT/verdict.txt"; exit 1
            fi
        fi
    else
        echo "kernel methods that take the graph: $GI_N (the tool that stands: no lmx.c beside it, no comparison)" | tee -a "$OUT/verdict.txt"
    fi
fi
if [ "$#" -gt 0 ] && [ "$code" = 0 ]; then
    [ "$1" = all ] && shift
    # THE TOOL OF THE TABLE (26 December, Opus): generation 3's C compiled once more by gcc -O1, without -Werror, as tools/lm3/build.sh does for the
    # runner. The generations stay TinyCC and so do the products of the cases. LMX_TOOL_CC=tcc keeps generation 3's own TinyCC binary; without gcc,
    # or where its build fails, the table keeps it too. The head of results.tsv says which binary judged.
    gcc_tool() {  # the tool built by gcc -O1 from generation 3's C, beside its lmx.build and its text; 0 where it is built
        mkdir -p "$OUT/tool-gcc" || return 1
        cp "$B/3/lmx.c" "$B/3/lmx.build" "$B/3/lmx.lmx" "$OUT/tool-gcc/" || return 1
        lmx_target "$OUT/tool-gcc/lmx.build" "$ATOMIC"
        GCC_CFLAGS=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
        ( ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$OUT/tool-gcc/compile.time" timeout 600 gcc -O1 $GCC_CFLAGS \
            -o "$OUT/tool-gcc/lmx" "$OUT/tool-gcc/lmx.c" $LIBS > "$OUT/tool-gcc/compile.out" 2>&1 )
        [ "$?" = 0 ] && [ -x "$OUT/tool-gcc/lmx" ]
    }
    # THE C BY THE SWITCHES OF ITS OWN BUILD FILE (27 December, Opus): whoever builds the tool from the seed compiles with `-Werror` of lmx.build. A `%s`
    # given a KernelLmx passed TinyCC and the build above, and would have stopped the build from the seed. Two seconds, before the table.
    strict_c() {
        SW=$(sed -n 's/^default\.switches=//p' "$B/3/lmx.build")
        gcc -fsyntax-only $SW "$B/3/lmx.c" > "$OUT/strict.out" 2>&1
    }
    if command -v gcc > /dev/null 2>&1 && ! strict_c; then
        echo "=== THE C OF GENERATION 3 IS REFUSED BY gcc WITH THE SWITCHES OF ITS OWN lmx.build:"; grep -a 'error' "$OUT/strict.out" | head -6 | cut -c1-240
        echo "verdict=REFUSED: gcc with the switches of lmx.build refuses the C" >> "$OUT/verdict.txt"; exit 1
    fi
    TOOL_ACC="$B/3/lmx"
    TOOL_NOTE="generation 3, TinyCC (binary sha256 $(sha "$B/3/lmx"))"
    if [ "${LMX_TOOL_CC:-gcc}" = tcc ]; then
        TOOL_NOTE="generation 3, TinyCC (binary sha256 $(sha "$B/3/lmx")); LMX_TOOL_CC=tcc"
    elif ! command -v gcc > /dev/null 2>&1; then
        TOOL_NOTE="generation 3, TinyCC (binary sha256 $(sha "$B/3/lmx")); no gcc on this machine"
    elif gcc_tool; then
        TOOL_ACC="$OUT/tool-gcc/lmx"
        TOOL_NOTE="gcc -O1 of the same C as generation 3 (C sha256 $(sha "$B/3/lmx.c"); binary sha256 $(sha "$OUT/tool-gcc/lmx"); gcc $(gcc -dumpversion))"
    else
        TOOL_NOTE="generation 3, TinyCC (binary sha256 $(sha "$B/3/lmx")); the gcc -O1 build failed: see tool-gcc/compile.out"
    fi
    bash "$CHECKOUT/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CHECKOUT" "$TOOL_ACC" "$OUT/acceptance" --jobs 8 $([ "${LMX_LIST:-0}" = 1 ] && echo --list) "$@" 2>&1 | cut -c1-240
    code=$?
    if [ -f "$OUT/acceptance/results.tsv" ]; then
        { echo "# tool: $TOOL_NOTE"; cat "$OUT/acceptance/results.tsv"; } > "$OUT/acceptance/results.tsv.new" && mv "$OUT/acceptance/results.tsv.new" "$OUT/acceptance/results.tsv"
    fi
fi
exit $code
