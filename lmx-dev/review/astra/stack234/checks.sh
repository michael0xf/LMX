#!/usr/bin/env bash
# Recheck build-time test: refusals, successful launches and the previous landing cases.
set -euo pipefail
[[ $# = 3 ]] || { echo "usage: bash $0 PREPARED TOOL NEW_TMP_DIRECTORY" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
work=$(realpath "$1")
tool=$(realpath "$2")
out=$(realpath -m "$3")
mapfile -t rows < <(awk -F '\t' '$1 ~ /^(test_|refused_test_|satisfies_test_throws|stored_test_data$)/ {print $1}' "$work/cases.tsv")
[[ -n ${rows[0]:-} ]] || { echo "No build checks in $work/cases.tsv" >&2; exit 2; }
bash "$here/check.sh" "$work" "$tool" "$out" "${rows[@]}" \
    record_turn record_turn_letter record_twice post_main operator_read_interp \
    debug_slice interpreter_models_turn turn_idle_drop
