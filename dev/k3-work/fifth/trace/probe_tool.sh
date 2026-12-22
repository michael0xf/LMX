# inside WSL: the Reader's dumps of the sources listed in probe/list.txt, by the kernel's tool over main + my folder; to /tmp/k3-fifth-dumps.txt
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree; A=/tmp/k3-coder-fifth-probe; rm -rf $A
[ -d $T/tests ] || git -C $R archive $(head -1 $R/dev/k3-work/fifth/BASE | tr -d '\r') tests | tar -x -C $T
cp $R/dev/k3-work/fifth/probe/fifth_probe.lm2 $R/dev/k3-work/fifth/probe/list.txt $T/lmx-dev/kernel-3/tests/
cp $R/dev/k3-work/fifth/probe/c*.lmx $T/lmx-dev/kernel-3/tests/ 2>/dev/null
printf 'fifth_probe\tfifth_probe.lm2\tFifthProbe\\run\t0\n' > /tmp/k3-fifth-probe.tsv
LMX_PROBE_SOURCE=lmx-dev/kernel-3/tests/list.txt bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $A --jobs 1 --table /tmp/k3-fifth-probe.tsv fifth_probe 2>&1 | grep -E "fifth_probe|REFUSED|==="
cp $A/fifth_probe/run.out /tmp/k3-fifth-dumps.txt 2>/dev/null
