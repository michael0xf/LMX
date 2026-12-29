# 232L with apply.py: generations from the shared tool, then ten.sh and the old Mix (forms, storage) by the built tool
N=${1:?name}; [ ! -e /tmp/k3-coder-fast-$N ] || { echo "folder of $N is taken"; exit 1; }; R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/arrayret; T=/tmp/k3-$N-tree; mkdir -p /tmp/k3-$N; T=$(mktemp -d /tmp/k3-$N.XXXX)
(cd $R && git -c safe.directory='*' archive refs/opus/232L lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
mkdir -p $T/third_party; cp -r /mnt/c/Nyasha_Planet/worktrees/join232/third_party/. $T/third_party/ 2>/dev/null
find $T -type f \( -name '*.sh' -o -name '*.tsv' \) -exec sed -i 's/\r$//' {} +
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh $N $T /home/mtk/k3-tool data_rows callback > /tmp/k3-speed-$N-check.log 2>&1; grep -m3 -i "refus\|error\|already" /tmp/k3-speed-$N-check.log
L=/tmp/k3-coder-fast-$N/log; i=0; sleep 30; while [ $i -lt 400 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of" $L
G=/tmp/k3-coder-fast-$N/generations/b/3; export G
sh $R/dev/k3-work/speed/reader/ten.sh $G/lmx
cd /tmp/k3-opus-m8k; export CC=$PWD/tcc ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
for c in forms storage; do sh docs/com.mtk.map/validation/native/check_$c.sh $G/lmx > /tmp/k3-$N-$c.log 2>&1; echo "check_$c exit $?"; grep -v "part of a graph" /tmp/k3-$N-$c.log | tail -3 | cut -c1-200; done
