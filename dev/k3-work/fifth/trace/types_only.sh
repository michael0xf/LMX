# inside WSL: types_arenas over main + my folder, plain and with LMX_POISON_FREED
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree; A=/tmp/k3-coder-fifth-types
rm -rf $A; printf 'types_arenas\ttypes_arenas.lm2\tTypesArenas\\run\t0\n' > /tmp/k3-fifth-types.tsv
[ -d $T/tests ] || git -C $R archive $(head -1 $R/dev/k3-work/fifth/BASE | tr -d '\r') tests | tar -x -C $T
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $A --jobs 1 --table /tmp/k3-fifth-types.tsv types_arenas 2>&1 | grep -E "types_arenas|REFUSED|==="
M=$(cd $T && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
(cd $T && LMX_POISON_FREED=1 LMX_KERNEL_TEST_ROOT=$T LMX_KERNEL_TEST_MODULES="$M" LMX_KERNEL_TEST_CASE=types_arenas timeout 300 $A/types_arenas/product/lmx >/dev/null 2>&1; echo "poisoned exit $?")
