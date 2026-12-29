#!/usr/bin/env bash
# From the LMX checkout. The output must be a fresh directory, not the checkout.
set -euo pipefail
if [[ $# -ne 1 ]]; then echo "Usage: bash assemble.sh NEW_DIRECTORY" >&2; exit 2; fi
revision=25a5e7a8b839161663ae0e0546293b8fd4bb3939
repo=$(git rev-parse --show-toplevel)
git -C "$repo" cat-file -e "$revision^{commit}"
mkdir "$1"
out=$(cd "$1" && pwd)
inputs=$(mktemp -d)
trap 'rm -rf "$inputs"' EXIT
work=dev/k3-work
git -C "$repo" archive "$revision" lmx-dev/kernel-3 lmx-dev/libraries tools/layout_src.sh tools/lmx_dev \
    docs/spec/patterns/LMX_Fn_Receivers/src/failures.lmx | tar xf - -C "$out"
git -C "$repo" archive "$revision" "$work"/{opus/base232,sonnet/emit,sonnet/apply_native_rows.py,fifth/s1-texts,fifth/texts,fifth/steady-chunk,mac-sonnet/intern-find,examples/array-dot,texts/element-path,examples/group-expand,mac-haiku/axeswords,mac-numbers/ptrwords} | tar xf - -C "$inputs"
src="$inputs/$work"
cd "$out"
# Ignore an enclosing Git worktree. No index or files of the caller are updated.
GIT_CEILING_DIRECTORIES="$(dirname "$out")" git apply "$src/opus/base232/232.patch"
cp "$src/opus/base232/acceptance_cases-232.tsv" tools/lmx_dev/acceptance_cases.tsv
kernel="$out/lmx-dev/kernel-3/kernel"
python3 -I "$src/fifth/s1-texts/apply_all.py" "$out"
for part in mac-sonnet/intern-find examples/array-dot texts/element-path examples/group-expand; do
    python3 -I "$src/$part/apply.py" "$kernel"
done
(cd "$kernel/.." && python3 -I "$src/mac-haiku/axeswords/apply.py" --write)
python3 -I "$src/mac-numbers/ptrwords/apply.py" "$out"
printf '233 experiment from %s, before the mailbox changes, in %s\n' "$revision" "$out"
