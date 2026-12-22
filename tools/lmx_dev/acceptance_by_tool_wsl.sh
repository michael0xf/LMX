#!/bin/bash
# tools/lmx_dev/acceptance_by_tool_wsl.sh — the acceptance of the kernel by the tool (proof 5 of dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md;
# the lead, 21 December: «the acceptance by the tool is proof 5's measure and must outlive the bootstrap»).
#
# Every case of tools/lmx_dev/acceptance_cases.tsv (the 72 programs of the draft's acceptance, one line each: the case, the file of tests/ that
# holds its entry, the entry, the exit the native must end with) is translated by the TOOL, the binary of generation 2, built by the pinned TinyCC
# and run, and the exit is compared with the table. A case that the tool refuses is told with the first line it said; nothing is skipped silently.
# It runs INSIDE WSL Ubuntu and stands outside lmx-dev/bootstrap: it names no part of the bootstrap.
#
# For each case a folder holds the kernel of the checkout, the test files that the case needs (the file of its entry and, transitively, every file of
# tests/ that defines a module that a file already taken names with `Module\`: a case is the whole closure of its test modules, as the draft's
# acceptance took it), the recipe `components: kernel test`, and the program file of one root line, `Entry()`. The tool is run with the four
# arguments of its start; the native is built beside the C under the name of the product, so that the text of the program beside it (`<name>.lmx`,
# written by the tool) is found by its start (kernel/stub.lm2).
#
# Usage: bash acceptance_by_tool_wsl.sh <the checkout in the VM> <the binary of the tool (generation 2) in the VM> <an out folder /tmp/k3-coder-…>
#            [--jobs N] [--table FILE] [--env-launch] [<case> …]
#        Without cases: every line of the table. --jobs N runs N cases at once (default 3; one tool run holds up to 1.2 GiB).
#        --env-launch: the tool is a generation 1 (built by the Python bootstrap), which takes the four launch values from LMX_TOOL_* and not from its arguments.
# Output: one line for each case — `case | PASS`, `case | FAIL exit N, expected M`, `case | TCC <first line>`, `case | REFUSED <first line the tool said>`,
#        `case | N/A <why>` — then the refusals counted by their first line, then one summary. Files: OUT/results.tsv (the lines), OUT/<case>/ (every
#        output of the case).
# Exit: 0 where every case that can run PASSED (N/A cases are counted apart); 1 otherwise; 2 a wrong call.
set -u
CHECKOUT="${1:-}"
TOOL="${2:-}"
OUT="${3:-}"
JOBS=3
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
[ -d "$SOURCES/kernel" ] && [ -d "$SOURCES/tests" ] || { echo "no lmx-dev/kernel-3 under $CHECKOUT" >&2; exit 2; }
HERE=$(cd "$(dirname "$0")" && pwd)
[ -n "$TABLE" ] || TABLE="$HERE/acceptance_cases.tsv"
[ -f "$TABLE" ] || { echo "no table of cases: $TABLE" >&2; exit 2; }
if [ -e "$OUT" ]; then
    echo "the out folder is there already: $OUT (take it away by hand first)" >&2
    exit 2
fi
mkdir -p "$OUT" || exit 2
export CHECKOUT TOOL OUT SOURCES TABLE ENVLAUNCH
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export CFLAGS="-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"

# the closure of the test files of a case: the file of its entry, and every file of tests/ that defines a module that a file taken names (comment lines are no use)
cat > "$OUT/closure.py" <<'PY'
import re, sys, pathlib
tests = pathlib.Path(sys.argv[1]); first = sys.argv[2]
def code(p):
    t = p.read_text(encoding="utf-8", errors="replace")
    return "\n".join(l for l in t.split("\n") if not l.lstrip().startswith("#"))
files = {p.name: code(p) for p in tests.glob("*.lm2")}
defs = {}
for f, t in files.items():
    for ln in t.split("\n"):
        m = re.match(r"^([A-Z][A-Za-z0-9]*):\s*$", ln)
        if m:
            defs.setdefault(m.group(1), f)
seen = {first}; stack = [first]
while stack:
    cur = stack.pop()
    for mname, owner in defs.items():
        if owner not in seen and re.search(r"(?<![A-Za-z0-9_])" + re.escape(mname) + r"\\", files.get(cur, "")):
            seen.add(owner); stack.append(owner)
print("\n".join(sorted(seen)))
PY

# one case: arguments name file entry expected
cat > "$OUT/one.sh" <<'SH'
#!/bin/sh
name="$1"; file="$2"; entry="$3"; expected="$4"
folder="$OUT/$name"
mkdir -p "$folder/sources/kernel" "$folder/sources/test" "$folder/product" || exit 2
result() { printf '%s\t%s\n' "$name" "$1" > "$folder/result.tsv"; }
if [ "$expected" = "n/a" ]; then result "N/A the case cannot run under the pinned TinyCC (see the table)"; exit 0; fi
if [ ! -f "$SOURCES/tests/$file" ]; then result "REFUSED no file tests/$file in the checkout"; exit 0; fi
cp "$SOURCES"/kernel/*.lm2 "$folder/sources/kernel/" || exit 2
for need in $(python3 "$OUT/closure.py" "$SOURCES/tests" "$file"); do cp "$SOURCES/tests/$need" "$folder/sources/test/$need" || exit 2; done
printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$folder/sources/recipe.lm2"
printf '%s()\n' "$entry" > "$folder/sources/program.lm2"
if [ "$ENVLAUNCH" = 1 ]; then
    ( cd "$folder" && ulimit -v $((1212 * 1024)) && LMX_TOOL_RECIPE="$folder/sources/recipe.lm2" LMX_TOOL_SOURCES="$folder/sources" LMX_TOOL_PROGRAM="$folder/sources/program.lm2" LMX_TOOL_PRODUCT="$folder/product" exec timeout 900 "$TOOL" > "$folder/tool.out" 2> "$folder/tool.err" )
else
    ( cd "$folder" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$folder/sources/recipe.lm2" "$folder/sources" "$folder/sources/program.lm2" "$folder/product" > "$folder/tool.out" 2> "$folder/tool.err" )
fi
told=$?
if [ "$told" != 0 ] || [ ! -f "$folder/product/lmx.c" ]; then
    said=$(cat "$folder/tool.out" "$folder/tool.err" 2> /dev/null | grep -v '^[[:space:]]*$' | head -n 1 | cut -c1-200)
    [ -n "$said" ] || said="the tool said nothing and wrote no C"
    result "REFUSED the tool's exit $told: $said"
    exit 0
fi
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$folder/product/lmx" "$folder/product/lmx.c" "$ATOMIC" -pthread > "$folder/compile.out" 2>&1 )
if [ "$?" != 0 ]; then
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
MODULES=$(cd "$CHECKOUT" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
( cd "$CHECKOUT" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CHECKOUT" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$name" timeout 120 "$folder/product/lmx" > "$folder/run.out" 2> "$folder/run.err" )
ran=$?
# known:N — the exit of today is N and the rule asks 0: it is told apart, never as a pass (docs/spec/CORE.md 0.7, item 5)
case "$expected" in
    known:*)
        if [ "$ran" = 0 ]; then result "PASS (the table still calls it known: mend the table)"
        elif [ "$ran" = "${expected#known:}" ]; then result "KNOWN RED exit $ran, the rule asks 0 (see the table)"
        else result "FAIL exit $ran, expected 0, known $expected"; fi ;;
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
while IFS="$TAB" read -r name file entry expected note; do
    [ -n "$name" ] || continue
    expected=$(printf '%s' "$expected" | tr -d '\r')
    entry=$(printf '%s' "$entry" | tr -d '\r')
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do sleep 1; done
    "$OUT/one.sh" "$name" "$file" "$entry" "$expected" &
done < "$LIST"
wait
cat "$OUT"/*/result.tsv 2> /dev/null | sort > "$OUT/results.tsv"
awk -F'\t' '{ printf "%-26s | %s\n", $1, $2 }' "$OUT/results.tsv"
pass=$(awk -F'\t' '$2 == "PASS"' "$OUT/results.tsv" | wc -l)
refused=$(awk -F'\t' '$2 ~ /^REFUSED/' "$OUT/results.tsv" | wc -l)
tccfail=$(awk -F'\t' '$2 ~ /^TCC/' "$OUT/results.tsv" | wc -l)
failed=$(awk -F'\t' '$2 ~ /^FAIL/' "$OUT/results.tsv" | wc -l)
na=$(awk -F'\t' '$2 ~ /^N\/A/' "$OUT/results.tsv" | wc -l)
known=$(awk -F'\t' '$2 ~ /^KNOWN RED/' "$OUT/results.tsv" | wc -l)
echo "--- what the tool refused, every first line once with its count:"
awk -F'\t' '$2 ~ /^REFUSED/ { sub(/^REFUSED /, "", $2); print $2 }' "$OUT/results.tsv" | sed 's/ in .*//' | sort | uniq -c | sort -rn | head -40
echo "=== $pass of $total PASS; $failed ran with another exit; $tccfail not built by TinyCC; $refused refused by the tool; $known known red; $na not applicable"
[ "$pass" = "$((total - na))" ] && [ "$total" != 0 ]
