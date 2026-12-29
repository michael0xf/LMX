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
# `case | PREPARE <first line of the preparation's own refusal>` (26 December: a refusal of the preparation is never the translator's REFUSED),
#        `case | N/A <why>` — then the refusals counted by their first line, then one summary. Files: OUT/results.tsv (the lines), OUT/<case>/ (every
#        output of the case).
#        a green case keeps its verdict only (since 28 December: a whole table left 40 GB); LMX_KEEP=1 in the environment keeps every product.
#        LMX_KEEP=0, the default: a green case keeps its verdict, its outputs and one line of its class (product/lmx.c holds only the line that says
#        kernel_end — a whole start — or nothing, a start by its own text); its product, sources and built files go as soon as it is judged. A red case
#        keeps everything. For a table whose folder is only read for its sum (a whole table kept in full is some 8 GB).
# Exit: 0 where every case that can run PASSED (N/A cases are counted apart); 1 otherwise; 2 a wrong call.
# PREPARE (26 December, Opus): the cases are prepared by the prepare program of tools/lm3/case, built once per table by this tool (TinyCC), kept by
#        tools/lmx_dev/prepare_program.sh. A table whose build fails gives way to the shared tool, then to the seed's tool; there is no other way of
#        preparing a case (the former prepare_case.sh with case_closure.py is merged into prepare_case.sh, and case_closure.py is retired).
#        The first line of results.tsv says which tool built the program.
# the count of the jobs below (jobs -rp) is bash's: under sh it is always 0, and every case of the table would start at once (23 December: it took the whole machine down)
[ -n "${BASH_VERSION:-}" ] || exec bash "$0" "$@"
set -u
CHECKOUT="${1:-}"
TOOL="${2:-}"
OUT="${3:-}"
JOBS=8
TABLE=""
CASES=""
ENVLAUNCH=0
# --list (27 December, speed; fable_pc, TOOL-START-COST-20261227.md, B1): every row is prepared, then ONE start of the tool translates them all by its list road
# (tool.lm2 list_road: it reads its graph once and forks a child a case, --jobs places at once, 9 at most), then each product is compiled and run as before
LISTROAD=0
# --starts FILE (opus, 28 December 2026): the starts of this run against FILE, the starts of the last release (tools/lmx_dev/acceptance_starts.tsv)
STARTS=""
if [ "$#" -lt 3 ]; then
    echo "usage: sh acceptance_by_tool_wsl.sh <the checkout> <the binary of the tool> <an out folder under /tmp/k3-coder-*> [--jobs N] [--list] [--table FILE] [--starts FILE] [<case> …]" >&2
    exit 2
fi
shift 3
while [ "$#" -gt 0 ]; do
    case "$1" in
        --jobs) JOBS="$2"; shift 2 ;;
        --table) TABLE="$2"; shift 2 ;;
        --env-launch) ENVLAUNCH=1; shift ;;
        --list) LISTROAD=1; shift ;;
        --starts) STARTS="$2"; shift 2 ;;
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
# THE PREPARE PROGRAM OF THE TABLE (26 December, Opus; the one way, 26 December): tools/lm3/case is built ONCE per table by the table's tool
# (tools/lmx_dev/prepare_program.sh: build.sh in program mode with CC=tcc; kept by key). A tool that cannot build it gives way to the shared tool, then
# to the seed's tool; the note says which one built it, and that is the first line of results.tsv. Every case is prepared by prepare_case.sh with
# LMX_PREPARE set to this program: a refusal of a case is the program's own words and code.
PREP=program
PREP_PROG=$OUT/prepare/prepare-program
mkdir -p "$OUT/prepare" || exit 2
pb0=$(date +%s)
PREP_KEPT=$(sh "$HERE/prepare_program.sh" "$TOOL" 2> "$OUT/prepare/prepare-program.note")
pbrc=$?
pb1=$(date +%s)
if [ "$pbrc" != 0 ] || [ -z "$PREP_KEPT" ] || [ ! -x "$PREP_KEPT" ]; then
    echo "=== prepare: NO PREPARE PROGRAM (exit $pbrc): $(tail -n 1 "$OUT/prepare/prepare-program.note" | cut -c1-200)" >&2
    exit 2
fi
cp "$PREP_KEPT" "$PREP_PROG" && cp "$PREP_KEPT.lmx" "$PREP_PROG.lmx" || exit 2
PREP_NOTE="program $(sha256sum "$PREP_PROG" | cut -c1-16) ($(tail -n 1 "$OUT/prepare/prepare-program.note" | cut -c1-200); table $((pb1 - pb0)) s)"
export PREP PREP_PROG PREP_NOTE
echo "=== prepare: $PREP_NOTE"
# the switches and libraries: the lmx.build beside the tool, of the product that built it
. "$HERE/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
export CFLAGS LIBS LMX_CSOURCES HERE
# the headers and C that a case includes come from its packages only (a row whose note begins `packages: NAME;`): their rows are written
# by prepare_case.sh and added to the flags of the compile by packages_apply (packages.sh), after lmx_target
export CFLAGS LIBS

[ "$LISTROAD" = 1 ] && [ "$ENVLAUNCH" = 1 ] && { echo "--list and --env-launch are two ways of one start" >&2; exit 2; }
# one case: arguments name file entry expected note
cat > "$OUT/one.sh" <<'SH'
#!/bin/sh
name="$1"; file="$2"; entry="$3"; expected="$4"
. "$HERE/packages.sh" || exit 2
# a row whose note begins `packages: NAME;` builds the case with those packages (prepare_case.sh)
LMX_CASE_PACKAGES=
case "${5:-}" in "packages: "*";"*) LMX_CASE_PACKAGES=${5#packages: }; LMX_CASE_PACKAGES=${LMX_CASE_PACKAGES%%;*} ;; esac
export LMX_CASE_PACKAGES
# a row whose note begins `library: FOLDER;` (27 December, the examples' request through opus) names a folder of the checkout: prepare_case.sh copies
# its whole tree beside the case (LMX_CASE_LIBRARY); the folder is from the checkout root
LMX_CASE_LIBRARY=
case "${5:-}" in "library: "*";"*|*"; library: "*";"*) LMX_CASE_LIBRARY=${5#*library: }; LMX_CASE_LIBRARY=${LMX_CASE_LIBRARY%%;*} ;; esac
case "$LMX_CASE_LIBRARY" in ""|/*) ;; *) LMX_CASE_LIBRARY="$CHECKOUT/$LMX_CASE_LIBRARY" ;; esac
export LMX_CASE_LIBRARY
# the preparation of a case: prepare_case.sh with LMX_PREPARE set to the table's program (26 December: the one way)
prep() {
    # the wall time of each preparation goes to prepare.ms beside the case (26 December: the summary sums it by package and other rows)
    p0=$(date +%s%N)
    env -u LMX_CASE_CLOSURE LMX_PREPARE="$PREP_PROG" LMX_DEV_TOOLS="$HERE" sh "$PREPARE" "$@"
    p_rc=$?
    echo "$(( ($(date +%s%N) - p0) / 1000000 ))" >> "$OUT/$name/prepare.ms"
    return $p_rc
}
folder="$OUT/$name"
# PHASE (--list): `prepare` ends before the translation, `rest` begins after it; empty is the whole case
PHASE=${PHASE:-}
[ "$PHASE" = rest ] && [ -f "$folder/result.tsv" ] && exit 0
mkdir -p "$folder/sources" "$folder/product" || exit 2
result() { printf '%s\t%s\n' "$name" "$1" > "$folder/result.tsv"; }
# LMX_KEEP=0, the default (the usage above): what a green case does not keep goes when the case ends, however it ends
drop_green() {
    # c.sha: the C of the product without the lines that hold the lengths and hashes of its texts: two tables compared by it say which rows a new tool writes otherwise
    [ ! -f "$folder/product/lmx.c" ] || grep -a -v '^/\* text ' "$folder/product/lmx.c" | sha256sum | cut -c1-64 > "$folder/c.sha"
    [ "${LMX_KEEP:-0}" = 0 ] || return 0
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
[ "$PHASE" = prepare ] && trap - EXIT
# a case whose own recipe names C files of libraries (`sources:`) takes the row of its product; the others keep the row of the tool
own_row() {
    grep -q '\.sources=' "$1/lmx.build" 2> /dev/null || return 0
    . "$HERE/target_row.sh"
    lmx_target "$1/lmx.build" "$ATOMIC"
}
# a refusal of the PREPARATION (26 December, opus): the table says `PREPARE <words>`, the preparation's own first line; never REFUSED, which is the translator's
not_prepared() { cat "$folder/prepare.err" >&2; words=$(grep -m1 . "$folder/prepare.err" | cut -c1-200); result "PREPARE ${words:-no words from the preparation}"; }
if [ "$PHASE" = rest ]; then
    told=$(cat "$folder/told" 2> /dev/null) || told=125
    case "$expected" in path:*) by_path=1; expected="${expected#path:}" ;; *) by_path="" ;; esac
else
if [ "$expected" = "n/a" ]; then result "N/A the case cannot run under the pinned TinyCC (see the table)"; exit 0; fi
# path:<expected> - the product is started by its name through PATH from another folder, as a program found on a machine is: its text is beside it, not beside the run
by_path=""
case "$expected" in
    path:*) by_path=1; expected="${expected#path:}" ;;
esac
# a row whose file is not in the checkout is a preparation's input refusal (26 December: the preparation checks the file; the table says PREPARE)
if [ ! -f "$SOURCES/tests/$file" ]; then result "PREPARE no file tests/$file in the checkout"; exit 0; fi
# the folder the tool translates: the one preparation of this table and of the service's static and translate (prepare_case.sh)
# a case that could not be prepared is told as a red: without its line only the sum of the table would show that it is missing
prep "$SOURCES" "$folder/sources" "$SOURCES/tests/$file" "$entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }
# a row whose note says `start: full;` or `start: compact;` gives its recipe that start mode
case "${5:-}" in
    *"start: full;"*) sed -i 's/^recipe:$/recipe:\n    start: full/' "$folder/sources/recipe.lm2" ;;
    *"start: compact;"*) sed -i 's/^recipe:$/recipe:\n    start: compact/' "$folder/sources/recipe.lm2" ;;
esac
# a mode that was not written is told: the row would answer for another recipe (27 December: four rows on macOS, whose sed refused the line)
case "${5:-}" in
    *"start: full;"*|*"start: compact;"*) grep -q '^    start: ' "$folder/sources/recipe.lm2" || { result "PREPARE the start mode of the row is not in its recipe"; exit 0; } ;;
esac
if [ "$PHASE" = prepare ]; then
    printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$folder/sources/recipe.lm2" "$folder/sources" "$folder/sources/program.lm2" "$folder/product" > "$folder/list.line"
    exit 0
fi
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
packages_apply "$folder/sources.packages" "$folder/product/lmx.c" || { result "FAIL package build"; exit 0; }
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
        # a second source that the first program wrote itself is taken as written; otherwise it is the one of tests/
        [ -f "$folder/built/$second_file" ] || cp "$SOURCES/tests/$second_file" "$folder/built/" || exit 2
        # the second source was printed by the first program: of a case of tests/ it is kernel code, built as the first one is
        kernel_case=
        case "$file" in */*) ;; *) kernel_case=1 ;; esac
        LMX_CASE_KERNEL=$kernel_case prep "$SOURCES" "$folder/second/sources" "$folder/built/$second_file" "$second_entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }
        ( cd "$folder" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$folder/second/sources/recipe.lm2" "$folder/second/sources" "$folder/second/sources/program.lm2" "$folder/second/product" > "$folder/second/tool.out" 2>&1 )
        second_told=$?
        if [ "$second_told" != 0 ]; then result "REFUSED the second build: the tool's exit $second_told: $(grep -v '^[[:space:]]*$' "$folder/second/tool.out" | head -n 1 | cut -c1-160)"; exit 0; fi
        own_row "$folder/second/product"
packages_apply "$folder/second/sources.packages" "$folder/second/product/lmx.c" || { result "FAIL package build"; exit 0; }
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
    *) if [ "$ran" = "$expected" ]; then
           # OUTPUT (opus, 29 December): a case with <name>.out beside its program must print exactly those bytes; without the file it is judged as before
           outfile="$SOURCES/tests/$(dirname "$file")/$name.out"
           if [ -f "$outfile" ] && ! cmp -s "$outfile" "$folder/run.out"; then
               result "FAIL OUTPUT expected $(od -An -c "$outfile" | tr -s ' \n' ' ' | cut -c1-160) got $(od -An -c "$folder/run.out" 2> /dev/null | tr -s ' \n' ' ' | cut -c1-160)"
           else result "PASS"; fi
       else result "FAIL exit $ran, expected $expected"; fi ;;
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
each_row() {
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
    PHASE=$1 "$OUT/one.sh" "$name" "$file" "$entry" "$expected" "$note" &
done < "${PART:-$LIST}"
wait
}
if [ "$LISTROAD" = 0 ]; then
    each_row ""
else
    # in portions (opus, 27 December): the products of one portion only wait on the disk for their compile, and one fall of the parent costs one portion.
    # A row whose child has no line, or one that says it was killed or could not start (125 and above), is translated by a start of its own, whole:
    # a row is never told from an empty answer. LMX_LIST_PORTION: rows a portion (300)
    places=$JOBS; [ "$places" -le 9 ] || places=9
    split -l "${LMX_LIST_PORTION:-300}" -a 3 "$LIST" "$OUT/portion."
    again=0
    for PART in "$OUT"/portion.???; do
        rows_of=$PART
        each_row prepare
        : > "$PART.list"
        while IFS="$TAB" read -r name rest; do
            [ -f "$OUT/$name/list.line" ] && cat "$OUT/$name/list.line" >> "$PART.list"
        done < "$rows_of"
        [ -s "$PART.list" ] || continue
        t0=$(date +%s)
        ( cd "$OUT" && ulimit -v $((1212 * 1024)) && exec "$TOOL" "$PART.list" 900 "$places" > "$PART.out" 2> "$PART.err" )
        echo "=== the list road: exit $? for $(wc -l < "$PART.list") cases, $places places, $(($(date +%s) - t0)) s"
        : > "$PART.redo"
        # each case: its exit from the parent's line, its words from NAME.words beside its product (one file: the words of both streams)
        while IFS="$TAB" read -r name rest; do
            code=$(awk -v n="$name" '$1 == "case" && $2 == n && $3 == "exit" { print $4; exit }' "$PART.out")
            if [ -z "$code" ] || [ "$code" -ge 125 ]; then
                echo "=== the list road gave no answer for $name (${code:-no line}): a start of its own"
                awk -F'\t' -v n="$name" '$1 == n' "$rows_of" >> "$PART.redo"
                rm -rf "${OUT:?}/${name:?}"
                again=$((again + 1))
                continue
            fi
            printf '%s\n' "$code" > "$OUT/$name/told"
            if [ -f "$OUT/$name/$name.words" ]; then mv "$OUT/$name/$name.words" "$OUT/$name/tool.out"; else : > "$OUT/$name/tool.out"; fi
            : > "$OUT/$name/tool.err"
        done < "$PART.list"
        if [ -s "$PART.redo" ]; then PART=$PART.redo; each_row ""; PART=$rows_of; fi
        each_row rest
    done
    PART=
    echo "=== the list road: $again rows translated by a start of their own"
fi
{ printf '# prepare: %s\n' "$PREP_NOTE"; cat "$OUT"/*/result.tsv 2> /dev/null | sort; } > "$OUT/results.tsv"
grep -v '^#' "$OUT/results.tsv" | awk -F'\t' '{ printf "%-26s | %s\n", $1, $2 }'
pass=$(awk -F'\t' '$2 == "PASS"' "$OUT/results.tsv" | wc -l)
refused=$(awk -F'\t' '$2 ~ /^REFUSED/' "$OUT/results.tsv" | wc -l)
prepared=$(awk -F'\t' '$2 ~ /^PREPARE/' "$OUT/results.tsv" | wc -l)
tccfail=$(awk -F'\t' '$2 ~ /^TCC/' "$OUT/results.tsv" | wc -l)
failed=$(awk -F'\t' '$2 ~ /^FAIL/ && $2 !~ /^FAIL the translator/' "$OUT/results.tsv" | wc -l)
own=$(awk -F'\t' '$2 ~ /^FAIL the translator/' "$OUT/results.tsv" | wc -l)
na=$(awk -F'\t' '$2 ~ /^N\/A/' "$OUT/results.tsv" | wc -l)
known=$(awk -F'\t' '$2 ~ /^KNOWN RED/' "$OUT/results.tsv" | wc -l)
echo "--- what the tool refused, every first line once with its count:"
awk -F'\t' '$2 ~ /^REFUSED/ { sub(/^REFUSED /, "", $2); print $2 }' "$OUT/results.tsv" | sed 's/ in .*//' | sort | uniq -c | sort -rn | head -40
echo "--- what the preparation refused (26 December: its own words, the table's PREPARE lines), every first line once with its count:"
awk -F'\t' '$2 ~ /^PREPARE/ { sub(/^PREPARE /, "", $2); print $2 }' "$OUT/results.tsv" | sed 's/ in .*//' | sort | uniq -c | sort -rn | head -40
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
echo "=== $pass of $total PASS; $failed ran with another exit; $tccfail not built by TinyCC; $refused refused by the tool; $prepared refused by the preparation; $known known red; $na not applicable; the translator's own fault: $own"
# The products of the table by their start (28 December, for speed; opus's count "whole N of M"): a product whose C holds the kernel_end line of a
# whole start is whole, the others are compact. drop_green keeps that line under LMX_KEEP=0, and the whole C is kept under LMX_KEEP=1, so both modes
# count the same products. One product per case: the first build (under LMX_KEEP=0 drop_green removes the second build of a `two:` row)
prod_whole=0; prod_compact=0
for prod_c in "$OUT"/*/product/lmx.c; do
    [ -f "$prod_c" ] || continue
    if grep -a -q '(arena->kernel_end) = [1-9][0-9]*U' "$prod_c"; then prod_whole=$((prod_whole + 1)); else prod_compact=$((prod_compact + 1)); fi
done
echo "=== products of the table: $prod_whole start whole, $prod_compact start compact ($((prod_whole + prod_compact)) products)"
# the start of every row, whole or compact, by the rule of the count above (opus, 28 December 2026): OUT/starts.tsv (row, whole|compact).
# With --starts FILE, the rows that turned against that file (the last release's, beside the table) are told in one line each way.
: > "$OUT/starts.tsv"
for prod_c in "$OUT"/*/product/lmx.c; do
    [ -f "$prod_c" ] || continue
    row_of_product=$(basename "$(dirname "$(dirname "$prod_c")")")
    if grep -a -q '(arena->kernel_end) = [1-9][0-9]*U' "$prod_c"; then row_start=whole; else row_start=compact; fi
    printf '%s\t%s\n' "$row_of_product" "$row_start" >> "$OUT/starts.tsv"
done
echo "=== starts of the rows: $(awk -F'\t' '$2 == "whole" { n++ } END { print n + 0 }' "$OUT/starts.tsv") whole, $(awk -F'\t' '$2 == "compact" { n++ } END { print n + 0 }' "$OUT/starts.tsv") compact (OUT/starts.tsv)"
if [ -n "$STARTS" ]; then
    if [ -f "$STARTS" ]; then
        turned_up=$(awk -F'\t' 'FNR == NR { if ($0 !~ /^#/) release[$1] = $2; next } ($1 in release) && release[$1] == "compact" && $2 == "whole" { printf "%s ", $1 }' "$STARTS" "$OUT/starts.tsv")
        turned_down=$(awk -F'\t' 'FNR == NR { if ($0 !~ /^#/) release[$1] = $2; next } ($1 in release) && release[$1] == "whole" && $2 == "compact" { printf "%s ", $1 }' "$STARTS" "$OUT/starts.tsv")
        echo "=== starts against $STARTS: turned compact to whole: $(printf '%s' "$turned_up" | wc -w) rows [$turned_up]; turned whole to compact: $(printf '%s' "$turned_down" | wc -w) rows [$turned_down]"
    else
        echo "=== starts: no file $STARTS to compare with"
    fi
fi
# the refusals a row checks by the number alone (no first words named): the table moves over them a row at a time
numonly=$(tr -d '\r' < "$LIST" | awk -F'\t' '$4 ~ /^refused:[0-9]+$/ { n++ } END { print n + 0 }')
echo "refusals told by the number alone: $numonly"
[ "$pass" = "$((total - na))" ] && [ "$total" != 0 ] && [ "$win32" = 0 ]
