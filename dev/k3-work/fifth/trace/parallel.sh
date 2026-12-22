# inside WSL: the parallel-parsers case with the Reader (trace/parser_parallel.lm2) over main + my folder
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree
rm -rf /tmp/k3-coder-fifth-par
cp $R/dev/k3-work/fifth/trace/parser_parallel.lm2 $T/lmx-dev/kernel-3/tests/ || exit 2
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx /tmp/k3-coder-fifth-par --jobs 1 parser_parallel 2>&1 | grep -E "parallel|==="
TC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr; D=/tmp/k3-coder-fifth-par/parser_parallel/product
python3 -I $R/dev/k3-work/fifth/trace/canon_trace.py $D/lmx.c $D/canon.c || exit 3
$TC/bin/tcc -B$TC/lib/x86_64-linux-gnu/tcc -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -g -bt32 -o $D/lmx_c $D/canon.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -pthread 2>&1 | head -5
M=$(cd $T && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
cp $D/lmx $D/lmx.orig; cp $D/lmx_c $D/lmx
(cd $T && LMX_KERNEL_TEST_ROOT=$T LMX_KERNEL_TEST_MODULES="$M" LMX_KERNEL_TEST_CASE=parser_parallel timeout 600 $D/lmx 2>&1 | grep -v "^  " | head -60; echo done)
