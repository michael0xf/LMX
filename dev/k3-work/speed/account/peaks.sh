# the guard at the peak of the kernel translating itself: j231b, then jg1 (names + fillers); each to its own file
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/account; T=/tmp/k3-tree-opus-j231b
for k in j231b jg1; do G=/tmp/k3-coder-fast-$k/generations/b/3; [ -x $G/lmx ] || { echo "no tool $k"; continue; }
  bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh bash $D/run.sh $G peak $T > /tmp/k3-speed-peak-$k.txt 2>&1; echo "$k done $(date +%H:%M)"; done
