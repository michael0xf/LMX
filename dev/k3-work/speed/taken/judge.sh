# the judges by the tool N: programs, libraries and the table from opus's worktree join232. judge.sh N
T=/tmp/k3-speed-$1-tree; J=/tmp/k3-tree-opus-t232s; OUT=/tmp/k3-coder-speed-judge-$1; rm -rf "${OUT:?}"
(cd $J && tar -c lmx-dev/kernel-3/programs lmx-dev/kernel-3/tests lmx-dev/libraries tools docs third_party) | tar -x -C $T
find $T/tools -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-$1/generations/b/3/lmx $OUT --jobs 4 fx_library_foldl_catch_all fx_library_names_count root_owner_write root_owner_read root_owner_array root_owner_pointer root_owner_shadow root_owner_nested library_path_split library_path_slice 2>&1 | grep -E "PASS|FAIL|=== |fx_lib|root_owner" | head -20
