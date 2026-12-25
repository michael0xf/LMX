#!/bin/sh
# Version 3 of array-count over kernel 218, from the repository root (sh dev/k3-work/mac-haiku/array-count/chain218_gen.sh).
# 1. the generations of the patched 218 copy, from the first-generation tool built from the 218 seed (build/mac-haiku/tool218/lmx);
# 2. the duplicate check of the refusal sentence on three own rows, only when the generations are equal;
# 3. the rows over the fixed point (product 2): the own rows and 47 neighbours in three parts, the six variants, the 21 designed rows.
# Every step waits in the memory window of its own. Status and logs: build/mac-haiku/array-count/chain218/. Case folders are removed
# as their results are read (neighbours.py), so the build folder does not grow with the runs.
A=build/mac-haiku/array-count
C=$A/chain218
W="python3 -B dev/k3-work/texts/window/window.py run"
TOOLP=$A/gen218/b/3/lmx
mkdir -p "$C"

$W --jobs 1 --minutes 20 --mib 400 "mac-haiku: array-count v3 on 218: generations from the 218 seed" -- python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/tool218/lmx "$A/k218" "$A/gen218" > "$C/gen.log" 2>&1
echo "generations exit $?" > "$C/status"
if ! grep -q "=== GENERATIONS EQUAL" "$C/gen.log"; then
  echo "generations not equal: no duplicate check and no rows" >> "$C/status"
  exit 1
fi

$W --jobs 1 --minutes 10 --mib 400 "mac-haiku: array-count v3 on 218: duplicate check" -- env TOOL="$TOOLP" KERNEL="$A/k218" OUT="$A/dup218" python3 -B dev/k3-work/mac-haiku/array-count/dup_check.py ac_five_for_six ac_open_three_five ac_seven_for_six > "$C/dup.log" 2>&1
echo "duplicate check exit $?" >> "$C/status"

$W --jobs 1 --minutes 25 --mib 400 "mac-haiku: array-count v3 on 218: own rows and neighbours, part 1" -- env TOOL="$TOOLP" KERNEL="$A/k218" OUT="$A/nb218-1" python3 -B dev/k3-work/mac-haiku/array-count/neighbours.py ac_open_three_five ac_five_for_six ac_seven_for_six ac_six_for_six ac_nested_written ac_assign_five ac_assign_six array_count_interpreter array_flat_six array_run_length_same array_run_length_short array_shape_parted array_result array_fill array_block_copy array_literal array_input array_declared_from_array > "$C/nb1.log" 2>&1
echo "rows part 1 exit $?" >> "$C/status"

$W --jobs 1 --minutes 25 --mib 400 "mac-haiku: array-count v3 on 218: neighbours, part 2" -- env TOOL="$TOOLP" KERNEL="$A/k218" OUT="$A/nb218-2" python3 -B dev/k3-work/mac-haiku/array-count/neighbours.py array_resized array_grown array_list_self group_arrays group_arrays_mixed array_pointer array_pointer_refused array_pointer_null array_other_type char_array_text dl_07_dyn_longer dl_08_dyn_shorter dl_09_dyn_empty dl_10_2d_open_six dl_12_2d_same dl_13_2d_flat_six dl_17_dyn_assign_two dl_18_dyn_assign_five > "$C/nb2.log" 2>&1
echo "rows part 2 exit $?" >> "$C/status"

$W --jobs 1 --minutes 25 --mib 400 "mac-haiku: array-count v3 on 218: neighbours, part 3" -- env TOOL="$TOOLP" KERNEL="$A/k218" OUT="$A/nb218-3" python3 -B dev/k3-work/mac-haiku/array-count/neighbours.py in_07_2d_same in_08_2d_flat_six in_15_open_2d_from_six overflow_declared over_limit_declared arrays local_array_init array_of_structures array_assign type_array_element type_array_formal array_computed array_longlong_from_long group_pointer_takes_array array_links_copy array_of_model_pointers arrays_control array_literal_call_and array_literal_call_loop > "$C/nb3.log" 2>&1
echo "rows part 3 exit $?" >> "$C/status"

$W --jobs 1 --minutes 15 --mib 400 "mac-haiku: array-count v3 on 218: six variants" -- env TOOL="$TOOLP" KERNEL="$A/k218" TABLE=dev/k3-work/mac-haiku/array-count/VARIANTS-ROWS.tsv OUT="$A/var218" python3 -B dev/k3-work/mac-haiku/array-count/neighbours.py v01_fixed1_five_for_six v02_fixed1_six_for_six v03_1x6_five v04_3x2_five v05_3x2_six v06_fixed1_seven_for_six > "$C/var.log" 2>&1
echo "variants exit $?" >> "$C/status"

$W --jobs 1 --minutes 25 --mib 400 "mac-haiku: array-count v3 on 218: designed rows" -- env TOOL="$TOOLP" KERNEL="$A/k218" TABLE=dev/k3-work/mac-haiku/array-count/ADVERSARIAL-ROWS.tsv OUT="$A/adv218" python3 -B dev/k3-work/mac-haiku/array-count/neighbours.py decl_nested_rows_2x3_accept decl_value_extent_2x3_flat_six_accept decl_value_extent_2x3_flat_five_refuse decl_open_first_3_flat_six_accept decl_open_first_3_flat_five_refuse decl_fixed_4_flat_four_accept decl_fixed_4_flat_three_refuse assign_2x3_written_six_legal assign_2x3_written_five_refused assign_2x3_from_declared_six_legal assign_2x3_from_declared_five_refused assign_open3_written_six_legal assign_open_flat_written_five_legal assign_open3_written_five_refused bound_fn_result_six_assign bound_open_axes_source_six_assign bound_written_double_six_spelled bound_char_text_assign_length bound_decl_five_refused bound_assign_seven_refused bound_named_five_refused > "$C/adv.log" 2>&1
echo "designed exit $?" >> "$C/status"

echo "chain done" >> "$C/status"
