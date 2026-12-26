#!/bin/sh
# mkwrap.sh <group> <folder of the examples, from docs/spec> < table of `case invoke expected file` : the wrappers of the cases
# whose recorded answer is one int that a call without arguments returns, and their tasks file.
set -u
G=$1; D=$2; HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$HERE/cases/$G"
printf '# case\twrapper\tfiles (from docs/spec)\n' > "$HERE/cases/$G.tsv"
while read -r id invoke expected files; do
    printf 'ZProbe:\n    return: int\n    run:\n        if: %s != %s\n            return: 1\n        return: 0\n' "$invoke" "$expected" > "$HERE/cases/$G/$id.lm2"
    all=; for f in $files; do all="$all${all:+ }$D/$f"; done
    printf '%s\tcases/%s/%s.lm2\t%s\n' "$id" "$G" "$id" "$all" >> "$HERE/cases/$G.tsv"
done
