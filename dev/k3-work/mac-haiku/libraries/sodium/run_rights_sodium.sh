#!/bin/sh
# dev/k3-work/mac-haiku/libraries/sodium/run_rights_sodium.sh (mac-haiku, 24 December 2026): the rights check of docs/com.mtk.map/rights, its official
# product (access.lm2, sodium.lm2, check/check.lm2, translated by the Tool), linked with libsodium's portable sources built by TinyCC (build.sh and
# sodium.sources). It prints the check's own lines (delegation OK, sodium OK) or the first number that fails, and exits with the program's code.
#   sh dev/k3-work/mac-haiku/libraries/sodium/run_rights_sodium.sh <Tool folder> <work folder, outside the repository, not there yet>
# Run from the root of the checkout. Nothing under docs/ is changed. Libsodium is not on this Mac: its sources are the vendor's and are built here.
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
D=dev/k3-work/mac-haiku/libraries/sodium
mkdir -p "$P" || exit 2
sh dev/k3-work/mac-haiku/mixa/run_rights.sh "$T" "$P/rights" > "$P/rights.out" 2>&1
t=$?
echo "translation and the delegation part (mixa/run_rights.sh): exit $t"
[ -f "$P/rights/off/out/lmx.c" ] && [ -f "$P/rights/off/out/lmx.lmx" ] || { echo "no official product: see $P/rights.out"; exit 1; }
TOOL="$T" sh "$D/build.sh" "$P/lib" "$P/rights/off/out/lmx.c" rights-sodium || exit 1
cp "$P/rights/off/out/lmx.lmx" "$P/lib/rights-sodium.lmx" || exit 1
"$P/lib/rights-sodium" < /dev/null
s=$?
echo "rights check with libsodium: exit $s"
exit "$s"
