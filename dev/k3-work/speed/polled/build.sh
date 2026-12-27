# origin/main's kernel + the join of 224 + mac-opus' four parts + polled/apply.py, through the generations
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-pl-tree; H=$(cd $R && git rev-parse origin/main)
rm -rf "${T:?}"; mkdir -p $T; cd $R; git archive $H -o $T/x.tar lmx-dev tools seed third_party
tar -x -C $T -f $T/x.tar; rm $T/x.tar; echo "BASE $H"
cp $R/dev/k3-work/opus/join224/kernel/*.lm2 $T/lmx-dev/kernel-3/kernel/
for p in field-read path-read pointer-index storage-once; do python3 -I $R/dev/k3-work/texts/$p/apply.py $T/lmx-dev/kernel-3/kernel >/dev/null || exit 1; done
python3 -I $R/dev/k3-work/speed/listtree/apply.py $T/lmx-dev/kernel-3/kernel >/dev/null || exit 1
[ "${1:-}" = base ] || python3 -I $R/dev/k3-work/speed/polled/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
rm -rf /tmp/k3-coder-fast-speed-pl
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-pl $T - data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-pl/log; i=0; sleep 20; while [ $i -lt 90 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|not written|^--- product|refus|error" $L | cut -c1-250 | head -20
