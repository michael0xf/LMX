#!/bin/sh
# dev/k3-work/mac-haiku/mixa/run_vterm_reach.sh (mac-haiku, 24 December 2026): TRANSLATION ONLY of ports/vterm.lm2, which no check reaches. The native
# package (http, lmx_commander, validation/native/check.lm2) plus ports/vterm.lm2 and reach3.lm2 are translated by the Tool with the native recipe, the entry
# MixaReach3.start\run(). Nothing is compiled (vterm.h is libvterm's header, not built here) and nothing is run. The Tool's first refusal, if any, is printed.
#   sh dev/k3-work/mac-haiku/mixa/run_vterm_reach.sh <Tool folder> <work folder, outside the repository, not there yet>
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
mkdir -p "$P/src/modules" "$P/out" || exit 2
cp docs/com.mtk.map/http/*.lm2 docs/com.mtk.map/lmx_commander/*.lm2 docs/com.mtk.map/validation/native/check.lm2 \
   docs/com.mtk.map/lmx_commander/ports/vterm.lm2 dev/k3-work/mac-haiku/mixa/reach3.lm2 "$P/src/modules/" || exit 2
echo "modules: $(ls "$P/src/modules" | wc -l | tr -d ' ') .lm2 files in the package"
printf 'MixaReach3.start\\run()\n' > "$P/program.lm2"
( cd "$P/out" && "$T/lmx" "$ROOT/docs/com.mtk.map/validation/native/recipe.lm2" "$P/src" "$P/program.lm2" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "translate exit $t"
head -n 3 "$P/translate.err" | cut -c1-300
exit "$t"
