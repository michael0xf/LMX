#!/bin/bash
# tools/lmx_dev/acceptance_by_tool_wsl.sh — the acceptance of the kernel by the tool (proof 5 of dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md;
# the lead, 21 December: «the acceptance by the tool is proof 5's measure and must outlive the bootstrap»).
#
# Every case of tools/lmx_dev/acceptance_cases.tsv (the 72 programs of the draft's acceptance, one line each: the case, the file of tests/ that
# holds its entry, the entry, the exit the native must end with) is translated by the TOOL, the binary of generation 2, built by the pinned TinyCC
# and run, and the exit is compared with the table. A case that the tool refuses is told with the first line it said; nothing is skipped silently.
# It runs INSIDE WSL Ubuntu.
#
# For each case a folder holds the kernel of the checkout, the test files that the case needs (the file of its entry and, transitively, every file of
# tests/ that defines a module that a file already taken names with `Module\`: a case is the whole closure of its test modules, as the draft's
# acceptance took it), the recipe `components: kernel test`, and the program file of one root line, `Entry()`. The tool is run with the four
# arguments of its start; the native is built beside the C under the name of the product, so that the text of the program beside it (`<name>.lmx`,
# written by the tool) is found by its start (kernel/stub.lm2).
#
# Usage: bash acceptance_by_tool_wsl.sh <the checkout in the VM> <the binary of the tool (generation 2) in the VM> <an out folder /tmp/k3-coder-…>
#            [--jobs N] [--table FILE] [--env-launch] [<case> …]
#        Without cases: every line of the table. --jobs N runs N cases at once (default 8; one tool run holds about 200 MiB, and none starts while less than 1200 MiB are free).
#        --env-launch: the tool is a generation 1 (built by the Python bootstrap), which takes the four launch values from LMX_TOOL_* and not from its arguments.
# Output: one line for each case — `case | PASS`, `case | FAIL exit N, expected M`, `case | TCC <first line>`, `case | REFUSED <first line the tool said>`,
#        `case | N/A <why>` — then the refusals counted by their first line, then one summary. Files: OUT/results.tsv (the lines), OUT/<case>/ (every
#        output of the case).
#        LMX_KEEP=0 in the environment: a green case keeps its verdict, its outputs and one line of its class (product/lmx.c holds only the line that says
#        kernel_end — a whole start — or nothing, a start by its own text); its product, sources and built files go as soon as it is judged. A red case
#        keeps everything. For a table whose folder is only read for its sum (a whole table kept in full is some 8 GB).
# Exit: 0 where every case that can run PASSED (N/A cases are counted apart); 1 otherwise; 2 a wrong call.
# PREPARE (26 December, Opus): the cases are prepared by the prepare program of tools/lm3/case, built once per table by this tool (TinyCC).
#        LMX_CASE_PREPARE=old keeps prepare_case.sh, and so does a table whose build fails. The first line of results.tsv says which way it was.
# the count of the jobs below (jobs -rp) is bash's: under sh it is always 0, and every case of the table would start at once (23 December: it took the whole machine down)
# LIST ROAD (LMX_CASE_START=list, 26 December 2026, Opus): every case is prepared first; then ONE start of the tool translates them all with
# JOBS places (its launch values: the list of the prepared cases, the seconds of a case, the places); the build and the run of each case go on
# as its line appears in road.stream (`case NAME exit N S.HH`). The exit of the line is the translation exit that the one-by-one road gives.
[ -n "${BASH_VERSION:-}" ] || exec bash "$0" "$@"
set -u
CHECKOUT="${1:-}"
TOOL="${2:-}"
OUT="${3:-}"
JOBS=8
TABLE=""
CASES=""
ENVLAUNCH=0
if [ "$#" -lt 3 ]; then
    echo "usage: sh acceptance_by_tool_wsl.sh <the checkout> <the binary of the tool> <an out folder under /tmp/k3-coder-*> [--jobs N] [--table FILE] [<case> …]" >&2
    exit 2
fi
shift 3
while [ "$#" -gt 0 ]; do
    case "$1" in
        --jobs) JOBS="$2"; shift 2 ;;
        --table) TABLE="$2"; shift 2 ;;
        --env-launch) ENVLAUNCH=1; shift ;;
        *) CASES="$CASES $1"; shift ;;
    esac
done
case "$OUT" in
    /tmp/k3-coder-*) ;;
    *) echo "the out folder is to stand under /tmp/k3-coder-*: $OUT" >&2; exit 2 ;;
esac
[ -x "$TOOL" ] || { echo "no executable: $TOOL" >&2; exit 2; }
SOURCES="$CHECKOUT/lmx-dev/kernel-3"
# the folder of the libraries, for a case that names C files of them (`sources:`): the caller's, never a recipe's
export LMX_LIBRARIES="${LMX_LIBRARIES:-$CHECKOUT/third_party/lmx_c99_compact/vendor}"
# A checkout that holds only src/ (a clean clone: src/kernel/<component>/, src/tool/, src/tests/): the tests name their files under
# lmx-dev/kernel-3/, so the run makes that view of src/ in its out folder, below, and runs in it
LAID=
if [ ! -d "$SOURCES/kernel" ] && [ -d "$CHECKOUT/src/kernel" ]; then
    LAID="$CHECKOUT/src"
    [ -d "$LAID/tests" ] || { echo "no tests under $LAID" >&2; exit 2; }
else
    [ -d "$SOURCES/kernel" ] && [ -d "$SOURCES/tests" ] || { echo "no lmx-dev/kernel-3 and no src/ under $CHECKOUT" >&2; exit 2; }
fi
HERE=$(cd "$(dirname "$0")" && pwd)
[ -n "$TABLE" ] || TABLE="$HERE/acceptance_cases.tsv"
[ -f "$TABLE" ] || { echo "no table of cases: $TABLE" >&2; exit 2; }
if [ -e "$OUT" ]; then
    echo "the out folder is there already: $OUT (take it away by hand first)" >&2
    exit 2
fi
mkdir -p "$OUT" || exit 2
if [ -n "$LAID" ]; then
    view="$OUT/view"
    mkdir -p "$view/lmx-dev/kernel-3/kernel" || exit 2
    cp "$LAID"/kernel/*/*.lm2 "$view/lmx-dev/kernel-3/kernel/" || exit 2
    cp -r "$LAID/tests" "$view/lmx-dev/kernel-3/tests" || exit 2
    # the modules of the tool stand in the program file of src/tool; a test that names one takes them, without the root lines
    grep -v '^[A-Za-z_][A-Za-z0-9_\\]*(' "$LAID/tool/tool-program.lm2" > "$view/lmx-dev/kernel-3/kernel/tool_modules.lm2" || exit 2
    if [ -d "$CHECKOUT/tests" ]; then ln -s "$(cd "$CHECKOUT/tests" && pwd)" "$view/tests" || exit 2; fi
    if [ -d "$CHECKOUT/third_party" ]; then ln -s "$(cd "$CHECKOUT/third_party" && pwd)" "$view/third_party" || exit 2; fi
    CHECKOUT=$view
    SOURCES="$view/lmx-dev/kernel-3"
fi
export CHECKOUT TOOL OUT SOURCES TABLE ENVLAUNCH
PREPARE=$HERE/prepare_case.sh
[ -f "$PREPARE" ] || { echo "prepare_case.sh is not beside this script" >&2; exit 2; }
export PREPARE
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
# THE PREPARE PROGRAM OF THE TABLE (26 December, Opus): tools/lm3/case is built ONCE per table by this tool (the tool translates the program's
# text; TinyCC compiles it: build.sh in program mode with CC=tcc), and every case is prepared by it through prepare_case_new.sh. The old way,
# prepare_case.sh with case_closure.py, stays for a table whose build fails and for LMX_CASE_PREPARE=old. A refusal of a case is the old way's
# words and code in both. The head of results.tsv says which way prepared the table.
PREP=old
PREP_NEW=${LMX_PREPARE_SRC:-$HERE/../lm3/case}/prepare_case_new.sh
PREP_PROG=$OUT/prepare/prepare-program
PREP_NOTE="old prepare_case.sh (LMX_CASE_PREPARE=old)"
if [ "${LMX_CASE_PREPARE:-}" != old ]; then
    PREP_NOTE="old prepare_case.sh (no prepare program beside tools/lmx_dev: $PREP_NEW)"
    if [ -f "$PREP_NEW" ] && [ -f "${PREP_NEW%/*}/prepare.lm2" ] && [ -f "${PREP_NEW%/*}/../build.sh" ]; then
        mkdir -p "$OUT/prepare" || exit 2
        pb0=$(date +%s)
        LM3_SOURCES="$CHECKOUT" LM3_PROGRAM="${PREP_NEW%/*}/prepare.lm2" LM3_ENTRY='Prepare\run' CC=tcc TCC="$TCC" TCC_LIBDIR="$TCC_LIBDIR" \
            sh "${PREP_NEW%/*}/../build.sh" "$TOOL" "$PREP_PROG" > "$OUT/prepare/build.log" 2>&1
        pbrc=$?
        pb1=$(date +%s)
        if [ "$pbrc" = 0 ] && [ -x "$PREP_PROG" ]; then
            PREP=program
            PREP_NOTE="program $(sha256sum "$PREP_PROG" | cut -c1-16) (TinyCC; built from tools/lm3/case by the tool $(sha256sum "$TOOL" | cut -c1-16) in $((pb1 - pb0)) s; the refusals are the old way's)"
        else
            PREP_NOTE="old prepare_case.sh (the prepare program did not build, exit $pbrc: $(grep -m1 . "$OUT/prepare/build.log" | cut -c1-120))"
        fi
    fi
fi
export PREP PREP_NEW PREP_PROG PREP_NOTE
echo "=== prepare: $PREP_NOTE"
# the switches and libraries: the lmx.build beside the tool, of the product that built it
. "$HERE/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
export CFLAGS LIBS LMX_CSOURCES HERE
# the headers and C that a case includes come from its packages only (a row whose note begins `packages: NAME;`): their rows are written
# by prepare_case.sh and added to the flags of the compile by packages_apply (packages.sh), after lmx_target
export CFLAGS LIBS

# one case: arguments name file entry expected note
cat > "$OUT/one.sh" <<'SH'
#!/bin/sh
name="$1"; file="$2"; entry="$3"; expected="$4"
. "$HERE/packages.sh" || exit 2
# a row whose note begins `packages: NAME;` builds the case with those packages (prepare_case.sh)
LMX_CASE_PACKAGES=
case "${5:-}" in "packages: "*";"*) LMX_CASE_PACKAGES=${5#packages: }; LMX_CASE_PACKAGES=${LMX_CASE_PACKAGES%%;*} ;; esac
export LMX_CASE_PACKAGES
# the preparation of a case: through the prepare program (prepare_case_new.sh, LMX_PREPARE) or the old way (prepare_case.sh), as the table decided
prep() {
    # the wall time of each preparation goes to prepare.ms beside the case (26 December: the summary sums it by package and other rows)
    p0=$(date +%s%N)
    if [ "$PREP" = program ]; then
        env -u LMX_CASE_CLOSURE LMX_PREPARE="$PREP_PROG" LMX_DEV_TOOLS="$HERE" sh "$PREP_NEW" "$@"
    else
        sh "$PREPARE" "$@"
    fi
    p_rc=$?
    echo "$(( ($(date +%s%N) - p0) / 1000000 ))" >> "$OUT/$name/prepare.ms"
    return $p_rc
}
folder="$OUT/$name"
mkdir -p "$folder/sources" "$folder/product" || exit 2
result() { printf '%s\t%s\n' "$name" "$1" > "$folder/result.tsv"; }
# LMX_KEEP=0 (the usage above): what a green case does not keep goes when the case ends, however it ends
drop_green() {
    [ "${LMX_KEEP:-1}" = 0 ] || return 0
    # the C of these is read once more after the table, by win32_check.sh below
    case "$name" in callback|executor_mail|held_bytes|deadline_expiry) return 0 ;; esac
    case "$(cut -f2 "$folder/result.tsv" 2> /dev/null)" in PASS*) ;; *) return 0 ;; esac
    if [ -f "$folder/product/lmx.c" ]; then
        grep -a -o -m1 '(arena->kernel_end) = [1-9][0-9]*U' "$folder/product/lmx.c" > "$folder/class.tmp"
        rm -rf "$folder/product"; mkdir -p "$folder/product"; mv "$folder/class.tmp" "$folder/product/lmx.c"
    else
        rm -rf "$folder/product"
    fi
    rm -rf "$folder/sources" "$folder/built" "$folder/second" "$folder/elsewhere"
}
trap drop_green EXIT
# a case whose own recipe names C files of libraries (`sources:`) takes the row of its product; the others keep the row of the tool
own_row() {
    grep -q '\.sources=' "$1/lmx.build" 2> /dev/null || return 0
    . "$HERE/target_row.sh"
    lmx_target "$1/lmx.build" "$ATOMIC"
}
if [ "$expected" = "n/a" ]; then result "N/A the case cannot run under the pinned TinyCC (see the table)"; exit 0; fi
# path:<expected> - the product is started by its name through PATH from another folder, as a program found on a machine is: its text is beside it, not beside the run
by_path=""
case "$expected" in
    path:*) by_path=1; expected="${expected#path:}" ;;
esac
if [ ! -f "$SOURCES/tests/$file" ]; then result "REFUSED no file tests/$file in the checkout"; exit 0; fi
# the folder the tool translates: the one preparation of this table and of the service's static and translate (prepare_case.sh)
# a case that could not be prepared is told as a red: without its line only the sum of the table would show that it is missing
not_prepared() { cat "$folder/prepare.err" >&2; result "REFUSED not prepared: $(grep -m1 . "$folder/prepare.err" | cut -c1-200)"; }
# the mode: empty (the one-by-one road), `prepare` (the list road prepares the case and stops), or the exit of the list road's line for the case
mode="${6:-}"
if [ -z "$mode" ] || [ "$mode" = prepare ]; then
    prep "$SOURCES" "$folder/sources" "$SOURCES/tests/$file" "$entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }
fi
if [ "$mode" = prepare ]; then
    printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$folder/sources/recipe.lm2" "$folder/sources" "$folder/sources/program.lm2" "$folder/product" > "$folder/road.line"
    exit 0
fi
if [ -n "$mode" ]; then
    # the list road translated this case in its one start: the exit is the line's, the words are the case's own (both streams together)
    : > "$folder/tool.out"
    cp "$folder/$name.words" "$folder/tool.err" 2> /dev/null || : > "$folder/tool.err"
    told=$mode
else
if [ "$ENVLAUNCH" = 1 ]; then
    ( cd "$folder" && ulimit -v $((1212 * 1024)) && LMX_TOOL_RECIPE="$folder/sources/recipe.lm2" LMX_TOOL_SOURCES="$folder/sources" LMX_TOOL_PROGRAM="$folder/sources/program.lm2" LMX_TOOL_PRODUCT="$folder/product" exec timeout 900 "$TOOL" > "$folder/tool.out" 2> "$folder/tool.err" )
else
    ( cd "$folder" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$folder/sources/recipe.lm2" "$folder/sources" "$folder/sources/program.lm2" "$folder/product" > "$folder/tool.out" 2> "$folder/tool.err" )
fi
told=$?
fi
# 14: the translator wrote a unit that its own reader refuses: a fault of the translator, never an expected refusal; FAIL, counted apart
if [ "$told" = 14 ]; then
    said=$(grep -h -m 1 "translator wrote" "$folder/tool.out" "$folder/tool.err" 2> /dev/null | cut -c1-240)
    result "FAIL the translator's own fault: ${said:-the tool exited 14}"
    exit 0
fi
# refused:N - the source is one the translator must refuse with its exit N (15: a form this kernel does not translate, such as a check it would have to execute).
# A row may name the first words of the refusal after the number, and its `in Name\method` after those: `refused:15 a form is not
# written yet: test in CheckExpression\run`. Then the tool's refusal (its output without the line `tool: exit N`, the lines joined by a
# space) must hold the words, and ` in Name\method` where the row names one: the tool says other lines before and after them. A row with the number alone is told by
# the number alone; the summary counts those.
case "$expected" in
    refused:*)
        rest="${expected#refused:}"
        num="${rest%% *}"
        named=""
        case "$rest" in *" "*) named="${rest#* }" ;; esac
        if [ "$told" != "$num" ]; then result "FAIL the tool's exit $told, expected a refusal $num"; exit 0; fi
        if [ -z "$named" ]; then result "PASS"; exit 0; fi
        words="$named"
        where=""
        case "$named" in
            *" in "*) tailname="${named##* in }"
                      case "$tailname" in *\\*) where="$tailname"; words="${named% in *}" ;; esac ;;
        esac
        said=$(cat "$folder/tool.out" "$folder/tool.err" 2> /dev/null | grep -v '^tool: exit' | grep -v '^[[:space:]]*$' | tr '\n' ' ' | sed 's/  */ /g; s/ *$//')
        ok=1
        case "$said" in *"$words"*) ;; *) ok=0 ;; esac
        if [ -n "$where" ]; then case "$said " in *" in $where "*) ;; *) ok=0 ;; esac; fi
        if [ "$ok" = 1 ]; then result "PASS"
        else result "FAIL the refusal says: $(printf '%s' "$said" | cut -c1-200); the row names: $words${where:+ in $where}"; fi
        exit 0 ;;
esac
if [ "$told" != 0 ] || [ ! -f "$folder/product/lmx.c" ]; then
    said=$(cat "$folder/tool.out" "$folder/tool.err" 2> /dev/null | grep -v '^[[:space:]]*$' | head -n 1 | cut -c1-200)
    [ -n "$said" ] || said="the tool said nothing and wrote no C"
    result "REFUSED the tool's exit $told: $said"
    exit 0
fi
own_row "$folder/product"
packages_apply "$folder/sources.packages"
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$folder/product/lmx" "$folder/product/lmx.c" $LMX_CSOURCES $LIBS > "$folder/compile.out" 2>&1 )
built=$?
# cc:refused - the C of the product must not compile: a check the translator writes into it does not hold (a foreign scalar stated wrongly)
if [ "$expected" = "cc:refused" ]; then
    if [ "$built" != 0 ]; then result "PASS"; else result "FAIL the C compiles, expected the C compiler to refuse it"; fi
    exit 0
fi
if [ "$built" != 0 ]; then
    result "TCC $(grep -m1 -v '^[[:space:]]*$' "$folder/compile.out" | cut -c1-200)"
    exit 0
fi
# the tests that read files of the checkout ask for its root and its modules, as the draft's acceptance gave them (LMX_KERNEL_TEST_ROOT, LMX_KERNEL_TEST_MODULES: the paths of the kernel and the tests from the root, joined by semicolons)
# the tests of the printer and of the parser read the sources of the repository's own tests/ (tests/parser/current/..., named by the references of the kernel's tests from the root): a work checkout holds the kernel, the bootstrap and the tools
# only, so the root of such a run lacks them and the test stops at its first file (exit 7). The tests/ of the WSL clone of the repository (or LMX_TESTS_DIR) stands in the root as a link: static data the run only reads
TESTS_SRC="${LMX_TESTS_DIR:-}"
for candidate in /opt/apps/LMX/tests /mnt/c/Nyasha_Planet/LMX/tests; do
    if [ -z "$TESTS_SRC" ] && [ -d "$candidate/parser" ]; then TESTS_SRC="$candidate"; fi
done
if [ ! -e "$CHECKOUT/tests" ] && [ -n "$TESTS_SRC" ]; then ln -s "$TESTS_SRC" "$CHECKOUT/tests"; fi
# two:<file>:<entry>:<exit> — a case of two builds: the first program writes sources into the folder LMX_KERNEL_TEST_OUT and ends with 0; the second, <file> of
# tests/ with what was written beside it, is translated by the same tool, built and run, and ends with <exit>
mkdir -p "$folder/built"
MODULES=$(cd "$CHECKOUT" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
if [ -n "$by_path" ]; then
    mkdir -p "$folder/elsewhere"
    ( cd "$folder/elsewhere" && ulimit -v $((1212 * 1024)) && exec env PATH="$folder/product:$PATH" timeout 120 lmx > "$folder/run.out" 2> "$folder/run.err" )
else
    ( cd "$CHECKOUT" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CHECKOUT" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$name" LMX_KERNEL_TEST_OUT="$folder/built" timeout 120 "$folder/product/lmx" > "$folder/run.out" 2> "$folder/run.err" )
fi
ran=$?
# known:N — the exit of today is N and the rule asks 0: it is told apart, never as a pass (docs/spec/CORE.md 0.7, item 5)
case "$expected" in
    two:*)
        if [ "$ran" != 0 ]; then result "FAIL the first build's program exit $ran"; exit 0; fi
        rest=${expected#two:}; second_file=${rest%%:*}; rest=${rest#*:}; second_entry=${rest%%:*}; want=${rest##*:}
        mkdir -p "$folder/second/product"
        cp "$SOURCES/tests/$second_file" "$folder/built/" || exit 2
        # the second source was printed by the first program: of a case of tests/ it is kernel code, built as the first one is
        kernel_case=
        case "$file" in */*) ;; *) kernel_case=1 ;; esac
        LMX_CASE_KERNEL=$kernel_case prep "$SOURCES" "$folder/second/sources" "$folder/built/$second_file" "$second_entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }
        ( cd "$folder" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$folder/second/sources/recipe.lm2" "$folder/second/sources" "$folder/second/sources/program.lm2" "$folder/second/product" > "$folder/second/tool.out" 2>&1 )
        second_told=$?
        if [ "$second_told" != 0 ]; then result "REFUSED the second build: the tool's exit $second_told: $(grep -v '^[[:space:]]*$' "$folder/second/tool.out" | head -n 1 | cut -c1-160)"; exit 0; fi
        own_row "$folder/second/product"
packages_apply "$folder/second/sources.packages"
        ( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$folder/second/product/lmx" "$folder/second/product/lmx.c" $LMX_CSOURCES $LIBS > "$folder/second/compile.out" 2>&1 ) || { result "TCC the second build: $(grep -m1 -v '^[[:space:]]*$' "$folder/second/compile.out" | cut -c1-160)"; exit 0; }
        ( cd "$CHECKOUT" && ulimit -v $((1212 * 1024)) && exec timeout 120 "$folder/second/product/lmx" > "$folder/second/run.out" 2> "$folder/second/run.err" )
        ran=$?
        if [ "$ran" = "$want" ]; then result "PASS"; else result "FAIL the second build's program exit $ran, expected $want"; fi ;;
    known:*)
        if [ "$ran" = 0 ]; then result "PASS (the table still calls it known: mend the table)"
        elif [ "$ran" = "${expected#known:}" ]; then result "KNOWN RED exit $ran, the rule asks 0 (see the table)"
        else result "FAIL exit $ran, expected 0, known $expected"; fi ;;
    # abort: the native ends by abort, which a shell of Linux reports as 128 + SIGABRT
    abort) if [ "$ran" = 134 ]; then result "PASS"; else result "FAIL exit $ran, expected an abort"; fi ;;
    *) if [ "$ran" = "$expected" ]; then result "PASS"; else result "FAIL exit $ran, expected $expected"; fi ;;
esac
SH
chmod +x "$OUT/one.sh"

# the cases to run: the lines of the table, or the cases named
LIST="$OUT/cases.tsv"
if [ -n "$CASES" ]; then
    : > "$LIST"
    for c in $CASES; do
        line=$(grep -v '^#' "$TABLE" | awk -F'\t' -v c="$c" '$1 == c')
        if [ -z "$line" ]; then echo "no case $c in $TABLE" >&2; exit 2; fi
        printf '%s\n' "$line" >> "$LIST"
    done
else
    grep -v '^#' "$TABLE" | grep . > "$LIST"
fi
total=$(wc -l < "$LIST")
echo "=== the acceptance by the tool: $TOOL ($(sha256sum "$TOOL" | cut -c1-16)…); the sources: $SOURCES ($(ls "$SOURCES/kernel" | wc -l) files of the kernel); $total cases; $JOBS at once"
TAB=$(printf '\t')
# A row that is wrong is RED before anything is prepared (25 December: an entry that no file declared was built as a Structure of the root and ended with 0).
# Wrong: fewer than five fields, a control character in a field, an entry that the case's file does not declare.
CR=$(printf '\r')
row_fault() {
    case $(printf '%s' "$1" | tr -d '\t') in *[[:cntrl:]]*) echo "a control character in a field"; return 0 ;; esac
    [ "$(printf '%s\n' "$1" | awk -F'\t' '{ print NF }')" -ge 5 ] || { echo "fewer than five fields (name, file, entry, exit, note)"; return 0; }
    row_file=$(printf '%s\n' "$1" | cut -f2); row_entry=$(printf '%s\n' "$1" | cut -f3); row_exit=$(printf '%s\n' "$1" | cut -f4)
    [ "$row_entry" = - ] || [ "$row_exit" = n/a ] || [ ! -f "$SOURCES/tests/$row_file" ] && return 1
    # each part of the entry is a header `part:` of the file, deeper than the one before it and inside its block
    ENTRY_ASKED=$row_entry awk '
        BEGIN { n = split(ENVIRON["ENTRY_ASKED"], part, "\\"); want = 1 }
        { sub(/\r$/, "") }
        /^[ \t]*$/ || /^[ \t]*#/ { next }
        {
            match($0, /^ */); deep = RLENGTH
            while (want > 1 && deep <= at[want - 1]) want--
            line = substr($0, deep + 1)
            if (line == part[want] ":") { at[want] = deep; if (want == n) { found = 1; exit }; want++ }
        }
        END { exit found ? 0 : 1 }
    ' "$SOURCES/tests/$row_file" && return 1
    echo "the file $row_file does not declare the entry $row_entry"
    return 0
}
if [ "${LMX_CASE_START:-single}" = list ]; then
    ROADLIST="$OUT/road.list"
    : > "$ROADLIST"
    # phase 1: every case is prepared, one by one; a case that is wrong, not prepared or n/a is told here and joins no list
    while IFS= read -r row; do
        row=${row%"$CR"}
        [ -n "$row" ] || continue
        if fault=$(row_fault "$row"); then
            bad=$(printf '%s\n' "$row" | cut -f1 | tr -cd 'A-Za-z0-9_.-')
            mkdir -p "$OUT/${bad:-unnamed_row}"
            printf '%s\tFAIL the row is wrong: %s\n' "${bad:-unnamed_row}" "$fault" > "$OUT/${bad:-unnamed_row}/result.tsv"
            continue
        fi
        IFS="$TAB" read -r name file entry expected note <<ROW
$row
ROW
        expected=$(printf '%s' "$expected" | tr -d '\r')
        entry=$(printf '%s' "$entry" | tr -d '\r')
        mkdir -p "$OUT/$name"
        rm -f "$OUT/$name/road.line"
        "$OUT/one.sh" "$name" "$file" "$entry" "$expected" "$note" prepare
        [ -f "$OUT/$name/road.line" ] && cat "$OUT/$name/road.line" >> "$ROADLIST"
    done < "$LIST"
    # phase 2: ONE start of the tool translates the prepared cases: the list, the seconds of a case, the places (JOBS)
    ( cd "$OUT" && ulimit -v $((1212 * 1024)) && exec "$TOOL" "$ROADLIST" 900 "$JOBS" > "$OUT/road.stream" 2> "$OUT/road.err" ) &
    ROADPID=$!
    # phase 3: as each case's line appears, its build and its run go on, JOBS at once (the list road's own children are not counted)
    seen=0
    take_new() {
        n=$(grep -c '^case ' "$OUT/road.stream" 2> /dev/null)
        n=${n:-0}
        while [ "$seen" -lt "$n" ]; do
            seen=$((seen + 1))
            cline=$(grep '^case ' "$OUT/road.stream" | sed -n "${seen}p")
            cname=$(printf '%s\n' "$cline" | awk '{ print $2 }')
            ccode=$(printf '%s\n' "$cline" | awk '{ print $4 }')
            crow=$(tr -d '\r' < "$LIST" | awk -F'\t' -v n="$cname" '$1 == n { print; exit }')
            [ -n "$crow" ] || continue
            IFS="$TAB" read -r name file entry expected note <<ROW
$crow
ROW
            while [ "$(jobs -rp | grep -v -x "$ROADPID" | wc -l)" -ge "$JOBS" ] || { [ "$(jobs -rp | grep -v -x "$ROADPID" | wc -l)" -gt 0 ] && [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt 1200 ]; }; do sleep 0.3; done
            "$OUT/one.sh" "$name" "$file" "$entry" "$expected" "$note" "$ccode" &
        done
    }
    while :; do
        take_new
        if ! jobs -rp | grep -q -x "$ROADPID"; then
            take_new
            break
        fi
        sleep 0.5
    done
    wait "$ROADPID"
    roadrc=$?
    # a case the list road never gave a line for is told as a red, with the exit of the start
    while IFS= read -r roadline; do
        rname=$(printf '%s' "$roadline" | cut -f1)
        grep -q "^case $rname " "$OUT/road.stream" 2> /dev/null || printf '%s\tFAIL the list road gave no line for it (the start exited %s)\n' "$rname" "$roadrc" > "$OUT/$rname/result.tsv"
    done < "$ROADLIST"
    wait
else
while IFS= read -r row; do
    row=${row%"$CR"}
    [ -n "$row" ] || continue
    if fault=$(row_fault "$row"); then
        bad=$(printf '%s\n' "$row" | cut -f1 | tr -cd 'A-Za-z0-9_.-')
        mkdir -p "$OUT/${bad:-unnamed_row}"
        printf '%s\tFAIL the row is wrong: %s\n' "${bad:-unnamed_row}" "$fault" > "$OUT/${bad:-unnamed_row}/result.tsv"
        continue
    fi
    IFS="$TAB" read -r name file entry expected note <<ROW
$row
ROW
    expected=$(printf '%s' "$expected" | tr -d '\r')
    entry=$(printf '%s' "$entry" | tr -d '\r')
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ] || { [ "$(jobs -rp | wc -l)" -gt 0 ] && [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt 1200 ]; }; do sleep 0.3; done
    "$OUT/one.sh" "$name" "$file" "$entry" "$expected" "$note" &
done < "$LIST"
wait
fi
{ printf '# prepare: %s\n' "$PREP_NOTE"; cat "$OUT"/*/result.tsv 2> /dev/null | sort; } > "$OUT/results.tsv"
grep -v '^#' "$OUT/results.tsv" | awk -F'\t' '{ printf "%-26s | %s\n", $1, $2 }'
pass=$(awk -F'\t' '$2 == "PASS"' "$OUT/results.tsv" | wc -l)
refused=$(awk -F'\t' '$2 ~ /^REFUSED/' "$OUT/results.tsv" | wc -l)
tccfail=$(awk -F'\t' '$2 ~ /^TCC/' "$OUT/results.tsv" | wc -l)
failed=$(awk -F'\t' '$2 ~ /^FAIL/ && $2 !~ /^FAIL the translator/' "$OUT/results.tsv" | wc -l)
own=$(awk -F'\t' '$2 ~ /^FAIL the translator/' "$OUT/results.tsv" | wc -l)
na=$(awk -F'\t' '$2 ~ /^N\/A/' "$OUT/results.tsv" | wc -l)
known=$(awk -F'\t' '$2 ~ /^KNOWN RED/' "$OUT/results.tsv" | wc -l)
echo "--- what the tool refused, every first line once with its count:"
awk -F'\t' '$2 ~ /^REFUSED/ { sub(/^REFUSED /, "", $2); print $2 }' "$OUT/results.tsv" | sed 's/ in .*//' | sort | uniq -c | sort -rn | head -40
# the win32 branches: the tool's own C and that of the cases that reach an `os:` branch, compiled and linked, not run
sh "$HERE/win32_check.sh" "$OUT" "tool=$(dirname "$TOOL")/lmx.c" "callback=$OUT/callback/product/lmx.c" "executor_mail=$OUT/executor_mail/product/lmx.c" \
    "held_bytes=$OUT/held_bytes/product/lmx.c" "deadline_expiry=$OUT/deadline_expiry/product/lmx.c"
win32=$?
# the seconds of the preparation, summed by the table's rows: those whose note begins `packages: ` and the others (26 December, Opus: a slowdown must show)
tot_p=0; tot_o=0; n_p=0; n_o=0
while IFS= read -r prow; do
    pname=$(printf '%s' "$prow" | cut -f1)
    pnote=$(printf '%s' "$prow" | cut -f5 | tr -d '\r')
    pms=$(awk '{ s += $1 } END { print s + 0 }' "$OUT/$pname/prepare.ms" 2> /dev/null)
    case "$pnote" in
        "packages: "*) tot_p=$((tot_p + pms)); n_p=$((n_p + 1)) ;;
        *) tot_o=$((tot_o + pms)); n_o=$((n_o + 1)) ;;
    esac
done < "$LIST"
echo "=== prepare ($PREP): $n_p rows with packages $(awk "BEGIN { printf \"%.1f\", $tot_p / 1000 }") s; $n_o other rows $(awk "BEGIN { printf \"%.1f\", $tot_o / 1000 }") s"
echo "=== $pass of $total PASS; $failed ran with another exit; $tccfail not built by TinyCC; $refused refused by the tool; $known known red; $na not applicable; the translator's own fault: $own"
# the refusals a row checks by the number alone (no first words named): the table moves over them a row at a time
numonly=$(tr -d '\r' < "$LIST" | awk -F'\t' '$4 ~ /^refused:[0-9]+$/ { n++ } END { print n + 0 }')
echo "refusals told by the number alone: $numonly"
[ "$pass" = "$((total - na))" ] && [ "$total" != 0 ] && [ "$win32" = 0 ]
