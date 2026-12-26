#!/bin/sh
# run.sh <tasks.tsv> [<case id> ...] : each case by the three roads of the kernel, one line each on the standard output and in
# <out>/answers.tsv:   <case> TAB <tcc> TAB <gcc> TAB <interpreter>
# tasks.tsv: <case id> TAB <wrapper .lm2, from this folder> TAB <example files, from docs/spec, separated by spaces>
#   A case is the example files (copied unchanged), the declarations of LMX_Fn_Receivers they name (libclose.awk) and a wrapper.
#   The wrapper declares `ZProbe:` with `run` returning 0 when the answer is the recorded one.
#   tcc, gcc    the root calls ZProbe\run(); the translator's C is built by TinyCC 0.9.27 and by gcc -O1
#   interpreter the root asks its own Thread by a letter for ZProbe\run(), so the kernel's interpreter runs it
# An answer is the exit of the built program, or words: `Tool <exit>: <the translator's words>`, `TinyCC: <words>`, `gcc: <words>`,
# `signal <n>`, `timeout`, `no answer: <words>`. Environment: TOOL (the translator), OUT, JOBS (4), LMX_TCC_ROOT, ATOMIC, GCC (0: none).
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../.." && pwd)
SPEC=$REPO/docs/spec
LIB=$SPEC/patterns/LMX_Fn_Receivers/src
TOOL=${TOOL:?the translator built from seed/linux}
OUT=${OUT:-$REPO/build/cloud-sonnet-2/run}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
TCC="$R/usr/bin/tcc -B$R/usr/lib/x86_64-linux-gnu/tcc"
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
export TOOL OUT LMX_TCC_ROOT=$R ATOMIC GCC=${GCC:-1}
if [ "${1:-}" != --one ]; then
    TASKS=$1; shift
    mkdir -p "$OUT" || exit 2
    if [ $# -gt 0 ]; then ids=$*; else ids=$(grep -v '^#' "$TASKS" | cut -f1); fi
    for id in $ids; do printf '%s\n' "$id"; done | xargs -P "${JOBS:-4}" -I{} sh "$0" --one "$TASKS" {}
    for id in $ids; do cat "$OUT/$id/answer" 2>/dev/null; done > "$OUT/answers.tsv"
    cat "$OUT/answers.tsv"
    exit 0
fi
TASKS=$2; N=$3; W=$OUT/$N
line=$(awk -F '\t' -v id="$N" '$1 == id' "$TASKS" | head -1)
[ -n "$line" ] || { echo "no case $N in $TASKS" >&2; exit 2; }
WRAP=$(printf '%s' "$line" | cut -f2); FILES=$(printf '%s' "$line" | cut -f3)
ulimit -c 0
rm -rf "$W"; mkdir -p "$W/d/examples" "$W/d/bin" "$W/l/examples" "$W/l/bin" || exit 2
k=0; seeds=
for f in $FILES; do
    k=$((k + 1))
    cp "$SPEC/$f" "$W/d/examples/zex$k.lm2" || exit 2
    # fixes.tsv: the calls of a page that the book does not allow, rewritten in the copy, never in the page
    if [ -f "$HERE/fixes.tsv" ]; then
        awk -F '\t' -v f="$f" 'FILENAME == ARGV[1] { if ($1 == f) { old[++n] = $2; new[n] = $3 }; next }
            { for (i = 1; i <= n; i++) { at = index($0, old[i]); if (at) $0 = substr($0, 1, at - 1) new[i] substr($0, at + length(old[i])) }; print }' \
            "$HERE/fixes.tsv" "$SPEC/$f" > "$W/d/examples/zex$k.lm2" || exit 2
    fi
    seeds="$seeds $W/d/examples/zex$k.lm2"
done
# `walk:` is no file: the wrapper takes the address of every method of the case (walkwrap.awk); such a case is only translated and built
if [ "$WRAP" = walk: ]; then
    awk -f "$HERE/walkwrap.awk" $seeds > "$W/d/examples/zcheck.lm2" || exit 2
    export GCC=0
else
    cp "$HERE/$WRAP" "$W/d/examples/zcheck.lm2" || exit 2
fi
# the library's own sources, without the files that only publish names
libs=$(ls "$LIB"/*.lmx | grep -v -e '/public' -e '/operator_registration')
awk -f "$HERE/libclose.awk" -v seeds="$seeds $W/d/examples/zcheck.lm2" $libs > "$W/zlib.lm2" || exit 2
[ -s "$W/zlib.lm2" ] && cp "$W/zlib.lm2" "$W/d/examples/zlib.lm2"
cp "$W/d/examples/"*.lm2 "$W/l/examples/" || exit 2
for side in d l; do printf 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n' > "$W/$side/recipe.lm2"; done
printf 'ZProbe\\run()\n' > "$W/d/program.lm2"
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
                    me\ZProbe\run()
                answer:
                    BookDriver\receive\put
        if: BookDriver\turns < 20 && BookDriver\result = 126
            sys.endturn()
        return: BookDriver\result
BookDriver\start()
LETTER
. "$REPO/tools/lmx_dev/target_row.sh"
# the words of a refusal without the lines that only say which walk ran
words() { grep -v -e '^warning: ' -e '^tool: text:' -e '^tool: exit' -e '^every method is walked' -e '^the graph has no text' -e '^the program is the tool' -e '^L1Unit prints' -e '^[[:space:]]*$' "$1" | tr -s ' \t\n' ' ' | sed "s#$W/[dl]/##g" | cut -c1-"${2:-300}" | sed 's/ $//'; }
translate() { # <side>: a failure of the called method that ZProbe\run does not catch gets its handler there, and the side is translated again
    tries=0
    while :; do
        rm -rf "$W/$1/bin"; mkdir -p "$W/$1/bin"
        ( cd "$W/$1" && timeout 300 "$TOOL" recipe.lm2 . program.lm2 bin > tool.out 2>&1 ); rc=$?
        more=$(awk '/throws of the caller / { n = $NF; getline; if ($0 == "in ZProbe\\run") print n }' "$W/$1/tool.out" | sort -u)
        new=
        for n in $more; do grep -q "^            $n:\$" "$W/$1/examples/zcheck.lm2" || new="$new $n"; done
        [ -n "$new" ] && [ $tries -lt 8 ] || break
        tries=$((tries + 1))
        grep -q '^        catch:$' "$W/$1/examples/zcheck.lm2" || printf '        catch:\n            carried :@\n' >> "$W/$1/examples/zcheck.lm2"
        for n in $new; do
            code=$((100 + $(grep -c '^            [A-Za-z_]*:$' "$W/$1/examples/zcheck.lm2")))
            printf '            %s:\n                return: %s\n' "$n" "$code" >> "$W/$1/examples/zcheck.lm2"
        done
    done
    note=
    if [ $rc != 0 ]; then answer="Tool $rc: $(words "$W/$1/tool.out")"; return 1; fi
    said=$(words "$W/$1/tool.out" 200); [ -z "$said" ] || note=" | Tool: $said"
    lmx_target "$W/$1/bin/lmx.build" "$ATOMIC"
}
# refusals <tool.out> : one line per refusal, `<words> TAB <method> TAB <whose method: example, library, wrapper, ->`
refusals() {
    grep -v -e '^warning: ' -e '^tool: ' -e '^every method is walked' -e '^the graph has no text' -e '^the program is the tool' -e '^L1Unit prints' -e '^[[:space:]]*$' "$1" |
    awk -v ex="$(cat "$W"/d/examples/zex*.lm2 | sed -n 's/^\([A-Za-z_][A-Za-z0-9_]*\)[ \t]*:.*/\1/p' | tr '\n' ' ')" \
        -v lib="$(sed -n 's/^\([A-Za-z_][A-Za-z0-9_]*\)[ \t]*:.*/\1/p' "$W/zlib.lm2" | tr '\n' ' ')" '
        BEGIN { split(ex, a, " "); for (i in a) E[a[i]] = 1; split(lib, b, " "); for (i in b) L[b[i]] = 1 }
        function flush(   m, who) {
            if (msg == "") return
            m = where; sub(/[\\.].*$/, "", m)
            who = (m == "ZProbe") ? "-" : (m in E) ? "example" : (m in L) ? "library" : "-"
            if (!(msg ~ /throws of the caller/ && m == "ZProbe")) print msg "\t" where "\t" who
            msg = ""; where = ""
        }
        /^in the / { where = "-"; flush(); next }
        /^in / { where = substr($0, 4); flush(); next }
        /^at / { next }
        { flush(); msg = $0 }
        END { flush() }' | sort -u
}
run() { # <side> <binary> <letter?>
    ( cd "$W/$1" && timeout 60 "./bin/$2" > "run-$2.out" 2>&1 < /dev/null ); rc=$?
    said=$(words "$W/$1/run-$2.out" 250)
    if [ $rc = 124 ]; then answer=timeout
    elif [ $rc -gt 128 ] && [ $rc -lt 160 ]; then answer="signal $((rc - 128))${said:+: $said}"
    elif [ "$3" = letter ] && [ $rc = 126 ]; then answer="no answer${said:+: $said}"
    else answer="$rc${said:+: $said}"; fi
    answer="$answer$note"
}
c=; g=-; i=
if translate d; then
    if $TCC $CFLAGS -o "$W/d/bin/lmx" "$W/d/bin/lmx.c" $LIBS > "$W/d/tcc.out" 2>&1; then run d lmx direct; c=$answer
    else c="TinyCC: $(words "$W/d/tcc.out" 200)$note"; fi
    if [ "$GCC" != 0 ]; then
        GF=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
        if gcc -O1 $GF -o "$W/d/bin/lmxg" "$W/d/bin/lmx.c" $LIBS > "$W/d/gcc.out" 2>&1; then
            cp "$W/d/bin/lmx.lmx" "$W/d/bin/lmxg.lmx"; run d lmxg direct; g=$answer
        else g="gcc: $(grep -m1 'error' "$W/d/gcc.out" | cut -c1-200)$note"; fi
    fi
else c=$answer; [ "$GCC" = 0 ] || g=$answer; fi
refusals "$W/d/tool.out" > "$W/refusals.tsv"
# the interpreter road asks with the same handlers the translator road was given
cp "$W/d/examples/zcheck.lm2" "$W/l/examples/zcheck.lm2"
if [ "$WRAP" = walk: ]; then i=-; elif translate l; then
    if $TCC $CFLAGS -o "$W/l/bin/lmx" "$W/l/bin/lmx.c" $LIBS > "$W/l/tcc.out" 2>&1; then run l lmx letter; i=$answer
    else i="TinyCC: $(words "$W/l/tcc.out" 200)$note"; fi
else i=$answer; fi
printf '%s\t%s\t%s\t%s\n' "$N" "$c" "$g" "$i" > "$W/answer"
rm -rf "$W/d/bin" "$W/l/bin"
