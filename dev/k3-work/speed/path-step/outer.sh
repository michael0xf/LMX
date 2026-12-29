# every shape of access from compiled code to a place outside its own Structure, in the C of a program that starts whole (kernel and program compiled)
f=$(ls -S /tmp/k3-coder-speed-judge-printed/root_owner_pointer/product/lmx.c /tmp/k3-coder-fast-jm232/generations/b/3/lmx.c 2>/dev/null | head -1); echo "$f"
for p in 'owner_above_to_ref_up' 'owner_to_ref_lmx_present' 'lm_h[0-9]' 'lm_point' 'lm_held' 'lm_top' 'lm_yw' 'lm_context\|lm_ctx' 'view_frame\|lm_frame' 'lm_field_[0-9]*_call' 'lm_place'; do
  n=$(grep -c "$p" "$f"); echo "== $p: $n lines"; grep -m2 "$p" "$f" | cut -c1-200 | sed 's/_[0-9a-f]\{16\}//g'; done
