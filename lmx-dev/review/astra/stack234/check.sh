#!/usr/bin/env bash
# A guarded subset, optionally restricted to named rows for repetition.
set -euo pipefail
[[ $# -ge 3 ]] || { echo "usage: bash $0 PREPARED TOOL NEW_TMP_DIRECTORY [ROW ...]" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
work=$(realpath "$1")
tool=$(realpath "$2")
dest=$(realpath -m "$3")
shift 3
if [[ $# = 0 ]]; then
    mapfile -t rows < "$work/selection"
    [[ -n ${rows[0]:-} ]] || { echo "No checks in $work/selection" >&2; exit 2; }
    set -- "${rows[@]}"
fi
bash "$here/../collection/turns/check-guard.sh" "$root" "$work/tree" "$tool" "$work/cases.tsv" "$dest" "$@"
