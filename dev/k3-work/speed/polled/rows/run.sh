# the three rows by both tools (base and pieces)
R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/polled/rows
for k in pl plb; do
  [ $k = pl ] && T=/tmp/k3-speed-pl-tree || T=/tmp/k3-speed-plb-tree
  cp $R/*.lm2 $T/lmx-dev/kernel-3/programs/; rm -rf /tmp/k3-coder-speed-rows
  bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-$k/generations/b/3/lmx /tmp/k3-coder-speed-rows --jobs 3 --table $R/table.tsv >/dev/null 2>&1
  echo "== $k"; grep -v "^#" /tmp/k3-coder-speed-rows/results.tsv
done
rm -rf /tmp/k3-coder-speed-rows
