# a copy of join228 (only read) and the same with asked, waiting, carried: generations of both; Mix's forms; translate_cost of the four products
R=/mnt/c/Nyasha_Planet/LMX; J=/mnt/c/Nyasha_Planet/worktrees/join228; S=$R/dev/k3-work/speed; G=/tmp/k3-coder-fast-speed-j227/generations/b/3; ulimit -s 524288
A=/tmp/k3-speed-228a; B=/tmp/k3-speed-228b
rm -rf "${A:?}" "${B:?}" /tmp/k3-coder-fast-speed-228a /tmp/k3-coder-fast-speed-228b; mkdir -p $A; (cd $J && tar -c --exclude=.git .) | tar -x -C $A; cp -r $A $B
for f in asked waiting carried; do echo "== $f"; python3 -I $S/$f/apply.py $B/lmx-dev/kernel-3/kernel || exit 1; done
for k in a b; do T=/tmp/k3-speed-228$k
  bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-228$k $T $G data_rows callback running layout_alias >/dev/null 2>&1
  L=/tmp/k3-coder-fast-speed-228$k/log; i=0; sleep 20; while [ $i -lt 150 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
  echo "== $k"; grep -E "GENERATIONS|FAST-DONE|=== [0-9]|not written" $L | cut -c1-200; grep -q "GENERATIONS EQUAL" $L || exit 1
done
