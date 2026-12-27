#!/bin/sh
# Build the adapter once. Each original fixture runs in a fresh directory
# without access to any previous case's files.
set -eu
[ "$#" -eq 2 ] || { echo 'oldkit.sh TOOL OUTPUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
old=dev/mixa_sandbox/lmx_commander
out=$(realpath -m "$2")
src=$out/lower
sh lmx-dev/libraries/check/build.sh "$1" "$src" 'OldKit.start\run()' \
    "$here/../host.lm2" "$here/../rewrite.lm2" "$here/oldkit_code.lm2" "$here/oldkit.lm2"
cp "$here/oldkit_linux.h" "$here/oldkit_abi.h" "$old/mixa_dir.h.lm1" "$old/mixa_fileio.h.lm1" "$src/"
mkdir "$src/tests"
for name in selection selection_walk copy calculator_syntax; do
    cp "$old/mixa_$name.lm1" "$old/mixa_$name.h.lm1" "$src/"
    cp "$old/tests/mixa_${name}_selftest.lm1" "$src/tests/"
done
(cd "$src" && ./product/lmx)
mv "$src/november.h" "$src/"*_selftest.c "$out/"
cp "$here/cancel_after_write.c" "$out/"
for case in selection_selftest selection_walk_selftest copy_selftest calculator_syntax_selftest cancel_after_write; do
    gcc -std=gnu11 -fPIC -Werror -O1 "$out/$case.c" -o "$out/$case"
    (
        cwd=$(mktemp -d)
        trap 'rm -rf "$cwd"' EXIT
        cd "$cwd"
        if [ "$case" = cancel_after_write ]; then "$out/$case"; else "$out/$case" "$cwd"; fi
    )
done
