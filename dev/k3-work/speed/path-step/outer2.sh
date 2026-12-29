f=/tmp/k3-coder-fast-jm232/generations/b/3/lmx.c
grep -c "owner_index_to_ref_read" $f
grep -m3 "owner_above_to_ref_up_[0-9a-f]*(lm0_graph)->storage\|owner_above_to_ref_up_[0-9a-f]*(lm0_graph)" $f | grep -v "^static\|prototype" | sed 's/_[0-9a-f]\{16\}//g' | cut -c1-260
echo ---present; grep -m3 "owner_to_ref_lmx_present" $f | grep -v "^static\|prototype" | sed 's/_[0-9a-f]\{16\}//g' | cut -c1-260
echo ---held; grep -m4 "lm_held\b.*=\|lm_top\b.*=" $f | sed 's/_[0-9a-f]\{16\}//g' | cut -c1-200
echo ---hidden formals; grep -m4 "^static .*\*\* lm_[a-z_0-9]*, \|^static .*size_t \* lm_f, .*\* lm_" $f | sed 's/_[0-9a-f]\{16\}//g' | cut -c1-220
