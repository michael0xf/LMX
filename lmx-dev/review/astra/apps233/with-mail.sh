#!/usr/bin/env bash
# Build the combined source tree for the application checks in a new directory.
set -euo pipefail
if [[ $# != 1 ]]; then echo "Usage: bash $0 NEW_DIRECTORY" >&2; exit 2; fi
repo=$(git rev-parse --show-toplevel)
here=$(cd "$(dirname "$0")" && pwd)
mail="$here/../mail"
bash "$here/assemble.sh" "$1"
tree=$(cd "$1" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -I "$here/adapt-timers.py" "$tree" "$mail/timers.patch" > "$work/timers.patch"
git -C "$repo" show 771ede25c3d8dd51f2d461950c5aa35b284e710b:dev/k3-work/mac-numbers/rowstore/apply.py > "$work/rowstore.py"
cd "$tree"
export GIT_CEILING_DIRECTORIES="$(dirname "$tree")"
git apply "$mail/gate.patch"
git apply "$mail/post.patch"
git apply "$work/timers.patch"
git apply "$mail/handoff.patch"
git apply "$mail/../collection/collection.patch" "$mail/../collection/sljit-places.patch"
python3 -I "$work/rowstore.py" "$tree"
git apply "$here/emit-storage.patch"
python3 "$mail/check-boundary.py" lmx-dev/kernel-3/kernel
