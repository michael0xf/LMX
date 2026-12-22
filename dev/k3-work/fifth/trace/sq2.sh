# inside WSL: the whole acceptance over main + my folder, by the kernel's tool (no generations)
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree; rm -rf /tmp/k3-coder-fifth-pr
[ -d $T/tests ] || git -C $R archive $(head -1 $R/dev/k3-work/fifth/BASE | tr -d '\r') tests | tar -x -C $T
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx /tmp/k3-coder-fifth-pr --jobs 4 $(grep -v "^#" $T/tools/lmx_dev/acceptance_cases.tsv | cut -f1) 2>&1 | grep -E "FAIL|REFUSED|not built|==="
