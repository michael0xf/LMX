# origin/main's kernel with mac-opus' parts over 223 (field-read, path-read and the six they lie over), through the generations
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-lt-tree; H=$(cd $R && git rev-parse origin/main)
rm -rf "${T:?}"; mkdir -p $T; cd $R; git archive $H -o $T/x.tar lmx-dev tools seed
tar -x -C $T -f $T/x.tar; rm $T/x.tar; echo "BASE $H"
for p in owner-active array-forms reader-doors array-group block-computed list-elements field-read path-read; do
  printf '%s: ' $p; python3 -I $R/dev/k3-work/texts/$p/apply.py $T/lmx-dev/kernel-3/kernel >$T/$p.log 2>&1; echo "exit $? $(tail -1 $T/$p.log | cut -c1-150)"
done
python3 -I $R/dev/k3-work/speed/listtree/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
rm -rf /tmp/k3-coder-fast-speed-lt
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-lt $T - data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-lt/log; i=0; sleep 20; while [ $i -lt 70 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|not written|^--- product" $L | cut -c1-200
