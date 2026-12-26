#!/bin/sh
# The two roads of one program on Linux, side by side: the translator's C built by TinyCC and started, and the runner.
#   sh compare.sh <the runner> <prepared cases> <rows.tsv> <folder for the answers> [<jobs>]      the cases and the rows: books.py, or prepare.sh for the acceptance table
# TOOL: the kernel's tool (/home/mtk/k3-tool/lmx). A line of <folder>/both.tsv: case, expected, SAME | DIFF | INTERPRETER | TRANSLATOR | NEITHER, the translator's answer, the runner's answer.
# An answer is the exit and the first bytes of what was written. INTERPRETER: the runner refuses in words what the translator runs; TRANSLATOR: the other way about; NEITHER: both refuse.
set -u
if [ "${1:-}" != --one ]; then
    RUNNER=$1 CASES=$2 ROWS=$3 OUT=$4 JOBS=${5:-4}; here=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$here/../../../.." && pwd)
    export RUNNER CASES OUT REPO TOOL="${TOOL:-/home/mtk/k3-tool/lmx}"; mkdir -p "$OUT"; full() { (cd "$(dirname "$1")" && printf %s/%s "$(pwd)" "$(basename "$1")"); }
    RUNNER=$(full "$RUNNER") CASES=$(full "$CASES") OUT=$(full "$OUT"); [ -x "$RUNNER" ] && [ -d "$CASES" ] || { echo "no runner or no cases" >&2; exit 2; }
    cut -f1,4 "$ROWS" | grep -v '^#' | tr '\t\n' '\0\0' | xargs -0 -P "$JOBS" -n 2 sh "$0" --one
    cat "$OUT"/*.line > "$OUT/both.tsv"; cut -f3 "$OUT/both.tsv" | sort | uniq -c
    exit 0
fi
name=$2; want=$3; p=$CASES/$name/p; o=$OUT/$name; mkdir -p "$o"
[ -s "$o.line" ] && exit 0
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
. "$REPO/tools/lmx_dev/target_row.sh"; . "$REPO/tools/lmx_dev/packages.sh"
lmx_target "$REPO/seed/linux/lmx.build" "${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}"
export LMX_LIBRARIES="$REPO/third_party/lmx_c99_compact/vendor"
said() { tr -d '\r' < "$1" | grep -v -e '^tool: text:' -e '^tool: exit' | tr '\n\t' '  ' | tr -s ' ' | cut -c1-240; }
timeout 60 "$TOOL" "$p/recipe.lm2" "$p" "$p/program.lm2" "$o" > "$o/tool" 2>&1; told=$?; t=
if [ $told != 0 ]; then t="refused $told: $(said "$o/tool")"
else
    [ ! -f "$CASES/$name/p.packages" ] || packages_apply "$CASES/$name/p.packages"
    if timeout 120 "$R/usr/bin/tcc" -B"$R/usr/lib/x86_64-linux-gnu/tcc" $CFLAGS -o "$o/lmx" "$o/lmx.c" $LMX_CSOURCES $LIBS > "$o/cc" 2>&1
    then ( cd "$REPO" && timeout 20 "$o/lmx" < /dev/null > "$o/t" 2>&1 ); t="$? $(said "$o/t")"; else t="refused cc: $(said "$o/cc")"; fi
fi
[ -f "$p/program.lm2" ] || { echo "$name: no program" >&2; exit 0; }
( cd "$REPO" && timeout 30 "$RUNNER" "$p/recipe.lm2" "$p" "$p/program.lm2" < /dev/null > "$o/r" 2>&1 ); ran=$?; r="$ran $(said "$o/r")"
case "$r" in *"the program stops: the interpreter does not run this:"*|64\ *) no=1 ;; *) no=0 ;; esac
case "$t" in refused*) [ $no = 1 ] && v=NEITHER || v=TRANSLATOR ;; *) if [ $no = 1 ]; then v=INTERPRETER; elif [ "$t" = "$r" ]; then v=SAME; else v=DIFF; fi ;; esac
printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$want" "$v" "$t" "$r" > "$o.line"
rm -rf "$o"
