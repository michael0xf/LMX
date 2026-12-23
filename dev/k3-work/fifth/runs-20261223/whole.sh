S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/855982031723/scratchpad/step1
B=/tmp/k3-fifth-whole; rm -rf $B /tmp/k3-coder-fifth-whole /tmp/k3-coder-fifth-wholeacc; mkdir -p $B
cd /mnt/c/Nyasha_Planet/LMX
git archive a707d4970 lmx-dev tests html docs tools seed | tar -x -C $B
sh $S/overlay.sh $B
cd $B
echo "base $(git -C /mnt/c/Nyasha_Planet/LMX log -1 --format=%h a707d4970), tool of $(cat /home/mtk/k3-tool/COMMIT)"
uptime
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx bash tools/lmx_dev/generations_wsl.sh $B /tmp/k3-coder-fifth-whole 2>&1 | grep -E "===|---|product|GENERATIONS|not written|refused|error" | cut -c1-200
[ -x /tmp/k3-coder-fifth-whole/b/3/lmx ] || exit 2
bash tools/lmx_dev/acceptance_by_tool_wsl.sh $B /tmp/k3-coder-fifth-whole/b/3/lmx /tmp/k3-coder-fifth-wholeacc --jobs 8 2>&1 | grep -v "| PASS" | tail -60 | cut -c1-220
uptime
