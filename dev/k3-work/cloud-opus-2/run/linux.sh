#!/bin/sh
# The rows of ../wasm/table.mjs that are no PASS, by the same runner on Linux: is it the interpreter or the module? sh linux.sh <the runner> <prepared cases> <results of table.mjs> <folder> [<jobs>]
# A line of <folder>/linux.tsv: case, expected, the module's verdict and exit, SAME | OTHER, the exit on Linux, its words. SAME: the same exit, or the same words of a refusal.
set -u
if [ "${1:-}" != --one ]; then
    RUNNER=$1 CASES=$2 OUT=$4; here=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$here/../../../.." && pwd); mkdir -p "$OUT"; full() { (cd "$(dirname "$1")" && printf %s/%s "$(pwd)" "$(basename "$1")"); }
    RUNNER=$(full "$RUNNER") CASES=$(full "$CASES") OUT=$(full "$OUT"); [ -x "$RUNNER" ] && [ -d "$CASES" ] || { echo "no runner or no cases" >&2; exit 2; }
    MODULES=$(cd "$REPO" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//'); export RUNNER CASES OUT REPO MODULES
    awk -F'\t' '$3 != "PASS" && $3 != "TRANSLATOR" { printf "%s%c%s%c%s%c%s%c%s%c", $1, 0, $2, 0, $3, 0, $4, 0, $6, 0 }' "$3" | xargs -0 -r -P "${5:-4}" -n 5 sh "$0" --one
    cat "$OUT"/*.line > "$OUT/linux.tsv"; cut -f3,5 "$OUT/linux.tsv" | sort | uniq -c; exit 0
fi
name=$2 want=$3 verdict=$4 was=$5 words=$6; p=$CASES/$name/p; o=$OUT/$name; [ -s "$o.line" ] && exit 0
mkdir -p "$o/built"
( cd "$REPO" && LMX_KERNEL_TEST_ROOT="$REPO" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_OUT="$o/built" timeout 120 "$RUNNER" "$p/recipe.lm2" "$p" "$p/program.lm2" < /dev/null > "$o/out" 2> "$o/err" ); ran=$?
said=$(sed -n '/the program stops: the interpreter does not run this:/{n;p;q}' "$o/err" | cut -c1-300)
[ -n "$said" ] || said=$(tail -n 3 "$o/err" "$o/out" 2> /dev/null | grep -v -e '^==>' -e '^$' | tr '\n\t' '  ' | cut -c1-200)
same=OTHER; if [ "$verdict" = REFUSED ]; then [ $ran = 65 ] && same=SAME; elif [ "$ran" = "$was" ]; then same=SAME; fi
printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$want" "$verdict" "$was" "$same" "$ran" "$said" > "$o.line"; rm -rf "$o"
