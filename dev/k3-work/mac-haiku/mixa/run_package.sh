#!/bin/sh
# dev/k3-work/mac-haiku/mixa/run_package.sh (mac-haiku, 24 December 2026): the Mix drafts (docs/com.mtk.map/http/*.lm2, lmx_commander/*.lm2 and
# validation/native/check.lm2) plus one extra module and an entry program, both of this folder, translated by the Tool as one package with the
# same recipe as the native check; TinyCC compiles the product with the switches of the Mac row of the Tool's lmx.build. The run is made only
# with --run, from the root of the checkout, because the check reads the documents by paths from there. Nothing under docs/ is changed.
#   sh dev/k3-work/mac-haiku/mixa/run_package.sh <Tool folder> <work folder, outside the repo, not there yet> <entry program> <extra module> [--run]
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
PROG=$(cd "$(dirname "${3:?the entry program}")" && pwd)/$(basename "$3") || exit 2
EXTRA=$(cd "$(dirname "${4:?the extra module}")" && pwd)/$(basename "$4") || exit 2
RUN=${5:-}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
N=docs/com.mtk.map/validation/native
mkdir -p "$P/src/modules" "$P/out" || exit 2
cp docs/com.mtk.map/http/*.lm2 docs/com.mtk.map/lmx_commander/*.lm2 "$N/check.lm2" "$EXTRA" "$P/src/modules/" || exit 2
echo "modules: $(ls "$P/src/modules" | wc -l | tr -d ' ') .lm2 files in the package"
( cd "$P/out" && "$T/lmx" "$ROOT/$N/recipe.lm2" "$P/src" "$PROG" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "1 translate: exit $t"
[ "$t" = 0 ] || exit "$t"
SW=$(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')
"$TCC" $SW -o "$P/out/lmx" "$P/out/lmx.c" > "$P/compile.out" 2>&1
c=$?
echo "2 compile with TinyCC: exit $c"
[ "$c" = 0 ] || exit "$c"
[ "$RUN" = "--run" ] || exit 0
"$P/out/lmx" > "$P/run.out" 2> "$P/run.err" < /dev/null
r=$?
echo "3 run: exit $r"
cat "$P/run.out"
exit "$r"
