#!/bin/sh
# Every row of the acceptance table as a case of ../wasm/table.mjs and of compare.sh: sh prepare.sh <folder to make> [<jobs>]. It stands in <folder>/<case>/p, by the one preparation of the
# project (tools/lmx_dev/prepare_case.sh, the short way). About a minute and a quarter with six jobs.
set -u
if [ "${1:-}" != --one ]; then
    OUT=$1; JOBS=${2:-6}; here=$(cd "$(dirname "$0")" && pwd); cd "$here/../../../.." || exit 2; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); export OUT
    grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | tr -d '\r' | awk -F'\t' '{printf "%s%c%s%c%s%c%s%c",$1,0,$2,0,$3,0,$5,0}' | xargs -0 -P "$JOBS" -n 4 sh "$here/prepare.sh" --one
    grep -L '^0$' "$OUT"/*/rc | sed 's/$/ was not prepared/'; exit 0
fi
o=$OUT/$2; mkdir -p "$o"; LMX_CASE_PACKAGES=
case "$5" in "packages: "*";"*) LMX_CASE_PACKAGES=${5#packages: }; LMX_CASE_PACKAGES=${LMX_CASE_PACKAGES%%;*} ;; esac
export LMX_CASE_PACKAGES LMX_CASE_WAY=short LMX_LIBRARIES="$PWD/third_party/lmx_c99_compact/vendor"
sh tools/lmx_dev/prepare_case.sh lmx-dev/kernel-3 "$o/p" "lmx-dev/kernel-3/tests/$3" "$4" > "$o/prepare" 2>&1; echo $? > "$o/rc"
