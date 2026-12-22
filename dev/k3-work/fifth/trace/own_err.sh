# inside WSL: print the line of each error of the copy in the ownership product
D=/tmp/k3-coder-fifth-types/${C:-ownership}/product; T=/tmp/k3-fifth-tree; TC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
sed 's/(fields->error\[0\]) = \([0-9]\);/(tcc_backtrace("E %d source %p owner %p", __LINE__, (void *)source, (void *)owner), (fields->error[0]) = \1);/' $D/lmx.c > $D/dbg.c; sed -i "1i int tcc_backtrace(const char * fmt, ...);" $D/dbg.c; sed -i "/tcc_backtrace.*__LINE__, (void \*)source, (void \*)owner/{s/(void \*)owner/(void *)0/}" $D/dbg.c
# the reason of the null copy of a description
sed -i '/^static KernelLmx \* l_GraphTransfer_context_description_locali[0-9a-z_]*(KernelLmx \* context, KernelLmx \* description)$/,/^}/ s/^\( *\)return 0;/\1return fprintf(stderr, "L %d\\n", __LINE__), (KernelLmx *)0;/' $D/dbg.c
$TC/bin/tcc -B$TC/lib/x86_64-linux-gnu/tcc -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -g -bt16 -include stdio.h -o $D/dbg $D/dbg.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -pthread 2>&1 | head -3
M=$(cd $T && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
cp $D/dbg $D/lmx
cd $T && LMX_KERNEL_TEST_ROOT=$T LMX_KERNEL_TEST_MODULES="$M" LMX_KERNEL_TEST_CASE=${C:-ownership} timeout 300 $D/lmx 2>&1 | grep -v "^$" | head -40
