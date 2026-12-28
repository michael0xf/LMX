# 230 (be5e0b91d) with apply.py: generations; make_threads by the shared tool and by the mended one: callgrind total and lookup answers (the run's output)
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/copy; ulimit -s 524288; T=/tmp/k3-speed-cp-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-cp; mkdir -p $T
git -c safe.directory='*' -C $R archive be5e0b91d lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md | tar -x -C $T
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-cp $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-cp/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]" $L | cut -c1-100
sed -e 's#^R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-copy#R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-copy2#' -e 's#/home/mtk/k3-tool/#/tmp/k3-coder-fast-speed-cp/generations/b/3/#g' -e "s#archive be5e0b91d lmx-dev/kernel-3 lmx-dev/libraries tools third_party | tar -x -C \$W/tree#archive be5e0b91d lmx-dev/libraries tools third_party | tar -x -C \$W/tree; cp -r $T/lmx-dev/kernel-3 \$W/tree/lmx-dev/#" -e 's#k3-speed-copy.callgrind#k3-speed-copy2.callgrind#' $D/run.sh > /tmp/k3-speed-run2.sh
bash /tmp/k3-speed-run2.sh 2>&1 | grep -E "exit|total" ; rm -f /tmp/k3-speed-run2.sh
