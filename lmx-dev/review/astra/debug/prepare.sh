#!/bin/bash
# Run after collection/turns/prepare.sh on a private, unpatched copy.
set -euo pipefail
[[ $# = 1 ]]
prepared=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
cd "$prepared/tree"
k=lmx-dev/kernel-3
test -f "$prepared/cases.tsv"
git apply --check "$here/debug.patch"
# reader_check reads its 1,083 source records from the root tests directory.
git -C "$(git -C "$here" rev-parse --show-toplevel)" archive 7a222fa51 tests/parser | tar -xf -
git apply "$here/debug.patch"
for name in map elements matrix breaks recursive pause; do
    target="$k/tests/debug_$name.lm2"
    cp "$here/cases/$name.lm2" "$target"
    case "$name" in
        map) entry='CheckMap\run' ;;
        elements) entry='Test\run' ;;
        *)
            printf '\n' >> "$target"
            cat "$here/cases/driver.lm2.in" >> "$target"
            entry='Test\run'
            ;;
    esac
    printf 'debug_%s\tdebug_%s.lm2\t%s\t0\tDebugger %s\n' "$name" "$name" "$entry" "$name" >> "$prepared/cases.tsv"
done
