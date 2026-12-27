# one row, by the built tool with the patch and by the tool without it (the shared one over a tree without the patch), three times each
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-lt-tree; U=/tmp/k3-speed-lt0-tree; C=${1:-thread_of_read_graph}
rm -rf "${U:?}" /tmp/k3-coder-speed-one; cp -r $T $U; (cd $R && git show origin/main:lmx-dev/kernel-3/kernel/arrays.lm2) > $U/lmx-dev/kernel-3/kernel/arrays.lm2
for p in owner-active array-forms reader-doors array-group block-computed list-elements field-read path-read; do python3 -I $R/dev/k3-work/texts/$p/apply.py $U/lmx-dev/kernel-3/kernel >/dev/null 2>&1; done 
cd $U; rm -rf lmx-dev/kernel-3/kernel; mkdir -p lmx-dev/kernel-3/kernel; (cd $R && git show origin/main:lmx-dev/kernel-3/kernel | tail -n +3 | while read f; do git show origin/main:lmx-dev/kernel-3/kernel/$f > $U/lmx-dev/kernel-3/kernel/$f; done)
for p in owner-active array-forms reader-doors array-group block-computed list-elements field-read path-read; do python3 -I $R/dev/k3-work/texts/$p/apply.py $U/lmx-dev/kernel-3/kernel >/dev/null 2>&1; done
for i in 1 2 3; do
  for k in with without; do
    if [ $k = with ]; then tree=$T; tool=/tmp/k3-coder-fast-speed-lt/generations/b/3/lmx; else tree=$U; tool=/home/mtk/k3-tool/lmx; fi
    rm -rf /tmp/k3-coder-speed-one; bash $tree/tools/lmx_dev/acceptance_by_tool_wsl.sh $tree $tool /tmp/k3-coder-speed-one --jobs 1 $C >/dev/null 2>&1
    printf '%s %s: ' $i $k; awk -F'\t' -v c=$C '$1==c {print $2}' /tmp/k3-coder-speed-one/results.tsv
  done
done
rm -rf /tmp/k3-coder-speed-one
