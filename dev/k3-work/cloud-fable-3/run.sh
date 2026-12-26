#!/bin/sh
# run.sh [<program.lm2> ...] : each program (all of programs/ where none is named) by the roads of the kernel; one line each on the
# standard output; <out>/answers.tsv gathers the last answer of every program:   <name> TAB <c> TAB <gc> TAB <i>
#   c   Probe\run() called from the root; the translator's C built by the pinned TinyCC
#   gc  the same C built by gcc: GCC=full the whole file at -O1 (the C of the kernel is in it, some 14 s a program); else -O0 with
#       `#pragma GCC optimize ("O1")` before the program's first method (the way of cloud-fable-1/fuzz/one.sh, some 5 s); GCC=0 no gcc
#   i   the root makes no call of Probe\run: a letter to the root's own Thread asks for it, so the interpreter runs the method
#       (the driver of dev/k3-work/astra-web/books/check.py)
# An answer is the exit of the built program, or words: `Tool <exit> <words>` (the translator refused), `TinyCC refused <words>`,
# `gcc refused <words>`, `signal <n> <words>`, `timeout`, `no answer <words>` (the letter was not answered in 20 turns). What the
# translator said beside a product it did write follows the answer after ` | Tool: `.
# Environment: TOOL (the translator, /home/mtk/k3-tool/lmx), OUT (build/cloud-fable-3/run), JOBS (4), GCC, LMX_TCC_ROOT, ATOMIC.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../.." && pwd)
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
OUT=${OUT:-$REPO/build/cloud-fable-3/run}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
TCC="$R/usr/bin/tcc -B$R/usr/lib/x86_64-linux-gnu/tcc"
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
if [ "${1:-}" != --one ]; then
    mkdir -p "$OUT" || exit 2
    [ $# -gt 0 ] || set -- "$HERE"/programs/*.lm2
    export TOOL OUT LMX_TCC_ROOT=$R ATOMIC GCC=${GCC:-1}
    printf '%s\n' "$@" | xargs -P "${JOBS:-4}" -I{} sh "$0" --one {} | sort
    # answers.tsv holds the last answer of every program that was ever run into this folder
    cat "$OUT"/*/answer 2> /dev/null | sort > "$OUT/answers.tsv"
    # and answers.tsv beside this script keeps them in git: the last answer of each program and the kernel that gave it
    # (the number from KERNEL beside the tool and the commit from COMMIT there); a program run again replaces its line
    if [ "$OUT" = "$REPO/build/cloud-fable-3/run" ]; then
        K="$(cat "$(dirname "$TOOL")/KERNEL" 2> /dev/null) $(cut -c1-10 "$(dirname "$TOOL")/COMMIT" 2> /dev/null)"
        touch "$HERE/answers.tsv"
        for f in "$@"; do n=$(basename "$f" .lm2); [ -f "$OUT/$n/answer" ] && printf '%s\t%s\n' "$(cat "$OUT/$n/answer")" "$K"; done > "$OUT/fresh.tsv"
        awk -F'\t' 'NR == FNR { fresh[$1] = $0; next } !($1 in fresh) { print } END { for (n in fresh) print fresh[n] }' "$OUT/fresh.tsv" "$HERE/answers.tsv" | sort > "$HERE/answers.tsv.new" && mv "$HERE/answers.tsv.new" "$HERE/answers.tsv"
    fi
    exit 0
fi
F=$2; N=$(basename "$F" .lm2); W=$OUT/$N
ulimit -c 0
rm -rf "$W"; mkdir -p "$W/d/examples" "$W/d/bin" "$W/l/examples" "$W/l/bin" || exit 2
words() { grep -v -e '^tool: text:' -e '^tool: exit' -e '^[[:space:]]*$' "$1" | tr -s ' \t\n' ' ' | sed "s#$W/[dl]/##g" | cut -c1-"${2:-220}" | sed 's/ $//'; }
for side in d l; do
    cp "$F" "$W/$side/examples/probe.lm2"
    # files the program includes stand in programs/<name>.d/ and go beside it
    [ -d "${F%.lm2}.d" ] && cp "${F%.lm2}.d"/* "$W/$side/examples/"
    printf 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n' > "$W/$side/recipe.lm2"
done
printf 'Probe\\run()\n' > "$W/d/program.lm2"
cat > "$W/l/program.lm2" <<'LETTER'
BookDriver:
    turns :int 0
    result :int 126
    receive:
        value :int
        put:
            BookDriver\result := value
    ---
    return: int
    start:
        BookDriver\turns += 1
        if: BookDriver\turns = 1
            me :@ Thread.ref_lmx\current()
            post:
                ask:
                    me\Probe\run()
                answer:
                    BookDriver\receive\put
        if: BookDriver\turns < 20 && BookDriver\result = 126
            sys.endturn()
        return: BookDriver\result
BookDriver\start()
LETTER
. "$REPO/tools/lmx_dev/target_row.sh"
translate() { # <side>: 0 where the product is written; else `answer` holds the refusal
    ( cd "$W/$1" && timeout 120 "$TOOL" recipe.lm2 . program.lm2 bin > tool.out 2>&1 ); rc=$?
    note=
    if [ $rc != 0 ]; then answer="Tool $rc $(words "$W/$1/tool.out")"; return 1; fi
    said=$(words "$W/$1/tool.out" 160); [ -z "$said" ] || note=" | Tool: $said"
    lmx_target "$W/$1/bin/lmx.build" "$ATOMIC"
    return 0
}
run() { # <side> <binary> <letter?>: the answer of the built program
    ( cd "$W/$1" && timeout 60 "./bin/$2" > "run-$2.out" 2>&1 < /dev/null ); rc=$?
    said=$(words "$W/$1/run-$2.out" 200)
    if [ $rc = 124 ]; then answer="timeout"
    elif [ $rc -gt 128 ] && [ $rc -lt 160 ]; then answer="$rc (the exit, or the signal $((rc - 128)))${said:+ $said}"
    elif [ "$3" = letter ] && [ $rc = 126 ]; then answer="no answer${said:+ $said}"
    else answer="$rc${said:+ $said}"; fi
    answer="$answer$note"
}
c=; gc=-; i=
if translate d; then
    if $TCC $CFLAGS -o "$W/d/bin/lmx" "$W/d/bin/lmx.c" $LIBS > "$W/d/tcc.out" 2>&1; then run d lmx direct; c=$answer
    else c="TinyCC refused $(words "$W/d/tcc.out" 160)$note"; fi
    if [ "${GCC:-1}" != 0 ]; then
        GF=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
        if [ "$GCC" = full ]; then cp "$W/d/bin/lmx.c" "$W/d/bin/lmxg.c"; LEVEL=-O1
        else awk '!done && /^ ?static .*l_lm_program__[A-Za-z0-9_]*\(.*\)$/ { print "#pragma GCC optimize (\"O1\")"; done = 1 } { print }' "$W/d/bin/lmx.c" > "$W/d/bin/lmxg.c"; LEVEL=-O0; fi
        if gcc $LEVEL $GF -o "$W/d/bin/lmxg" "$W/d/bin/lmxg.c" $LIBS > "$W/d/gcc.out" 2>&1; then
            cp "$W/d/bin/lmx.lmx" "$W/d/bin/lmxg.lmx"; run d lmxg direct; gc=$answer
        else gc="gcc refused $(grep -m1 'error' "$W/d/gcc.out" | cut -c1-160)$note"; fi
    fi
else c=$answer; [ "${GCC:-1}" = 0 ] || gc=$answer; fi
if translate l; then
    if $TCC $CFLAGS -o "$W/l/bin/lmx" "$W/l/bin/lmx.c" $LIBS > "$W/l/tcc.out" 2>&1; then run l lmx letter; i=$answer
    else i="TinyCC refused $(words "$W/l/tcc.out" 160)$note"; fi
else i=$answer; fi
printf '%s\t%s\t%s\t%s\n' "$N" "$c" "$gc" "$i" | tee "$W/answer"
