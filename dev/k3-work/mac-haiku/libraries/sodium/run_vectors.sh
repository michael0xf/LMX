#!/bin/sh
# dev/k3-work/mac-haiku/libraries/sodium/run_vectors.sh (mac-haiku, 24 December 2026): the vectors program programs/sodium_vectors.lm2 (the package
# module sodium.lm2 beside it) translated by the Tool, linked with libsodium's portable sources built by TinyCC (build.sh, sodium.sources), and run.
# It prints nothing of its own: the program's exit code is the number of the first check that fails, 0 where all pass (see the program's header).
#   sh dev/k3-work/mac-haiku/libraries/sodium/run_vectors.sh <Tool folder> <work folder, outside the repository, not there yet>
# Run from the root of the checkout. Nothing under docs/ is changed.
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
D=dev/k3-work/mac-haiku/libraries/sodium
mkdir -p "$P/src/modules" "$P/out" || exit 2
cp "$D/sodium.lm2" "$D/programs/sodium_vectors.lm2" "$P/src/modules/" || exit 2
printf 'SodiumVectors.run()\n' > "$P/program.lm2"
printf 'recipe:\n    packages: modules\n    product: "lmx.c"\n    checks:\n' > "$P/recipe.lm2"
( cd "$P/out" && "$T/lmx" "$P/recipe.lm2" "$P/src" "$P/program.lm2" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "translation by the Tool: exit $t"
[ "$t" = 0 ] || { head -n 4 "$P/translate.err"; exit "$t"; }
TOOL="$T" sh "$D/build.sh" "$P/lib" "$P/out/lmx.c" sodium-vectors || exit 1
cp "$P/out/lmx.lmx" "$P/lib/sodium-vectors.lmx" || exit 1
"$P/lib/sodium-vectors" < /dev/null
s=$?
echo "sodium vectors: exit $s (0 = every check passes)"
exit "$s"
