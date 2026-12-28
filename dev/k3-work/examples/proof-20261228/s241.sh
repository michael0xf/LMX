#!/bin/sh
# the proof of the Array signs (array-operators) over 230 with the three parts already delivered: generations, the Array rows on both roads, neighbours,
# the rows of 230 and 231, and a sample of the table's Array rows by the real acceptance
cd /Users/mtk0xf/nyahska_planet/git/LMX; R=$PWD; S=/private/tmp/claude-501/s/301900303157/scratchpad; A=$R/build/examples/s241; rm -rf $A build/examples/s241g; mkdir -p $A
export LMX_PREPARE=$HOME/.cache/lmx/prepare/87d748e0a6cbf379/prepare-program
CC='cc -O1 -w -pthread -D_GNU_SOURCE -DMAC_OS_X_VERSION_MIN_REQUIRED=110000 -include'
SHIM=$R/dev/k3-work/mac/mac_shim.h
FIRST=$R/build/mac/g230/3/lmx sh $S/gen1b.sh build/examples/s241g dev/k3-work/examples/inner-declaration-231/apply.py dev/k3-work/examples/type-path/apply.py dev/k3-work/examples/actual-assign-interp/apply.py dev/k3-work/examples/array-operators/apply.py > $A/g.log 2>&1 || { tail -12 $A/g.log | cut -c1-220; exit 1; }
K=$R/build/examples/s241g/1/sources
$CC $SHIM -o $A/lmx1 $R/build/examples/s241g/1/lmx.c 2> $A/cc.log || { head -5 $A/cc.log; exit 1; }
for f in lmx.lmx lmx.c lmx.build; do cp $R/build/examples/s241g/1/$f $A/$(echo $f | sed 's/^lmx/lmx1/') 2>/dev/null; done
mkdir -p $A/g2; ( cd $A/g2 && $A/lmx1 $K/recipe.lm2 $K $K/tool-program.lm2 $A/g2 > run.out 2> run.err ) || { grep -a -v '^ *$' $A/g2/run.out | head -6; exit 1; }
$CC $SHIM -o $A/g2/lmx $A/g2/lmx.c 2> $A/cc2.log || { head -5 $A/cc2.log; exit 1; }
mkdir -p $A/g3; ( cd $A/g3 && $A/g2/lmx $K/recipe.lm2 $K $K/tool-program.lm2 $A/g3 > run.out 2> run.err )
cmp -s $A/g2/lmx.c $A/g3/lmx.c && echo "generations 2 and 3 equal" || echo "generations DIFFER"
echo "graph prototypes in the C: $(grep -c 'prototype .* graph\*/' $A/g2/lmx.c)"
T=$A/g2/lmx; echo "tool of generation 2: $(date +%T)"
mkdir -p $A/K; cp -R $K/. $A/K/
cp dev/k3-work/examples/rows-232-arrays/programs/*.lm2 dev/k3-work/examples/rows-230/programs/*.lm2 dev/k3-work/examples/rows-231/programs/*.lm2 $A/K/programs/
grep -v '^#' dev/k3-work/examples/ACCEPTANCE-ROWS-232-ARRAYS.tsv > $A/a.tsv
echo "== Array rows: $(grep -c . $A/a.tsv)"; WDIR=$A/wa T=$T K=$A/K ROWS=$A/a.tsv sh $S/cases228.sh 2>/dev/null
echo "== neighbours"; WDIR=$A/w T=$T K=$A/K ROWS=$S/rows_lib.tsv sh $S/cases228.sh 2>/dev/null
cat dev/k3-work/examples/ACCEPTANCE-ROWS-230.tsv dev/k3-work/examples/ACCEPTANCE-ROWS-231.tsv | grep -v '^#' > $A/r.tsv
echo "== rows of 230 and 231: $(grep -c . $A/r.tsv)"; WDIR=$A/w2 T=$T K=$A/K ROWS=$A/r.tsv sh $S/cases228.sh 2>/dev/null
mkdir -p $A/gen/3; cp -R $A/g2/. $A/gen/3/; cp -R $K $A/gen/sources
echo "== a sample of the table's Array rows"
( unset LMX_PREPARE; sh dev/k3-work/mac/mac_acceptance.sh $A/gen $A/out --jobs 2 arrays walk_random_s2_negative_control squares pointer_family arrays_growth_int_m07 array_input array_run_length_short array_block_copy array_list_self group_fill array_literal_call_loop decimal_case_array type_given_back each_by_value interpreter_forms l2_gap_element signature_array_result_wrapped ac_open_three_five index_kept interpreter_sys_array_fixed array_owner_store interpreter_array_places array_scope_store array_changed_in_call array_length_number array_field_of_field array_elements_declared array_list_behind array_address_actual quoted_array admit_array_model_bare rule_s0113_01b rule_s1990_01a reader_head_pointer_array rule_s2097_01b rule_s2095_01b sys_fixed_capacity sig_array_pointer_differs array_group_twice array_group_scalar rule_s2426_01b copy_mid copy_zero_step storage_longer_between yield_letters_interpreted ro_frame fr_calls root_worker_array entry_lmx_model_array bare_array_result array_address_translate pointer_input_field_length record_array slice_clipped array_queries_letter_null array_automatic math_linear_vector library_path_own_letter array_flat_alias yield_each_gc  2>&1 | grep -v ' | PASS$' | tail -10 | cut -c1-240 )
rm -rf build/examples/s241g $A
