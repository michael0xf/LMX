#!/bin/sh
# run_all.sh (haiku, 2 January 2027): runs the twelve array-input probes of gen.sh on a tool (default: coder's tool of hn234, /tmp/k3-coder-fast-hn234/generations/tool-gcc/lmx).
# Each case is copied to a new folder OUT/<case>/ (src: the copy; out: the product folder; tool.out and tool.err). TABLE gets one row per case:
# case, exit code of the tool, and the words of its output. The tool is only read. Run in WSL through the room. Environment: TOOL, OUT, TABLE override the defaults.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/array-input
TOOL=${TOOL:-/tmp/k3-coder-fast-hn234/generations/tool-gcc/lmx}
OUT=${OUT:-/tmp/k3-coder-haiku-arr}
TABLE=${TABLE:-$HERE/table.tsv}
[ -x "$TOOL" ] || { echo "no tool $TOOL"; exit 3; }
[ -e "$OUT" ] && { echo "exists $OUT: stop"; exit 4; }
mkdir "$OUT" || exit 4
export TMPDIR=$OUT LMX_CASE_WAY=short
export LMX_PACKAGES=/mnt/c/Nyasha_Planet/LMX/lmx-dev/libraries LMX_LIBRARIES=/mnt/c/Nyasha_Planet/LMX/third_party/lmx_c99_compact/vendor
ulimit -s 65536
: > "$TABLE" || exit 5
for n in Ma Mb Mc Ia Ib Ic Aa Ab Ac Ra Rb Rc; do
    C="$OUT/$n"
    mkdir -p "$C/out" || exit 6
    cp -a "$HERE/$n" "$C/src" || exit 6
    timeout 900 "$TOOL" "$C/src/recipe.lm2" "$C/src" "$C/src/program.lm2" "$C/out" > "$C/tool.out" 2> "$C/tool.err"
    code=$?
    words=$(cat "$C/tool.out" "$C/tool.err" | tr '\n' ' ' | cut -c1-300)
    printf '%s\t%s\t%s\n' "$n" "$code" "$words" >> "$TABLE"
    echo "$n exit $code"
done
echo "run_all end"
