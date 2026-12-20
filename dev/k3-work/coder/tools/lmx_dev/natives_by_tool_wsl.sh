#!/bin/sh
# Proof 5 (dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md, sections 3 and 4, row 7; the lead, 20 December): every native that stays is
# translated by GENERATION 2 — the tool — with the exit it has from the bootstrap. The tool is the producer; this driver stands outside
# lmx-dev/bootstrap.
# For each case: a generated folder with the kernel of the tree, the test as a component of its own, the recipe and a PROGRAM FILE OF ONE ROOT
# LINE (the entry of the case as the acceptance driver names it, lmx-dev/bootstrap/check_kernel_draft.py); the tool is started there with four
# arguments and what it said is kept whole; where it wrote a C, the pinned TinyCC builds it and it runs from the root of the checkout; the exit
# and the output are kept. The list of the forms the tool refuses is written apart, every line once with its count: the first list of refused
# forms is worth more than the completeness of the cases (the lead).
# It runs INSIDE WSL Ubuntu.
# Usage: sh natives_by_tool_wsl.sh <the checkout in the VM> <the binary of the tool (generation 2) in the VM> <an out folder under /tmp/k3-coder-*>
#            [<case> …]        a case as the acceptance driver names it (mail, executor, callback …), or <file.lm2>:<the entry>
# Without cases: the natives that stay — mail, executor, executor_mail, thread, running, callback, collect_current, ownership, thread_leave,
# running_message, child.
# Exit: 0 where every case gave a C that was built and ran with exit 0; 1 otherwise. Nothing of the bootstrap is run here: the exit a case has
# from the bootstrap is the one the acceptance driver has recorded for it; this driver prints what the tool's own native answers.
set -u
CHECKOUT="${1:-}"
TOOL="${2:-}"
OUT="${3:-}"
shift 3 2> /dev/null || { echo "usage: sh natives_by_tool_wsl.sh <the checkout> <the binary of the tool> <an out folder under /tmp/k3-coder-*> [<case> …]" >&2; exit 2; }
case "$OUT" in
    /tmp/k3-coder-*) ;;
    *) echo "the out folder is to stand under /tmp/k3-coder-*: $OUT" >&2; exit 2 ;;
esac
[ -x "$TOOL" ] || { echo "no executable: $TOOL" >&2; exit 2; }
SOURCES="$CHECKOUT/lmx-dev/kernel-3"
[ -d "$SOURCES/kernel" ] && [ -d "$SOURCES/tests" ] || { echo "no lmx-dev/kernel-3 under $CHECKOUT" >&2; exit 2; }
if [ -e "$OUT" ]; then
    echo "the out folder is there already: $OUT (take it away by hand first)" >&2
    exit 2
fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
CFLAGS="-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"

# the entries of the acceptance driver for the natives that stay. printf, never echo: the echo of sh reads a backslash as an escape
# (`\r` of `MailCheck\run` became a carriage return, and nine of the eleven cases were "not found" on the first run)
entry_of() {
    case "$1" in
        mail) printf '%s\n' 'MailCheck\run' ;;
        executor) printf '%s\n' 'ExecutorCheck\R0' ;;
        executor_mail) printf '%s\n' 'ExecutorMailCheck\run' ;;
        thread) printf '%s\n' 'ThreadCheck\run' ;;
        running) printf '%s\n' 'RunningCheck\run' ;;
        callback) printf '%s\n' 'CallbackCheck\check\run' ;;
        collect_current) printf '%s\n' 'CollectCurrentCheck\run' ;;
        ownership) printf '%s\n' 'OwnershipCheck\run' ;;
        thread_leave) printf '%s\n' 'ThreadLeaveCheck\run' ;;
        running_message) printf '%s\n' 'RunningMessageCheck\run' ;;
        child) printf '%s\n' 'ChildCheck\run' ;;
        *) printf '\n' ;;
    esac
}

if [ "$#" = 0 ]; then
    set -- mail executor executor_mail thread running callback collect_current ownership thread_leave running_message child
fi
mkdir -p "$OUT/kernel" || exit 2
cp "$SOURCES"/kernel/*.lm2 "$OUT/kernel/" || exit 2
echo "=== the natives by the tool: $TOOL ($(sha256sum "$TOOL" | cut -c1-16)…); the sources: $SOURCES ($(ls "$OUT/kernel" | wc -l) files of the kernel); $# cases"
printf '%-18s | %s\n' "case" "the tool | the C | TinyCC | the run"
whole=0
for case in "$@"; do
    name=$(printf '%s\n' "$case" | tr ':\\' '__')
    if [ "${case#*:*}" != "$case" ]; then
        file=${case%%:*}
        entry=${case#*:}
    else
        entry=$(entry_of "$case")
        file=''
        if [ -n "$entry" ]; then
            group=${entry%%\\*}
            for candidate in "$SOURCES"/tests/*.lm2; do
                if grep -q "^$group:" "$candidate"; then
                    file=$(basename "$candidate")
                    break
                fi
            done
        fi
    fi
    if [ -z "$entry" ] || [ -z "$file" ] || [ ! -f "$SOURCES/tests/$file" ]; then
        printf '%-18s | no such case for the driver (no entry, or no file of tests/ holds the group)\n' "$case"
        continue
    fi
    folder="$OUT/$name"
    mkdir -p "$folder/sources/kernel" "$folder/sources/test" "$folder/product" || exit 2
    cp "$OUT/kernel/"*.lm2 "$folder/sources/kernel/" || exit 2
    cp "$SOURCES/tests/$file" "$folder/sources/test/$file" || exit 2
    printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$folder/sources/recipe.lm2"
    printf '%s()\n' "$entry" > "$folder/sources/program.lm2"
    ( cd "$folder" && ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$folder/tool.time" timeout 900 "$TOOL" \
        "$folder/sources/recipe.lm2" "$folder/sources" "$folder/sources/program.lm2" "$folder/product" > "$folder/tool.out" 2> "$folder/tool.err" )
    code=$?
    said=$(cat "$folder/tool.out" "$folder/tool.err" 2> /dev/null | wc -l)
    if [ -f "$folder/product/lmx.c" ]; then
        lines=$(wc -l < "$folder/product/lmx.c")
        # the native is built BESIDE the C, under the name of the product: the program that names a graph place finds the text of the
        # program there, `<its own name>.lmx` (kernel/stub.lm2; dev/k3-actors/fable/PROGRAM-GRAPH-20261220.md)
        ( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$folder/product/lmx" "$folder/product/lmx.c" "$ATOMIC" -pthread \
            > "$folder/compile.out" 2>&1 )
        compiled=$?
        if [ "$compiled" = 0 ]; then
            ( cd "$CHECKOUT" && ulimit -v $((1212 * 1024)) && exec timeout 120 "$folder/product/lmx" > "$folder/run.out" 2> "$folder/run.err" )
            ran=$?
            [ "$ran" = 0 ] && [ "$code" = 0 ] && whole=$((whole + 1))
            run_text="exit $ran; $(wc -l < "$folder/run.out") lines of output, $(wc -l < "$folder/run.err") of error output"
            # THE REFUSAL OF A CHANGED TEXT (PROGRAM-GRAPH-20261220.md, section 3): a copy of the program and of its text with ONE byte
            # changed must not start — a program that names no graph place reads no text and starts as before
            if [ -f "$folder/product/lmx.lmx" ]; then
                mkdir -p "$folder/changed"
                cp "$folder/product/lmx" "$folder/product/lmx.lmx" "$folder/changed/" || exit 2
                printf 'X' | dd of="$folder/changed/lmx.lmx" bs=1 seek=0 conv=notrunc status=none 2> /dev/null
                ( cd "$CHECKOUT" && ulimit -v $((1212 * 1024)) && exec timeout 120 "$folder/changed/lmx" > "$folder/changed/run.out" 2> "$folder/changed/run.err" )
                changed=$?
                run_text="$run_text; its text with one byte changed: exit $changed"
                if [ "$changed" != 0 ] && [ -s "$folder/changed/run.err" ]
                    then run_text="$run_text ($(head -1 "$folder/changed/run.err" | cut -c1-110))"
                fi
            fi
        else
            run_text="not run: the compile said $(head -1 "$folder/compile.out" | cut -c1-160)"
        fi
    else
        lines="no C"
        compiled="-"
        run_text="not run"
    fi
    printf '%-18s | exit %s, %s said | %s | %s | %s\n' "$case" "$code" "$said" "$lines" "$compiled" "$run_text"
    head -6 "$folder/tool.out" "$folder/tool.err" 2> /dev/null | grep -v "^==>$" | cut -c1-400 | sed 's/^/      /'
done
# the list of the refused forms: every line the tool said over all the cases, once, with its count
cat "$OUT"/*/tool.out 2> /dev/null | sort | uniq -c | sort -rn > "$OUT/said.txt"
echo "--- what the tool said over all the cases, every line once with its count: $OUT/said.txt ($(wc -l < "$OUT/said.txt") lines); the first 40:"
head -40 "$OUT/said.txt" | cut -c1-400
echo "=== $whole of the cases gave a C that was built and ran with exit 0, with the tool silent"
[ "$whole" = "$#" ] && [ "$whole" != 0 ]
