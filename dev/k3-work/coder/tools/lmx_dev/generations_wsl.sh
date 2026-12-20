#!/bin/sh
# The three generations of the self-build in ONE command (docs/spec/CORE.md:219-223 and :249-251; the plan:
# dev/k3-actors/fable/GENERATIONS-20261219.md, section 1). Every later step of the first build is proven by it: a method that moves,
# a file that leaves, a change of the walk.
#   generation 1  the Python bootstrap translates ToolEntry\run of the checkout; the pinned TinyCC builds it;
#   generation 2  generation 1 translates the kernel's own sources into C: build directory A;
#   generation 3  generation 2 translates them again, started in build directory B, whose absolute path is another one;
#   the verdict   the C of generation 2 and the C of generation 3 compared byte for byte; the hashes of the two C texts and the two
#                 binaries; the texts of the program (lmx.lmx beside each C: the bytes the tool read) compared the same way; then
#                 generation 1 is started once more and its two products compared: a difference from run to run stands apart from a
#                 difference of the generations.
# It runs INSIDE WSL Ubuntu, on a checkout with nothing uncommitted under lmx-dev/kernel-3 and lmx-dev/bootstrap:
#   wsl.exe -d Ubuntu --exec sh /mnt/c/<checkout>/tools/lmx_dev/generations_wsl.sh /mnt/c/<checkout>
# Usage (in the VM): sh tools/lmx_dev/generations_wsl.sh <the checkout> [<out folder: build/generations of the checkout>]
# Exit: 0 GENERATIONS EQUAL; 1 GENERATIONS DIFFER; 2 a step did not end as it should (what it said is printed, and kept in the out folder).
# The out folder holds a/1 (the C, the binary and the timings of generation 1), a/2 (generation 2), b/3 (generation 3), again/ (the
# second product of generation 1) and verdict.txt (the commit, the hashes, the exit, the peak and the seconds of every step).
# Four switches by the environment:
#   LMX_GENERATIONS_FROM_BINARY=<a binary of generation 1 that stands already>   the bootstrap is not run; the chain starts there
#   LMX_GENERATIONS_NO_AGAIN=1                                                   generation 1 is not started a second time
#   LMX_GENERATIONS_CHECK_TEXT=1                                                 every run of the tool reads the text of the program back from its file,
#                                                                                 reads it again as one text and says whether the root it gives is the root
#                                                                                 the tool read, cell for cell
#   LMX_GENERATIONS_BOUND=<seconds>                                             the bound of one run of the tool (1800): on 20 December a run took
#                                                                                 392 s on the Reader's tree and 651 s on the Builder's, and 900 took it on a loaded VM
# Every step is bounded in time and in address space and is measured; the free memory is printed first and the command refuses to
# start with less than 2500 MiB available (the bootstrap takes about 600 MiB).
set -u
CHECKOUT="${1:-}"
[ -d "$CHECKOUT/lmx-dev/kernel-3" ] || { echo "usage: sh tools/lmx_dev/generations_wsl.sh <the checkout> [<out folder>]" >&2; exit 2; }
case "$CHECKOUT" in /*) ;; *) CHECKOUT="$(pwd)/$CHECKOUT" ;; esac
SOURCES="$CHECKOUT/lmx-dev/kernel-3"
OUT="${2:-$CHECKOUT/build/generations}"
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
A="$OUT/a"
B="$OUT/b"

# The WSL side: the pinned TinyCC 0.9.27 (Ubuntu 22.04, LP64) and the flags of the kernel natives, as tools/lmx_dev/native_syntax.py has them
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_SHA256=fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
ATOMIC_SHA256=d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36
CFLAGS="-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
LDFLAGS="-pthread"
PYTHON="${LMX_GENERATIONS_PYTHON:-python3}"
RUN_BOUND="${LMX_GENERATIONS_BOUND:-1800}"

# the git of the VM; where the checkout stands on /mnt/c and its `.git` names a Windows path (a worktree), the git of Windows through interop
git_of() {
    if git -C "$CHECKOUT" rev-parse HEAD > /dev/null 2>&1; then git -C "$CHECKOUT" "$@"; return; fi
    if command -v git.exe > /dev/null 2>&1 && git.exe -C "$(wslpath -w "$CHECKOUT")" rev-parse HEAD > /dev/null 2>&1; then
        git.exe -C "$(wslpath -w "$CHECKOUT")" "$@"
        return
    fi
    return 1
}
# a step with its bounds: <MiB of address space> <seconds> <the file of the measures> <command…>; its exit is answered
bounded() {
    limit="$1"; seconds="$2"; measures="$3"; shift 3
    ( ulimit -v "$((limit * 1024))" && exec /usr/bin/time -f "%M %e" -o "$measures" timeout "$seconds" "$@" )
}
build() {  # build <the C> <the binary> <the folder of the measures>: TinyCC, bounded
    ( ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$3/compile.time" timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS \
        -o "$2" "$1" "$ATOMIC" $LDFLAGS > "$3/compile.out" 2>&1 )
}
# measure <the file of the measures> <what the step is> <its exit>: one line said, one line in verdict.txt. The measures are the LAST line
# of the file: /usr/bin/time writes «Command exited with non-zero status N» under them where the step did not end as 0
measure() {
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

echo "=== the generations of $CHECKOUT"
# the commit of the checkout: by its git, or — a small checkout of tools/k3_work.sh has none — the commit named in its file .k3-work
HEAD=$(git_of rev-parse HEAD 2>/dev/null || sed -n 's/^base=//p' "$CHECKOUT/.k3-work" 2>/dev/null | head -n 1)
[ -n "$HEAD" ] || HEAD=none
echo "the commit: $HEAD"
if [ -n "$(git_of status --porcelain -- lmx-dev/kernel-3 lmx-dev/bootstrap 2>/dev/null)" ]; then
    echo "the checkout has changes not committed under lmx-dev/kernel-3 or lmx-dev/bootstrap: commit them first, the verdict names a commit" >&2
    exit 2
fi
[ -f "$SOURCES/tests/tool_entry.lm2" ] && [ -f "$SOURCES/recipe.lm2" ] && [ -f "$SOURCES/tool-program.lm2" ] || {
    echo "the sources of the tool are not all there (tests/tool_entry.lm2, recipe.lm2, tool-program.lm2 under lmx-dev/kernel-3)" >&2; exit 2; }
for file in "$TCC" "$ATOMIC"; do
    [ -f "$file" ] || { echo "the pinned toolchain is not at $file" >&2; exit 2; }
done
[ "$(sha "$TCC")" = "$TCC_SHA256" ] || { echo "the pinned tcc does not have the recorded SHA-256" >&2; exit 2; }
[ "$(sha "$ATOMIC")" = "$ATOMIC_SHA256" ] || { echo "libatomic does not have the recorded SHA-256" >&2; exit 2; }
echo "--- free memory, in MiB:"
free -m | sed -n '1,3p'
available=$(free -m | awk '/^Mem:/ {print $7}')
[ "$available" -ge 2500 ] || { echo "less than 2500 MiB available ($available): start the generations when memory is free" >&2; exit 2; }
FROM="${LMX_GENERATIONS_FROM_BINARY:-}"
# with LMX_GENERATIONS_CHECK_TEXT=1 every run of the tool reads the text of the program back from its file and reads it again as one
# text, and says whether the root it gives is the root the tool read, cell for cell (a means of diagnosis of the tool: LMX_TOOL_CHECK_TEXT)
if [ "${LMX_GENERATIONS_CHECK_TEXT:-0}" = 1 ]; then
    export LMX_TOOL_CHECK_TEXT=1
fi
rm -rf "$OUT"
mkdir -p "$A/1" "$A/2" "$B/3" || exit 2
{
    echo "checkout=$CHECKOUT"
    echo "commit=$HEAD"
    echo "tcc_sha256=$TCC_SHA256"
    echo "libatomic_sha256=$ATOMIC_SHA256"
} > "$OUT/verdict.txt"

# 1. GENERATION 1: the C by the Python bootstrap, built by the pinned TinyCC (or a binary that stands already)
if [ -n "$FROM" ]; then
    [ -x "$FROM" ] || { echo "LMX_GENERATIONS_FROM_BINARY names no executable: $FROM" >&2; exit 2; }
    cp "$FROM" "$A/1/lmx" || exit 2
    echo "--- generation 1: the binary that stands already, $FROM (sha256 $(sha "$A/1/lmx"))"
    echo "step: --- generation 1: the binary that stands already, $FROM" >> "$OUT/verdict.txt"
else
    ( cd "$CHECKOUT" && bounded 2048 1800 "$A/1/translate.time" "$PYTHON" -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel \
        lmx-dev/kernel-3/tests/tool_entry.lm2 --entry 'ToolEntry\run' --data-model lp64 --target-os linux -o "$A/1/lmx.c" \
        --timings "$A/1/timings.json" > "$A/1/translate.out" 2>&1 )
    code=$?
    measure "$A/1/translate.time" "generation 1 translated by the Python bootstrap" "$code"
    [ "$code" = 0 ] && [ -f "$A/1/lmx.c" ] || { head -40 "$A/1/translate.out"; echo "verdict=REFUSED: the bootstrap did not write the C of generation 1" >> "$OUT/verdict.txt"; exit 2; }
    echo "    the C of generation 1: $(wc -l < "$A/1/lmx.c") lines, $(wc -c < "$A/1/lmx.c") bytes"
fi
build "$A/1/lmx.c" "$A/1/lmx" "$A/1"
code=$?
measure "$A/1/compile.time" "generation 1 built by TinyCC ($(grep -c warning "$A/1/compile.out" 2>/dev/null) warnings)" "$code"
[ "$code" = 0 ] || { head -20 "$A/1/compile.out"; echo "verdict=REFUSED: the C of generation 1 is not built" >> "$OUT/verdict.txt"; exit 2; }

# 2. GENERATION 2: generation 1 translates the sources with the four launch values of its entry
( cd "$A/2" && LMX_TOOL_RECIPE="$SOURCES/recipe.lm2" LMX_TOOL_SOURCES="$SOURCES" LMX_TOOL_PROGRAM="$SOURCES/tool-program.lm2" \
    LMX_TOOL_PRODUCT="$A/2" bounded 1212 "$RUN_BOUND" "$A/2/run.time" "$A/1/lmx" > "$A/2/run.out" 2> "$A/2/run.err" )
code=$?
measure "$A/2/run.time" "generation 1 on the sources: the C of generation 2" "$code"
echo "    what generation 1 said: $(wc -l < "$A/2/run.out") lines on the output, $(wc -l < "$A/2/run.err") on the error output"
head -20 "$A/2/run.out" "$A/2/run.err" | cut -c1-300
[ "$code" = 0 ] && [ -f "$A/2/lmx.c" ] || { echo "verdict=REFUSED: generation 1 wrote no C" >> "$OUT/verdict.txt"; exit 2; }
build "$A/2/lmx.c" "$A/2/lmx" "$A/2"
code=$?
measure "$A/2/compile.time" "generation 2 built by TinyCC ($(grep -c warning "$A/2/compile.out" 2>/dev/null) warnings)" "$code"
[ "$code" = 0 ] || { head -20 "$A/2/compile.out"; echo "verdict=REFUSED: the C of generation 2 is not built" >> "$OUT/verdict.txt"; exit 2; }

# 3. GENERATION 3: generation 2 translates them again, started in the other build directory with four arguments
( cd "$B" && bounded 1212 "$RUN_BOUND" "$B/3/run.time" "$A/2/lmx" "$SOURCES/recipe.lm2" "$SOURCES" "$SOURCES/tool-program.lm2" 3 > "$B/3/run.out" 2> "$B/3/run.err" )
code=$?
measure "$B/3/run.time" "generation 2 on the sources: the C of generation 3" "$code"
echo "    what generation 2 said: $(wc -l < "$B/3/run.out") lines on the output, $(wc -l < "$B/3/run.err") on the error output"
head -20 "$B/3/run.out" "$B/3/run.err" | cut -c1-300
[ "$code" = 0 ] && [ -f "$B/3/lmx.c" ] || { echo "verdict=REFUSED: generation 2 wrote no C" >> "$OUT/verdict.txt"; exit 2; }
build "$B/3/lmx.c" "$B/3/lmx" "$B/3"
code=$?
measure "$B/3/compile.time" "generation 3 built by TinyCC ($(grep -c warning "$B/3/compile.out" 2>/dev/null) warnings)" "$code"
[ "$code" = 0 ] || { head -20 "$B/3/compile.out"; echo "verdict=REFUSED: the C of generation 3 is not built" >> "$OUT/verdict.txt"; exit 2; }

# 4. THE VERDICT
C2=$(sha "$A/2/lmx.c"); C3=$(sha "$B/3/lmx.c"); B2=$(sha "$A/2/lmx"); B3=$(sha "$B/3/lmx")
{
    echo "generation2_c_sha256=$C2"
    echo "generation3_c_sha256=$C3"
    echo "generation2_binary_sha256=$B2"
    echo "generation3_binary_sha256=$B3"
} >> "$OUT/verdict.txt"
echo "--- the texts: generation 2 $(wc -l < "$A/2/lmx.c") lines, $(wc -c < "$A/2/lmx.c") bytes, sha256 $C2"
echo "               generation 3 $(wc -l < "$B/3/lmx.c") lines, $(wc -c < "$B/3/lmx.c") bytes, sha256 $C3"
echo "--- the binaries: generation 2 sha256 $B2"
echo "                  generation 3 sha256 $B3"
if cmp -s "$A/2/lmx.c" "$B/3/lmx.c"; then
    echo "=== GENERATIONS EQUAL"; echo "verdict=GENERATIONS EQUAL" >> "$OUT/verdict.txt"; code=0
else
    echo "=== GENERATIONS DIFFER"; cmp "$A/2/lmx.c" "$B/3/lmx.c" | head -2
    echo "    lines that differ: $(diff "$A/2/lmx.c" "$B/3/lmx.c" | grep -c '^[<>]')"; diff "$A/2/lmx.c" "$B/3/lmx.c" | head -12 | cut -c1-240
    echo "verdict=GENERATIONS DIFFER" >> "$OUT/verdict.txt"; code=1
fi
# THE TEXTS OF THE PROGRAM: beside each C the tool writes lmx.lmx, the bytes it read (the program is its graph and its binary;
# dev/k3-actors/fable/PROGRAM-GRAPH-20261220.md). Compared like the C texts (the lead, 20 December). A tool that writes none is a tool
# from before the program graph: said, and left out of the verdict
if [ -f "$A/2/lmx.lmx" ] || [ -f "$B/3/lmx.lmx" ]; then
    if [ -f "$A/2/lmx.lmx" ] && [ -f "$B/3/lmx.lmx" ]; then
        T2=$(sha "$A/2/lmx.lmx"); T3=$(sha "$B/3/lmx.lmx")
        echo "generation2_text_sha256=$T2" >> "$OUT/verdict.txt"
        echo "generation3_text_sha256=$T3" >> "$OUT/verdict.txt"
        echo "--- the texts of the program: generation 2 $(wc -c < "$A/2/lmx.lmx") bytes, sha256 $T2"
        echo "                            generation 3 $(wc -c < "$B/3/lmx.lmx") bytes, sha256 $T3"
        if cmp -s "$A/2/lmx.lmx" "$B/3/lmx.lmx"; then
            echo "=== THE TEXTS OF THE PROGRAM EQUAL"; echo "verdict_texts=THE TEXTS OF THE PROGRAM EQUAL" >> "$OUT/verdict.txt"
        else
            echo "=== THE TEXTS OF THE PROGRAM DIFFER"; cmp "$A/2/lmx.lmx" "$B/3/lmx.lmx" | head -2
            echo "verdict_texts=THE TEXTS OF THE PROGRAM DIFFER" >> "$OUT/verdict.txt"; code=1
        fi
    else
        echo "=== ONE OF THE TWO TEXTS OF THE PROGRAM IS NOT THERE (a/2/lmx.lmx, b/3/lmx.lmx)"
        echo "verdict_texts=ONE OF THE TWO TEXTS IS MISSING" >> "$OUT/verdict.txt"; code=2
    fi
else
    echo "--- this tool writes no text of the program beside the C (a tool from before the program graph): not compared"
    echo "verdict_texts=NONE WRITTEN" >> "$OUT/verdict.txt"
fi
# generation 1 against itself: the same binary again on the same sources (a difference here is from run to run, not of the generations)
if [ "${LMX_GENERATIONS_NO_AGAIN:-0}" = 1 ]; then
    echo "--- generation 1 is not started again (LMX_GENERATIONS_NO_AGAIN=1)"
else
    mkdir -p "$OUT/again/product"
    ( cd "$OUT/again" && LMX_TOOL_RECIPE="$SOURCES/recipe.lm2" LMX_TOOL_SOURCES="$SOURCES" LMX_TOOL_PROGRAM="$SOURCES/tool-program.lm2" \
        LMX_TOOL_PRODUCT="$OUT/again/product" bounded 1212 "$RUN_BOUND" "$OUT/again/run.time" "$A/1/lmx" > "$OUT/again/run.out" 2> "$OUT/again/run.err" )
    again=$?
    measure "$OUT/again/run.time" "generation 1 AGAIN on the sources" "$again"
    if [ "$again" = 0 ] && [ -f "$OUT/again/product/lmx.c" ]; then
        AGAIN=$(sha "$OUT/again/product/lmx.c")
        echo "generation1_again_c_sha256=$AGAIN" >> "$OUT/verdict.txt"
        if cmp -s "$A/2/lmx.c" "$OUT/again/product/lmx.c"; then
            echo "    GENERATION 1 REPEATS ITS PRODUCT ($AGAIN)"; echo "generation1_again=REPEATS ITS PRODUCT" >> "$OUT/verdict.txt"
        else
            echo "    GENERATION 1 DIFFERS FROM RUN TO RUN: sha256 $AGAIN against $C2"; echo "generation1_again=DIFFERS FROM RUN TO RUN" >> "$OUT/verdict.txt"
        fi
    fi
fi
echo "--- everything is in $OUT (verdict.txt names the commit and the hashes)"
exit $code
