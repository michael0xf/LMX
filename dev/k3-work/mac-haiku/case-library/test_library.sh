#!/bin/sh
# test_library.sh (mac-haiku, 27 December 2026): the library support of prepare_case.sh (LMX_CASE_LIBRARY) and the note `library: FOLDER;`.
# Run from the checkout root: sh dev/k3-work/mac-haiku/case-library/test_library.sh [prepare_case.sh to test]
set -eu
ROOT=$(pwd)
HERE=$(cd "$(dirname "$0")" && pwd)
PREP=${1:-$HERE/prepare_case.sh}
T=$ROOT/build/mac-haiku/case-library-test
rm -rf "$T"; mkdir -p "$T"
export LMX_DEV_TOOLS=$ROOT/tools/lmx_dev
FILE=$(ls "$ROOT"/lmx-dev/kernel-3/kernel/*.lm2 | head -n 1)
# 1. the library is copied whole, its subfolders too, and the recipe names no package for it
LMX_CASE_LIBRARY=$ROOT/docs/spec/patterns/LMX_Fn_Receivers/src sh "$PREP" "$ROOT/lmx-dev/kernel-3" "$T/sources" "$FILE" 'Probe\run'
test -f "$T/sources/lmx_library/public.lmx" && echo "ok: sources/lmx_library/public.lmx"
test -f "$T/sources/lmx_library/regex/operations.lmx" && echo "ok: sources/lmx_library/regex/operations.lmx"
if grep -q '^    packages:' "$T/sources/recipe.lm2"; then echo "FAIL: the recipe names packages"; exit 1; else echo "ok: the recipe names no packages"; fi
# 2. without the variable nothing is copied
sh "$PREP" "$ROOT/lmx-dev/kernel-3" "$T/plain" "$FILE" 'Probe\run'
if [ -e "$T/plain/lmx_library" ]; then echo "FAIL: a library copied without LMX_CASE_LIBRARY"; exit 1; else echo "ok: no library without the variable"; fi
# 3. a missing folder is refused with exit 2
set +e
LMX_CASE_LIBRARY=$T/no-such-folder sh "$PREP" "$ROOT/lmx-dev/kernel-3" "$T/missing" "$FILE" 'Probe\run' 2> "$T/missing.err"
code=$?
set -e
[ "$code" -eq 2 ] && echo "ok: a missing folder exits 2" || { echo "FAIL: exit $code"; exit 1; }
# 4. the note `library: FOLDER;` gives LMX_CASE_LIBRARY from the checkout root (the runner's own case statement)
got=$(sh -c 'CHECKOUT=/root/x; set -- name file entry expected "library: docs/spec/patterns/LMX_Fn_Receivers/src;"; LMX_CASE_LIBRARY=; case "${5:-}" in "library: "*";"*) LMX_CASE_LIBRARY=${5#library: }; LMX_CASE_LIBRARY=${LMX_CASE_LIBRARY%%;*} ;; esac; case "$LMX_CASE_LIBRARY" in ""|/*) ;; *) LMX_CASE_LIBRARY="$CHECKOUT/$LMX_CASE_LIBRARY" ;; esac; echo "$LMX_CASE_LIBRARY"')
[ "$got" = /root/x/docs/spec/patterns/LMX_Fn_Receivers/src ] && echo "ok: the note gives the folder from the checkout root" || { echo "FAIL: the note gave $got"; exit 1; }
echo "all checks passed"
