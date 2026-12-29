#!/usr/bin/env bash
# Run once in the separate output of stack234/prepare.sh, before build.sh.
set -euo pipefail
[[ $# = 1 ]] || { echo "usage: bash $0 PREPARED" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
work=$(realpath "$1")
cd "$work/tree"
k=lmx-dev/kernel-3
test -s "$work/cases.tsv"
test -s "$work/selection"
test ! -e "$k/tests/debug_compound.lm2"
git apply "$here/compound.patch"
cp "$here/debug_compound.lm2" "$k/tests/"
printf 'debug_compound\tdebug_compound.lm2\tTest\\run\t0\tEdit strings and fields of Array elements at a stop\n' >> "$work/cases.tsv"
echo debug_compound >> "$work/selection"
python3 "$here/../../mail/check-boundary.py" "$k/kernel"
