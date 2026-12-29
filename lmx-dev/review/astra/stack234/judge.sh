#!/usr/bin/env bash
# Separate modifier variants from the cases in main. Neither input table is edited.
set -euo pipefail
[[ $# = 3 ]] || { echo "usage: bash $0 PREPARED TOOL NEW_TMP_DIRECTORY" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
work=$(realpath "$1")
tool=$(realpath "$2")
out=$(realpath -m "$3")
mkdir "$out"
k=lmx-dev/kernel-3
mkdir -p "$out/alternate/$k"
cp -R "$work/tree/$k/kernel" "$work/tree/$k/recipe.lm2" "$out/alternate/$k/"
cp -R "$work/beside/$k/programs" "$out/alternate/$k/"
mkdir "$out/alternate/$k/tests"
guard="$here/../collection/turns/check-guard.sh"
bash "$guard" "$root" "$out/alternate" "$tool" "$work/beside.tsv" "$out/marks" \
    merge_retain_beside merge_held_twice merge_held_twice_beside
bash "$guard" "$root" "$work/tree" "$tool" "$work/judge.tsv" "$out/collector" \
    each_over_turn leap_over_run idle_l11
