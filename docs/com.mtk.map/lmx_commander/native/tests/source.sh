#!/bin/sh
set -eu
[ "$#" -eq 1 ] || { echo 'usage: source.sh TOOL' >&2; exit 2; }
tool=$(realpath "$1")
port=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$port/../../../.." && pwd)
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
work=$(cd "$work" && pwd)
mkdir -p "$work/src/modules" "$work/bin"
cp "$port/../syntax.lm2" "$port/tests/source.lm2" "$work/src/modules/"
printf '%s\n' 'SourceCheck.main\run()' > "$work/program.lm2"
"$tool" "$port/../../validation/native/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
"${CC:-tcc}" $CFLAGS -std=c99 -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
"$work/bin/lmx"
