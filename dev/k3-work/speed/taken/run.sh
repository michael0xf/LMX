# 232q with apply.py: generations from the shared tool, then the judges: the two fx library rows and the root_owner six
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/taken; N=${1:-taken}; T=/tmp/k3-speed-$N-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$N; mkdir -p $T
(cd $R && git -c safe.directory='*' archive refs/opus/232q lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
mkdir -p $T/third_party; cp -r /mnt/c/Nyasha_Planet/worktrees/join232/third_party/. $T/third_party/ 2>/dev/null
cp /mnt/c/Nyasha_Planet/worktrees/join232/lmx-dev/kernel-3/programs/fx_library_foldl_catch_all.lm2 $T/lmx-dev/kernel-3/programs/
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel $2 || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$N $T /home/mtk/k3-tool fx_library_foldl_catch_all fx_library_names_count root_owner_write root_owner_read root_owner_array root_owner_pointer root_owner_shadow root_owner_nested >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-$N/log; i=0; sleep 30; while [ $i -lt 400 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|PASS|FAIL|^=== |not written|refused|exit [1-9]" $L | head -30
