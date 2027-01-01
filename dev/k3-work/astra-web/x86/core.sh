#!/bin/sh
# Produce a local Tool from src for the x86 port, leaving the accepted seed
# and src/ alone. The second translation updates the writer stamp for splicing.
set -eu
[ "$#" = 1 ] || { echo "usage: core.sh OUT_DIR" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
mkdir -p "$1"
out=$(cd "$1" && pwd)
cd "$root"
work=$(mktemp -d "$out/.host.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
ulimit -s 65536
compile() {
    "${HOSTCC:-gcc}" -std=c99 -D_GNU_SOURCE -pthread -Werror -O0 \
        "$1/lmx.c" -latomic -lm -o "$1/lmx"
}
src=$work/src
python3 -B "$root/tools/platforms/lmx_sources.py" --host "$src"
mkdir "$work/seed"
cp seed/linux/lmx.c seed/linux/lmx.lmx "$work/seed/"
compile "$work/seed"
tool=$work/seed/lmx
for name in first host; do
    mkdir "$work/$name"
    "$tool" "$src/recipe.lm2" "$src" "$src/tool.lm2" "$work/$name"
    compile "$work/$name"
    tool=$work/$name/lmx
done
cmp "$work/first/lmx.lmx" "$work/host/lmx.lmx"
cmp "$work/first/lmx.build" "$work/host/lmx.build"
# No target may reintroduce the fixed size or signedness of time_t.
if grep -q 'typedef char lm_check_time_t_' "$work/host/lmx.c"; then
    echo 'The host still imposes a time_t layout' >&2
    exit 1
fi
mkdir -p "$out/host"
cp "$work/host"/lmx* "$out/host/"
