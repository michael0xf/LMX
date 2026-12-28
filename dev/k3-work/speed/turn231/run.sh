# join231 with apply.py (check variant and plain) through the generations; then the turn by the plain and the check tool
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed; J=/mnt/c/Nyasha_Planet/worktrees/join231
for k in tvc tv; do T=/tmp/k3-speed-$k-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$k; mkdir -p $T; (cd $J && tar -c lmx-dev/kernel-3 lmx-dev/libraries tools tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
  python3 -I $D/turn231/apply.py $T/lmx-dev/kernel-3/kernel $([ $k = tvc ] && echo check) || exit 1
  bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$k $T /tmp/k3-coder-fast-j231b/generations/b/3 data_rows callback >/dev/null 2>&1
  L=/tmp/k3-coder-fast-speed-$k/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; echo "$k $(grep -oE 'GENERATIONS [A-Z]+' $L)"
  [ -x /tmp/k3-coder-fast-speed-$k/generations/b/3/lmx ] || exit 1
  echo "== $k"; TOOL=/tmp/k3-coder-fast-speed-$k/generations/b/3/lmx TREE=$T bash $T/tools/lmx_dev/room_wsl.sh bash $D/turn231/turn2.sh | head -6
done
