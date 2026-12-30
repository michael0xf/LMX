#!/bin/sh
# Translate Commander panels and the shared L2 event loop with the host Tool.
set -eu
[ "$#" = 2 ] || { echo 'usage: generate.sh HOST_TOOL OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
src=$root/docs/com.mtk.map/lmx_commander
tool=$1
mkdir -p "$2"
out=$(cd "$2" && pwd)
dir=$(mktemp -d "$out/.panels.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$dir/modules"
cp "$src/list.lm2" "$src/shell.lm2" "$here/panels.lm2" "$dir/modules/"
{
    printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' '    product: "lmx.c"'
    cat "$here/../targets.lm2"
    printf '%s\n' '    checks:'
} >"$dir/recipe.lm2"
printf '%s\n' 'Panels.app\run()' >"$dir/program.lm2"
"$tool" "$dir/recipe.lm2" "$dir" "$dir/program.lm2" "$out"
