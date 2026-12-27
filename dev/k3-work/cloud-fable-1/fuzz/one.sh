#!/bin/sh
# one.sh <seed> <step> <out folder> : one random program through every road; its verdict is the file <out>/<seed>/verdict (one line).
# The roads:  c   the translator's C built by TinyCC          i   the interpreter (the copy called by a letter), in that same build
#             gc  the same C built by gcc -O1                 gi  the interpreter in the gcc build
#             j   sys.translate while running, then SLJIT (fuzz/jit.lm2)
# The verdict: `<seed> SAME ...` every answer that a road gave is the expected one; `<seed> DIFF ...` some answer is another one, or a road
# stopped; `<seed> REFUSED <words>` the translator refused the program with words (exit 15, a form not written yet; exit 11, a refusal of the
# program); `<seed> NOGEN` the generator gave no program. The numbers after SAME or DIFF: calls, then for each road how many answers agree.
# The writing of a program is its seed modulo 216 (FUZZ_STYLE names another): 0 .. 35 are the writings of g_emit.lm2, 36 .. 71 are the
# same 36 with the program's file under a folder whose name is 160 letters long (the answer must not depend on the length of the path),
# and 72 .. 143, 144 .. 215 are those 72 with the names of the TYPEs and the literals spelled in the second and the third way.
# FUZZ_FAULT=<n> is the control of the tool itself: the n-th + of the program is written as - in the copy C alone, so the roads c and gc must
# differ. FUZZ_GIVEN=<path without ending> takes a program that is written already (the reduction of a find), FUZZ_ROADS names the roads to go.
# Beside the verdict the folder gets `shape` (which roads are ok and which bad, without numbers) and `diffcalls` (the calls that differ).
# Environment: FUZZ_BUILD the folder of build.sh; FUZZ_METHODS, FUZZ_CALLS the size of a program; FUZZ_KEEP=1 keeps the folder of a program
# that agreed (else only a differing one stays whole). FUZZ_GCC: 0 no gcc; full the whole product by gcc -O1 (the C of the kernel is in it,
# some 13 seconds a program); 1, the default: gcc -O0 with `#pragma GCC optimize ("O1")` put before the first method of the program in a copy
# of the C, so that the program's own methods are built at O1 and the kernel's are not (some 5 seconds).
set -u
SEED=$1; STEP=$2; OUT=$3
HERE=$(cd "$(dirname "$0")" && pwd)
# FUZZ_REPO: the root of the repository where this script is a copy that stands elsewhere (run.sh keeps a copy of it for a long run)
REPO=${FUZZ_REPO:-$(cd "$HERE/../../../.." && pwd)}
B=${FUZZ_BUILD:-$REPO/build/cloud-fable-1/fuzz}
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
# FUZZ_TCC: another TinyCC, the whole command (the road c of a newer TinyCC)
TCC=${FUZZ_TCC:-"$R/usr/bin/tcc -B$R/usr/lib/x86_64-linux-gnu/tcc"}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
D=$OUT/$SEED
STYLE=${FUZZ_STYLE:-$((SEED % 216))}
# the order rule of the generator is on; FUZZ_ORDER=1 turns it off (the seeds made before 27 December 2026 need it): the generator's avoid word gets 2048
ORDER_OFF=0
[ "${FUZZ_ORDER:-0}" = 1 ] && ORDER_OFF=2048
W=$D
[ "$(((STYLE / 36) % 2))" = 0 ] || W=$D/a_folder_whose_name_is_one_hundred_and_sixty_letters_long_so_that_the_path_of_the_program_is_much_longer_than_the_path_of_any_other_program_of_this_run_xxxxxxxxxxxx
rm -rf "$D"; mkdir -p "$W/sources/test" "$W/product" || exit 2
verdict() { printf '%s %s\n' "$SEED" "$1" > "$D/verdict"; }
if [ -n "${FUZZ_GIVEN:-}" ]; then
    # the program is given (the reduction of a find): <FUZZ_GIVEN>.lm2, .unit, .expect
    cp "$FUZZ_GIVEN.lm2" "$D/p.lm2" && cp "$FUZZ_GIVEN.unit" "$D/p.unit" && cp "$FUZZ_GIVEN.expect" "$D/p.expect" || { verdict "NOGEN the given program is not there"; exit 0; }
else
    echo "$SEED $STEP ${FUZZ_METHODS:-30} ${FUZZ_CALLS:-2} $((STYLE % 36 + 36 * (STYLE / 72))) ${FUZZ_FAULT:-0} $((${FUZZ_AVOID:-0} + ORDER_OFF)) $D/p" | "$B/gen/lmx" > "$D/gen.out" 2>&1 || { verdict "NOGEN exit $?"; exit 0; }
fi
ROADS=${FUZZ_ROADS:-c i gc gi j}
wants() { case " $ROADS " in *" $1 "*) return 0 ;; esac; return 1; }
shape() { printf '%s\n' "$1" > "$D/shape"; }
printf 'recipe:\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2"
cp "$D/p.lm2" "$W/sources/program.lm2"
told=0
# the SLJIT road alone needs no product of the tool (the reduction of a find of that road)
if [ "$ROADS" != j ]; then
    ( cd "$D" && timeout 300 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > tool.out 2>&1 ); told=$?
fi
if [ "$told" != 0 ]; then
    said=$(grep -v '^tool: ' "$D/tool.out" | grep -v '^[[:space:]]*$' | grep -v '^in ' | head -n 1 | cut -c1-160)
    case $told in
        11|15) verdict "REFUSED $told $said (writing $STYLE)" ;;
        *) verdict "DIFF the tool's exit $told: $said (writing $STYLE)" ;;
    esac
    shape "tool=$told $said"
    exit 0
fi
. "$REPO/tools/lmx_dev/target_row.sh"
[ "$ROADS" = j ] || lmx_target "$W/product/lmx.build" "$ATOMIC"
notes=""
run() { # <binary> <selector> <file>
    ( cd "$W/product" && echo "$2" | timeout 60 "$1" > "$D/$3" 2> "$D/$3.err" ); rc=$?
    [ "$rc" = 0 ] || notes="$notes $3:exit$rc"
}
# both copies answer in one run (-3). Where that run does not end with 0, each copy runs alone (-1, -2), so that a fall of one road
# is not taken for a fall of the other
both() { # <binary> <file of the copy C> <file of the copy I>
    ( cd "$W/product" && echo -3 | timeout 60 "$1" > "$D/$2" 2> "$D/$2.err" ); rc=$?
    if [ "$rc" = 0 ]; then cp "$D/$2" "$D/$3"; return; fi
    run "$1" -1 "$2"; run "$1" -2 "$3"
    # at step 1 no call depends on another. Where the interpreter stopped with words, every call is asked alone (the selector k),
    # so that the calls it does carry out are still compared
    if [ "$STEP" = 1 ] && grep -q 'a call of a post was not made: ' "$D/$3" "$D/$3.err" 2> /dev/null; then
        k=0; n=$(wc -l < "$D/p.expect"); : > "$D/$3.each"
        while [ "$k" -lt "$n" ]; do
            ( cd "$W/product" && echo "$k" | timeout 60 "$1" 2>> "$D/$3.err" ) | grep '^i ' >> "$D/$3.each"
            k=$((k + 1))
        done
        cat "$D/$3" >> "$D/$3.err"; mv "$D/$3.each" "$D/$3"
    fi
}
if wants c || wants i; then
if $TCC $CFLAGS -o "$W/product/lmx" "$W/product/lmx.c" $LIBS > "$D/tcc.out" 2>&1; then
    both ./lmx c.out i.out
else
    notes="$notes tcc:refused"
fi
fi
if [ "${FUZZ_GCC:-1}" != 0 ] && { wants gc || wants gi; }; then
    GFLAGS=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
    if [ "${FUZZ_GCC:-1}" = full ]; then
        cp "$W/product/lmx.c" "$W/product/lmxg.c"; LEVEL=-O1
    else
        # the methods of the program are the last functions of the C: the first of them is the first definition whose name begins l_lm_program__
        awk '!done && /^ ?static .*l_lm_program__[A-Za-z0-9_]*\(.*\)$/ { print "#pragma GCC optimize (\"O1\")"; done = 1 } { print }' "$W/product/lmx.c" > "$W/product/lmxg.c"; LEVEL=-O0
    fi
    if gcc $LEVEL $GFLAGS -o "$W/product/lmxg" "$W/product/lmxg.c" $LIBS > "$D/gcc.out" 2>&1; then
        cp "$W/product/lmx.lmx" "$W/product/lmxg.lmx"
        both ./lmxg gc.out gi.out
    else
        notes="$notes gcc:refused"
    fi
fi
: > "$D/j.raw"
if wants j; then
    ( cd "$B/jit" && timeout 120 ./lmx < "$D/p.unit" > "$D/j.raw" 2> "$D/j.err" ); rc=$?
    [ "$rc" = 0 ] || notes="$notes j:exit$rc"
    sed -n 's/^j [0-9]* \([0-9]*\) = \(.*\)$/j \1 \2/p' "$D/j.raw" > "$D/j.out"
fi
calls=$(wc -l < "$D/p.expect")
nocode=$(grep -c ' NOCODE ' "$D/j.raw")
skipped=$(grep -c ' SKIPPED$' "$D/j.raw")
# Opus, 27 December: a call that SLJIT built no code for (NOCODE) is counted apart (nocode=N in the verdict); the calls that have code are
# compared even when the same program has a NOCODE elsewhere. j.out holds one line per call with an answer, so a NOCODE call is not in it.
# an interpreter that stops with words (a form it does not run yet) is no difference: the words are counted
isaid=$(cat "$D/i.out" "$D/i.out.err" "$D/c.out" "$D/c.out.err" "$D/gi.out.err" 2> /dev/null | sed -n 's/^.*a call of a post was not made: //p' | head -n 1 | cut -c1-140)
line=""
form="tool=0"
bad=0
: > "$D/diffcalls"
for road in c i gc gi j; do
    wants "$road" && [ -f "$D/$road.out" ] || { line="$line $road=-"; continue; }
    letter=$road; case $road in gc) letter=c ;; gi) letter=i ;; esac
    same=$(awk -v L="$letter" -v F="$D/diffcalls" 'NR == FNR { want[$1] = $2; next } $1 == L && ($2 in want) { n++; if ($3 == want[$2]) s++; else print $2 >> F } END { printf "%d %d", s + 0, n + 0 }' "$D/p.expect" "$D/$road.out")
    s=${same% *}; n=${same#* }
    line="$line $road=$s/$n"
    this=ok
    [ "$s" = "$n" ] || this=bad
    # a road that answers must answer every call (the SLJIT road may leave calls out: it says NOCODE for them)
    [ "$road" = j ] || [ "$n" = "$calls" ] || this=bad
    # the interpreter said in words why it stopped, and gave no wrong answer: that is a refusal, counted by its words
    case $road in i|gi) if [ -n "$isaid" ] && [ "$s" = "$n" ]; then this=refused; fi ;; esac
    [ "$this" = bad ] && bad=1
    form="$form $road=$this"
done
# a known fault of the pinned TinyCC (known_tcc.sed): where the road c alone gave wrong answers, the same C in a spelling that this TinyCC
# builds right is built once more; with every answer of the copy C right then, the program shows the known fault and nothing else
known=""
case " $form " in *" c=bad "*)
    if [ -f "$HERE/known_tcc.sed" ] && [ -f "$W/product/lmx.c" ] && [ -z "${FUZZ_TCC:-}" ]; then
        sed -f "$HERE/known_tcc.sed" "$W/product/lmx.c" > "$W/product/lmxk.c"
        if ! cmp -s "$W/product/lmx.c" "$W/product/lmxk.c" && cp "$W/product/lmx.lmx" "$W/product/lmxk.lmx" && $TCC $CFLAGS -o "$W/product/lmxk" "$W/product/lmxk.c" $LIBS > "$D/tcck.out" 2>&1; then
            ( cd "$W/product" && echo -1 | timeout 60 ./lmxk > "$D/ck.out" 2> "$D/ck.out.err" )
            same=$(awk 'NR == FNR { want[$1] = $2; next } $1 == "c" && ($2 in want) { n++; if ($3 == want[$2]) s++ } END { printf "%d %d", s + 0, n + 0 }' "$D/p.expect" "$D/ck.out")
            if [ "${same% *}" = "$calls" ] && [ "${same#* }" = "$calls" ]; then
                known=tinycc
                form=$(printf '%s' " $form " | sed 's/ c=bad / c=known /; s/^ //; s/ $//')
                bad=0
                case " $form " in *=bad*) bad=1 ;; esac
            fi
        fi
        rm -f "$W/product/lmxk.c" "$W/product/lmxk" "$W/product/lmxk.lmx"
    fi ;;
esac
if [ -n "$isaid" ]; then notes=$(printf '%s' "$notes" | sed 's/ g\{0,1\}[ci]\.out:exit3//g'); fi
# the words of a refusal belong to the shape: the reduction keeps the same refusal, not any refusal
shape "$form$notes${isaid:+ irefused=$isaid}"
refused=$(sed -n 's/^j [0-9]* - REFUSED //p' "$D/j.raw" | head -n 1 | cut -c1-120)
[ -z "$notes" ] || bad=1
if [ "$bad" = 0 ]; then
    verdict "SAME calls=$calls$line nocode=$nocode skipped=$skipped writing=$STYLE${known:+ known=$known}${refused:+ jrefused=$refused}${isaid:+ irefused=$isaid}"
    if [ "${FUZZ_KEEP:-0}" = 0 ] && [ -z "${FUZZ_GIVEN:-}" ]; then
        mv "$D/verdict" "$OUT/$SEED.verdict" && rm -rf "$D" && mkdir -p "$D" && mv "$OUT/$SEED.verdict" "$D/verdict"
    fi
else
    verdict "DIFF calls=$calls$line nocode=$nocode skipped=$skipped writing=$STYLE$notes${refused:+ jrefused=$refused}${isaid:+ irefused=$isaid}"
    rm -f "$W/product/lmx.c" "$W/product/lmxg.c" "$W/product/lmx" "$W/product/lmxg" "$W/product/lmxg.lmx" "$W/product/lmx.lmx"
fi
exit 0
