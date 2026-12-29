#!/bin/bash
# From the root, using a tool built on the sources under PREPARED/tree.
set -eu
[[ $# = 3 ]]
here=$(cd "$(dirname "$0")" && pwd)
prepared=$(realpath "$1")
cases=(debug_slice debug_finished debug_live debug_map debug_elements debug_matrix debug_breaks debug_recursive debug_pause)
cases+=(reader_check reader_doors reader_heads_on_a_line reader_heads_code reader_head_pointer_array from_lmx_after_refusal)
cases+=(control_calls_c04 control_calls_c20 control_calls_c21 interpreter_standing interpreter_pending_turn turn_idle_drop)
bash "$here/../collection/turns/check-guard.sh" "$PWD" "$prepared/tree" "$2" "$prepared/cases.tsv" "$3" "${cases[@]}"
