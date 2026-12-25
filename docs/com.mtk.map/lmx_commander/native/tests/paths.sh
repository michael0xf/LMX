#!/bin/sh
# Usage: sh docs/com.mtk.map/lmx_commander/native/tests/paths.sh TOOL
set -eu
test "$#" = 1
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
base=$(cd "$here/../../.." && pwd)
cd "$base/../.."
. tools/lmx_dev/target_row.sh
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$work/src/modules" "$work/bin"
cp "$base/http/address.lm2" "$base/http/admission.lm2" "$base/world/tree.lm2" \
    "$here/paths.lm2" "$work/src/modules/"
printf '%s\n' 'PathCheck.start\run()' > "$work/program.lm2"
"$tool" "$base/validation/native/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
"${CC:-tcc}" $CFLAGS -std=c99 -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
cd "$base"
"$work/bin/lmx" || { rc=$?; echo "paths check failed at $rc" >&2; exit "$rc"; }
