#!/bin/sh
# count.sh - the price of making a Thread on this Mac (mac-haiku, 28 December 2026).
#   sh count.sh <the tool> <a folder with the program>
# The program is <folder>/make_threads.lm2 (COUNT_PROG=<name>.lm2 names another); its entry is the name in its `end:` line.
# The steps follow tools/lmx_dev/acceptance_by_tool_wsl.sh and dev/k3-work/mac/mac_acceptance.sh:
#   1. the preparation program (prepare_program.sh) and the case folder (prepare_case.sh);
#   2. the tool with its four arguments: recipe, sources, program, product;
#   3. the product built by TinyCC with the Mac settings (switches of lmx.build, Mac define, no libraries);
#   4. the product run 5 times under /usr/bin/time -l; each run must exit 0;
#   5. one line: the average real time and the largest maximum resident set size.
# The kernel sources are <the tool's folder>/../sources, as mac_acceptance.sh keeps them, or LMX_KERNEL3. The checkout is the one this
# file lies in (LMX_REPO names another). Every file of a run goes to a temporary folder, which is removed at the end.

fail() {
    echo "count.sh: $*" >&2
    exit 1
}

if [ "$#" -ne 2 ]; then
    echo "usage: sh count.sh <the tool> <a folder with the program>" >&2
    exit 2
fi
TOOL=$(cd "$(dirname "$1")" 2> /dev/null && pwd)/$(basename "$1")
[ -x "$TOOL" ] || fail "инструмент не найден или не исполняемый: $1"
DIR=$(cd "$2" 2> /dev/null && pwd) || fail "нет папки с программой: $2"
PROG=${COUNT_PROG:-make_threads.lm2}
FILE=$DIR/$PROG
[ -f "$FILE" ] || fail "в папке $DIR нет программы $PROG"
ENTRY=$(tr -d '\r' < "$FILE" | sed -n 's/^end: *//p' | head -n 1)
[ -n "$ENTRY" ] || fail "в $FILE нет строки end: ИМЯ, по ней берётся вход"
# the entry of the acceptance table is group\method (mac, 28 December): the method `turn` of the group named by end:; COUNT_ENTRY sets another
if [ -n "${COUNT_ENTRY:-}" ]; then ENTRY="$COUNT_ENTRY"; else ENTRY="$ENTRY"'\turn'; fi
ROOT=${LMX_REPO:-$(cd "$(dirname "$0")/../../../../.." && pwd)}
[ -f "$ROOT/tools/lmx_dev/prepare_case.sh" ] || fail "нет корня чекаута LMX (задайте LMX_REPO): $ROOT"
KERNEL3=$(cd "${LMX_KERNEL3:-$(dirname "$TOOL")/../sources}" 2> /dev/null && pwd)
[ -n "$KERNEL3" ] && [ -d "$KERNEL3/kernel" ] || fail "нет исходников ядра (папки kernel/) рядом с инструментом; задайте LMX_KERNEL3"
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
[ -x "$TCC" ] || fail "нет TinyCC: $TCC (задайте TCC=...)"
TCC_LIBDIR=$(dirname "$TCC")/../lib/tcc
export TCC TCC_LIBDIR LMX_LIBRARIES=${LMX_LIBRARIES:-$ROOT/third_party/lmx_c99_compact/vendor}

W=$(mktemp -d) || fail "нет временной папки"
trap 'rm -rf "$W"' EXIT

# 1. the preparation program, then the case folder: the recipe, the program file and the kernel
PREP=$(sh "$ROOT/tools/lmx_dev/prepare_program.sh" "$TOOL" 2> "$W/prepare-program.note")
[ -n "$PREP" ] && [ -x "$PREP" ] || fail "нет программы подготовки: $(tail -n 1 "$W/prepare-program.note")"
env -u LMX_CASE_CLOSURE -u LMX_CASE_WAY LMX_PREPARE="$PREP" LMX_DEV_TOOLS="$ROOT/tools/lmx_dev" \
    sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$KERNEL3" "$W/sources" "$FILE" "$ENTRY" 2> "$W/prepare.err" \
    || fail "программа не подготовлена: $(grep -v '^[[:space:]]*$' "$W/prepare.err" | head -n 1)"
[ -f "$W/sources/recipe.lm2" ] && [ -f "$W/sources/program.lm2" ] || fail "подготовка не написала recipe.lm2 и program.lm2"

# 2. the tool, with its four arguments (acceptance_by_tool_wsl.sh runs it so)
mkdir -p "$W/product" || fail "нельзя сделать $W/product"
if ! (cd "$W" && exec "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err"); then
    fail "инструмент не перевёл программу: $(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | grep -v '^tool: exit' | head -n 1)"
fi
[ -f "$W/product/lmx.c" ] || fail "инструмент не написал C программы: $W/product/lmx.c"

# 3. TinyCC with the Mac settings of mac_acceptance.sh: the switches of the tool's lmx.build, a Mac define, no libraries
. "$ROOT/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build"
CFLAGS="$CFLAGS -DMAC_OS_X_VERSION_MIN_REQUIRED=110000"
LIBS=
if ! "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$W/product/lmx" "$W/product/lmx.c" $LMX_CSOURCES $LIBS > "$W/compile.out" 2>&1; then
    fail "программа не собралась: $(grep -v '^[[:space:]]*$' "$W/compile.out" | head -n 1)"
fi
[ -x "$W/product/lmx" ] || fail "программа не собралась: нет $W/product/lmx"

# 4. five runs, each must end with 0
i=1
while [ "$i" -le 5 ]; do
    rc=0
    /usr/bin/time -l "$W/product/lmx" > "$W/run$i.out" 2> "$W/run$i.err" || rc=$?
    [ "$rc" = 0 ] || fail "прогон $i завершился кодом $rc, ожидался 0"
    i=$((i + 1))
done

# 5. one line: the average real time and the largest maximum resident set size
: > "$W/times.txt"
i=1
while [ "$i" -le 5 ]; do
    awk '$2 == "real" { r = $1 } /maximum resident set size/ { m = $1 } END { if (r == "" || m == "") exit 1; print r, m }' "$W/run$i.err" >> "$W/times.txt" \
        || fail "в выводе /usr/bin/time -l прогона $i нет строк real и maximum resident set size"
    i=$((i + 1))
done
awk -v name="$PROG" '{ s += $1; if (n == 0 || $2 + 0 > m) m = $2 + 0; n++ } END { printf "%s: real avg %.3f s over %d runs; max resident set size %.0f bytes\n", name, s / n, n, m }' "$W/times.txt"

# 6. the program's own sum of the sys.thread calls (its line «sys.thread total ms N», one per run): the average over the runs, next to the memory (mac, 28 December)
ms=$(awk '/sys.thread total ms/ { s += $NF; n++ } END { if (n == 0) exit 1; printf "%.3f", s / n }' "$W"/run*.out) || fail "в выводе программы нет строки «sys.thread total ms» (нужна программа с замером)"
echo "$PROG: sys.thread total ms avg $ms over 5 runs"
