# main's kernel with apply.py through the generations from the shared tool; then the start's instructions, both tools
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/reader; T=/tmp/k3-speed-reader-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-reader; mkdir -p $T
(cd $R && git -c safe.directory='*' archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
mkdir -p $T/third_party; cp -r /mnt/c/Nyasha_Planet/worktrees/join232/third_party/. $T/third_party/ 2>/dev/null
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-reader $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-reader/log; i=0; sleep 30; while [ $i -lt 400 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of" $L
bash $T/tools/lmx_dev/room_wsl.sh bash $R/dev/k3-work/speed/release231/start2.sh /home/mtk/k3-tool /tmp/k3-coder-fast-speed-reader/generations/b/3
