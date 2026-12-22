#!/bin/sh
# The form gate of instruction 0.8 in ONE command, beside generations_wsl.sh: the kernel's own parser
# reads one file and looks for the refused forms in the TREE; this script builds the gate program once
# and runs it over every source of src/ (the kernel by its components, the tool, the tests: «No file of
# `src/`», CORE 0.7), or, in a checkout with no src/, of lmx-dev/kernel-3; then over the battery of the
# samples and the probes, and prints ONE table: per file its exit and the first finding (row and path)
# or the reader's refusal. The findings of the tests are counted apart and listed whole in tests.txt. It runs before every commit into src/ and
# beside the generations. What it reads of its own, the list of the refused words and the samples of the rows, stands in
# tools/lmx_dev/form_gate/.
#   wsl.exe -d Ubuntu --exec sh /mnt/c/<checkout>/tools/lmx_dev/form_gate_wsl.sh /mnt/c/<checkout> [<out folder>]
# Usage (in the VM): sh tools/lmx_dev/form_gate_wsl.sh <the checkout> [<out folder: build/form_gate>]
# Exit: 0 CLEAN (no finding anywhere, every file of the sources read); 1 FINDINGS, or a file of the kernel, the tool or the
# tests that the Reader refuses (the table names them); 2 a step did not end as it should (a translation or a build failed,
# or a run crashed). A refused sample of the battery is named and is no failure of the sources: it proves nothing of its row.
# The gate source is lmx-dev/kernel-3/tests/form_gate.lm2; while the lead has not
# promoted it there, the script takes it from dev/k3-work/helper/kernel-3/tests/form_gate.lm2.
# Every step is bounded in time and in address space and is measured, as in generations_wsl.sh; the
# command refuses to start with less than 900 MiB available.
# THE GATE IS TRANSLATED BY THE TOOL (dev/k3-actors/fable/AFTER-THE-BOOTSTRAP-20261221.md, sections 1
# and 2, step 3): the kernel of the checkout with the gate's source, the recipe `components: kernel test`
# and a program file of one root line, FormGate\run(). The tool is the first named or there:
# LMX_GATE_TOOL=<a tool binary>; the seed of the checkout (seed/linux),
# compiled; /home/mtk/k3-tool.
set -u
CHECKOUT="${1:-}"
[ -d "$CHECKOUT/lmx-dev/kernel-3/kernel" ] || { echo "usage: sh tools/lmx_dev/form_gate_wsl.sh <the checkout> [<out folder>]" >&2; exit 2; }
case "$CHECKOUT" in /*) ;; *) CHECKOUT="$(pwd)/$CHECKOUT" ;; esac
SOURCES="$CHECKOUT/lmx-dev/kernel-3"
OUT="${2:-$CHECKOUT/build/form_gate}"
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
mkdir -p "$OUT"

# the gate source: the canonical place, then the helper's dev folder until the promotion
GATE="$SOURCES/tests/form_gate.lm2"
[ -f "$GATE" ] || GATE="$CHECKOUT/dev/k3-work/helper/kernel-3/tests/form_gate.lm2"
[ -f "$GATE" ] || { echo "form gate: no gate source at $SOURCES/tests/form_gate.lm2 or in the helper's dev folder" >&2; exit 2; }

# the WSL side: the pinned TinyCC 0.9.27 (Ubuntu 22.04, LP64) and the flags of the kernel natives,
# as generations_wsl.sh has them
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
. "$(cd "$(dirname "$0")" && pwd)/target_row.sh"

free_mib=$(awk '/MemAvailable/{printf "%d", $2/1024}' /proc/meminfo)
echo "=== the form gate of $CHECKOUT, $free_mib MiB available"
[ "$free_mib" -lt 900 ] && { echo "form gate: less than 900 MiB available, refusing to start" >&2; exit 2; }
BUILD="$OUT/gate"
rm -rf "$BUILD"
mkdir -p "$BUILD/sources/kernel" "$BUILD/sources/test" "$BUILD/tool" "$BUILD/product" || exit 2
GATE_C="$BUILD/product/lmx.c"
GATE_BIN="$BUILD/product/lmx"
: > "$OUT/verdict.txt"
echo "gate source: $GATE" >> "$OUT/verdict.txt"

TOOL="${LMX_GATE_TOOL:-}"
if [ -z "$TOOL" ] && [ -f "$CHECKOUT/seed/linux/lmx.c" ]; then
    lmx_target "$CHECKOUT/seed/linux/lmx.build" "$ATOMIC"
    "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$BUILD/tool/lmx" "$CHECKOUT/seed/linux/lmx.c" $LIBS > "$OUT/tool.out" 2>&1 \
        || { echo "--- the seed's C is not built:"; head -5 "$OUT/tool.out"; exit 2; }
    # a tool with its imprint reads no text: a seed may be lmx.c alone
    [ ! -f "$CHECKOUT/seed/linux/lmx.lmx" ] || cp "$CHECKOUT/seed/linux/lmx.lmx" "$BUILD/tool/lmx.lmx" || exit 2
    TOOL="$BUILD/tool/lmx"
fi
[ -n "$TOOL" ] || TOOL=/home/mtk/k3-tool/lmx
[ -x "$TOOL" ] || { echo "form gate: no tool at $TOOL" >&2; exit 2; }
echo "--- the tool: $TOOL (sha256 $(sha256sum "$TOOL" | cut -c1-16)...)"
echo "tool=$TOOL $(sha256sum "$TOOL" | cut -d' ' -f1)" >> "$OUT/verdict.txt"
cp "$SOURCES"/kernel/*.lm2 "$BUILD/sources/kernel/" && cp "$GATE" "$BUILD/sources/test/form_gate.lm2" || exit 2
printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$BUILD/sources/recipe.lm2"
printf 'FormGate\\run()\n' > "$BUILD/sources/program.lm2"
( cd "$BUILD" && ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$OUT/translate.time" timeout 900 \
    "$TOOL" "$BUILD/sources/recipe.lm2" "$BUILD/sources" "$BUILD/sources/program.lm2" "$BUILD/product" > "$OUT/translate.out" 2>&1 )
tr=$?
last=$(tail -n 1 "$OUT/translate.time" 2> /dev/null)
if [ "$tr" != 0 ] || [ ! -f "$GATE_C" ]; then
    echo "--- translate: exit $tr; the last words:"; tail -3 "$OUT/translate.out"; exit 2
fi
echo "--- translate: exit 0, the greatest resident set $(printf '%s\n' "$last" | cut -d' ' -f1) KiB, $(printf '%s\n' "$last" | cut -d' ' -f2) s"

lmx_target "$BUILD/product/lmx.build" "$ATOMIC"
( ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$OUT/compile.time" timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS \
    -o "$GATE_BIN" "$GATE_C" $LIBS > "$OUT/compile.out" 2>&1 )
cr=$?
if [ "$cr" != 0 ]; then
    echo "--- compile: exit $cr; the first words:"; head -5 "$OUT/compile.out"; exit 2
fi
last=$(tail -n 1 "$OUT/compile.time" 2> /dev/null)
echo "--- compile: exit 0, the greatest resident set $(printf '%s\n' "$last" | cut -d' ' -f1) KiB, $(printf '%s\n' "$last" | cut -d' ' -f2) s"

# the judgements of the places the form cannot tell (row 6): <the file's name, a test's as tests/<name>> TAB <the names of the
# place> TAB <why it is no ceiling>; beside the gate, with the tests
JUDGED="$SOURCES/tests/form-gate-judged.tsv"
[ -f "$JUDGED" ] || JUDGED=/dev/null
BANNED="$CHECKOUT/tools/lmx_dev/form_gate/BANNED.txt"
[ -f "$BANNED" ] || BANNED=""
TABLE="$OUT/table.txt"
FINDINGS="$OUT/findings.txt"
TESTS="$OUT/tests.txt"
: > "$TABLE"
: > "$FINDINGS"
: > "$TESTS"
: > "$OUT/judged.txt"
clean=0; refused=0; findings=0; crashed=0; wrong=0; in_tests=0; test_files=0; unread=0; unproved=0; battery=0
# run_one <file> <tag> <fire|clean>: the battery's refused samples and p* probes must FIRE their row
# (a clean answer there is a wrong answer of the gate); the kernel's sources and the accepted forms
# must be CLEAN (a finding there is the verdict of the run). A file of the kernel, the tool or the tests that the Reader refuses is
# red: of a file it has not read the gate cannot say that it holds no form. A sample of the battery that is refused proves
# nothing of its row; it is named and is no failure of the sources
# 0 where every finding of the last run is a row 6 that the judgements name
judged() {
    awk -F'\t' -v tag="$1" '
        BEGIN { test = (tag ~ /^tests\//); sub(/.*\//, "", tag); if (test) tag = "tests/" tag }
        FILENAME == ARGV[1] { if ($0 !~ /^#/ && NF >= 3) known[$1 SUBSEP $2] = 1; next }
        /^row[: ]/ { if ($0 !~ /6$/) other = 1; names = ""; open = 1; next }
        /^(to be judged|a depth|an extent|a table)/ { if (!((tag SUBSEP names) in known)) other = 1; else said = said "judged " tag " " names "\n"; seen++; open = 0; next }
        open { names = names (names == "" ? "" : " ") $0 }
        END { if (other || !seen) exit 1; printf "%s", said }' "$JUDGED" "$OUT/last.out" >> "$OUT/judged.txt"
}
run_one() {
    f="$1"; tag="$2"; want="$3"
    in_test=""
    [ "$want" != "test" ] || in_test=1
    env ${in_test:+LMX_GATE_TEST=1} LMX_GATE_FILE="$f" LMX_GATE_BANNED="$BANNED" timeout 60 "$GATE_BIN" > "$OUT/last.out" 2> "$OUT/last.err"
    rc=$?
    if [ "$rc" = 1 ] && [ "$JUDGED" != /dev/null ] && judged "$tag"; then rc=0; fi
    first=$(grep -v '^$' "$OUT/last.out" | head -2 | tr '\n' ' ')
    if [ "$rc" = 2 ]; then
        refused=$((refused + 1)); printf '%s rc=2 %s\n' "$tag" "$first" >> "$TABLE"
        # a test of the Reader's own refusal: its case of the acceptance expects a refusal, so nobody reads it
        if [ "$want" = "test" ] && awk -F'\t' -v file="$(basename "$f")" '$2 == file && $4 ~ /^refused/ { found = 1 } END { exit !found }' "$CHECKOUT/tools/lmx_dev/acceptance_cases.tsv"; then
            return
        fi
        if [ "$battery" = 0 ]; then
            unread=$((unread + 1)); printf 'UNREAD %s %s\n' "$tag" "$first" >> "$FINDINGS"
        else
            unproved=$((unproved + 1)); printf 'UNPROVED %s: the Reader refuses the sample, it proves nothing of its row; %s\n' "$tag" "$first" >> "$FINDINGS"
        fi
        return
    fi
    # a finding in a test is listed whole, apart from the kernel's
    if [ "$want" = "test" ]; then
        test_files=$((test_files + 1))
        if [ "$rc" = 0 ]; then clean=$((clean + 1)); return; fi
        if [ "$rc" = 1 ]; then
            in_tests=$((in_tests + 1))
            printf '== %s\n' "$tag" >> "$TESTS"
            grep -v '^$' "$OUT/last.out" >> "$TESTS"
            return
        fi
    fi
    if [ "$want" = "either" ] && { [ "$rc" = 0 ] || [ "$rc" = 1 ]; }; then
        printf '%s rc=%s either %s\n' "$tag" "$rc" "$first" >> "$TABLE"
        return
    fi
    if [ "$rc" = 1 ]; then
        findings=$((findings + 1))
        if [ "$want" = "clean" ]; then
            wrong=$((wrong + 1)); printf '%s rc=1 WRONG %s\n' "$tag" "$first" >> "$TABLE"
            printf 'FINDING %s %s\n' "$tag" "$first" >> "$FINDINGS"
        else
            printf '%s rc=1 fires %s\n' "$tag" "$first" >> "$TABLE"
        fi
        return
    fi
    if [ "$rc" = 0 ]; then
        clean=$((clean + 1))
        if [ "$want" = "clean" ]; then
            printf '%s rc=0\n' "$tag" >> "$TABLE"
        else
            wrong=$((wrong + 1)); printf '%s rc=0 WRONG clean\n' "$tag" >> "$TABLE"
            printf 'WRONG-CLEAN %s\n' "$tag" >> "$FINDINGS"
        fi
        return
    fi
    crashed=$((crashed + 1)); printf '%s rc=%s CRASH\n' "$tag" "$rc" >> "$TABLE"
    printf 'CRASH %s rc=%s\n' "$tag" "$rc" >> "$FINDINGS"
}

# every file of src/, or the flat tree where there is no src/
if [ -d "$CHECKOUT/src/kernel" ]; then
    for f in "$CHECKOUT"/src/kernel/*/*.lm2 "$CHECKOUT"/src/tool/*.lm2; do
        [ -f "$f" ] || continue
        run_one "$f" "${f#$CHECKOUT/src/}" clean
    done
    for f in "$CHECKOUT"/src/tests/*.lm2; do
        [ -f "$f" ] || continue
        run_one "$f" "${f#$CHECKOUT/src/}" test
    done
else
    for f in "$SOURCES"/kernel/*.lm2 "$SOURCES"/tool-program.lm2 "$SOURCES"/recipe.lm2; do
        [ -f "$f" ] || continue
        run_one "$f" "$(basename "$f")" clean
    done
    for f in "$SOURCES"/tests/*.lm2; do
        [ -f "$f" ] || continue
        run_one "$f" "tests/$(basename "$f")" test
    done
fi
# the battery: the samples of the rows, the accepted near forms, the per-line probes where they stand
battery=1
for f in "$CHECKOUT"/tools/lmx_dev/form_gate/samples/refused/*.lm2 "$CHECKOUT"/tools/lmx_dev/form_gate/samples/accepted/*.lm2 \
         "$CHECKOUT"/dev/k3-work/helper/probes/fg_probes/*.lm2; do
    [ -f "$f" ] || continue
    # the probe's kind is its base name: c* stand for the accepted door forms, p* for the fires; the
    # path alone cannot tell, a /mnt/c checkout makes */c*.lm2 match every probe
    base="$(basename "$f")"
    case "$f" in
        # the gate asks no row 7: what else such a sample holds may fire, and nothing is expected of it
        *refused/row7_*) tag="refused/${base%.lm2}"; want="either";;
        *refused/*) tag="refused/${base%.lm2}"; want="fire";;
        *accepted/*) tag="accepted/${base%.lm2}"; want="clean";;
        *)
            case "$base" in
                c*.lm2) tag="probes/${base%.lm2}"; want="clean";;
                *) tag="probes/${base%.lm2}"; want="fire";;
            esac;;
    esac
    run_one "$f" "$tag" "$want"
done

cat "$TABLE"
echo "--- clean $clean, not read $unread, samples that prove nothing $unproved, findings $findings, wrong $wrong, crashed $crashed; of $test_files test files, $in_tests with findings (tests.txt)"
echo "clean=$clean refused=$refused unread=$unread unproved=$unproved findings=$findings wrong=$wrong crashed=$crashed test_files=$test_files tests_with_findings=$in_tests" >> "$OUT/verdict.txt"
if [ "$crashed" != 0 ]; then exit 2; fi
if [ "$wrong" != 0 ] || [ "$in_tests" != 0 ] || [ "$unread" != 0 ]; then exit 1; fi
exit 0
