#!/bin/sh
# dev/k3-work/mac-haiku/sljit/run_check.sh (mac-haiku, 24 December 2026): the SLJIT check of docs/runtime_server/sljit (its README's steps, on this Mac):
# the modules sljit_emit.lm2 (kernel tests), those of docs/runtime_server/sljit and every module of check/ (check, coverage, compound) are translated by the Tool folder
# given as the argument (round 3: c81693b3d; round 4: c61f5eb98) with check/recipe.lm2 and check/program.lm2; the product's C is compiled by TinyCC
# with the Mac switches of that Tool's lmx.build and the SLJIT folder as include folder. The README's allocator define is set on Linux only: on
# macOS the Apple allocator of sljit_src is used (the define does not compile on this Mac: implicit declaration of secure_getenv, not checked
# whether macOS lacks it). The program's output lines and its exit code are printed. Nothing under docs/ is changed.
#   sh dev/k3-work/mac-haiku/sljit/run_check.sh <Tool folder> <work folder, outside the repository, not there yet>
# Run from the root of the checkout.
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
J=docs/runtime_server/sljit
K=lmx-dev/kernel-3
mkdir -p "$P/src/modules" "$P/out" || exit 2
cp "$K/tests/sljit_emit.lm2" "$J/"*.lm2 "$P/src/modules/" || exit 2
# every module of check/ (check, coverage, compound; the round before had only check): program.lm2 and recipe.lm2 are not modules
for m in "$J"/check/*.lm2; do
    case "$m" in */program.lm2|*/recipe.lm2) ;; *) cp "$m" "$P/src/modules/" || exit 2 ;; esac
done
( cd "$P/out" && "$T/lmx" "$ROOT/$J/check/recipe.lm2" "$P/src" "$ROOT/$J/check/program.lm2" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "translate by the Tool: exit $t"
[ "$t" = 0 ] || { head -n 4 "$P/translate.err"; exit "$t"; }
SW=$(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')
# the README's define selects SLJIT's POSIX protected allocator (secure_getenv: glibc, not macOS); on macOS no define is set, and the
# Apple allocator of sljit_src/allocator_src is used. SLJIT_DEFINE overrides it, so both can be run.
case $(uname -s) in
    Linux) SLJIT_DEFINE=${SLJIT_DEFINE-"-DSLJIT_PROT_EXECUTABLE_ALLOCATOR=1"} ;;
    *) SLJIT_DEFINE=${SLJIT_DEFINE-""} ;;
esac
echo "define of the allocator: ${SLJIT_DEFINE:-none}"
"$TCC" $SW -I"$ROOT/third_party/sljit/sljit_src" $SLJIT_DEFINE -o "$P/out/lmx" "$P/out/lmx.c" > "$P/cc.out" 2>&1
c=$?
echo "compile by TinyCC: exit $c"
[ "$c" = 0 ] || { head -n 6 "$P/cc.out"; exit "$c"; }
"$P/out/lmx" < /dev/null > "$P/run.out" 2> "$P/run.err"
r=$?
cat "$P/run.out"
[ -s "$P/run.err" ] && { echo "stderr:"; head -n 5 "$P/run.err"; }
echo "run exit: $r"
exit "$r"
