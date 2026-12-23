S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/855982031723/scratchpad/step1
B=/tmp/k3-fifth-whole; rm -rf $B /tmp/k3-coder-fifth-whole /tmp/k3-coder-fifth-wholeacc; mkdir -p $B
cd /mnt/c/Nyasha_Planet/LMX
git archive 06613c4ca lmx-dev tests html docs tools seed | tar -x -C $B
sh $S/overlay.sh $B
cd $B
echo "base $(git -C /mnt/c/Nyasha_Planet/LMX log -1 --format=%h 06613c4ca), tool of $(cat /home/mtk/k3-tool/COMMIT)"
uptime
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx bash tools/lmx_dev/generations_wsl.sh $B /tmp/k3-coder-fifth-whole 2>&1 | grep -E "===|---|product|GENERATIONS|not written|refused|error" | cut -c1-200
[ -x /tmp/k3-coder-fifth-whole/b/3/lmx ] || exit 2
