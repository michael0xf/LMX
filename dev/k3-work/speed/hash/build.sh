# the tree of origin/main, with apply.py laid on it, through the generations: /tmp/k3-coder-fast-speed-hash
set -e
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-hash-tree; H=$(cd $R && git rev-parse origin/main)
rm -rf "${T:?}"; mkdir -p $T; cd $R; git archive $H -o $T/x.tar lmx-dev tools seed src 2>/dev/null || git archive $H -o $T/x.tar lmx-dev tools seed
tar -x -C $T -f $T/x.tar; rm $T/x.tar; python3 -I $R/dev/k3-work/speed/hash/apply.py $T/lmx-dev/kernel-3/kernel; echo "BASE $H"
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-hash $T - data_rows callback running layout_alias os_branch_signature address_other_layout_refused || true
grep -E "^--- product|GENERATIONS|PASS|FAIL|FAST-DONE|^===|error" /tmp/k3-coder-fast-speed-hash/log | head -30
