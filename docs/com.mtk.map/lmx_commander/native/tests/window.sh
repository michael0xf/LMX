#!/bin/sh
# Usage: sh docs/com.mtk.map/lmx_commander/native/tests/window.sh TOOL
set -eu
test "$#" = 1
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
docs=$(cd "$here/../.." && pwd)
cd "$docs/../../.."
. tools/lmx_dev/target_row.sh
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$work/src/modules" "$work/bin"
for module in document font tools shell terminal viewer list; do
    cp "$docs/$module.lm2" "$work/src/modules/"
done
cp "$here/window.lm2" "$work/src/modules/"
printf '%s\n' 'WindowCheck.start\run()' > "$work/program.lm2"
"$tool" "$docs/../validation/native/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
"${CC:-tcc}" $CFLAGS -std=c99 -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
LC_ALL=${LMX_TEST_UTF8:-C.UTF-8} "$work/bin/lmx" || { rc=$?; echo "window check failed at $rc" >&2; exit "$rc"; }
