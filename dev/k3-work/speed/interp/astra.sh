I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; S=/tmp/k3-opus-svc219; A=$S/out/help/astra; M=/tmp/k3-speed-astra; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; TL="$T/usr/lib/x86_64-linux-gnu/tcc"
rm -rf "${M:?}"; mkdir -p $M; cp $A/product/lmx.c $A/product/lmx.lmx $M/
export HERE=$S/tree/tools/lmx_dev; . $HERE/packages.sh; . $HERE/target_row.sh; lmx_target /home/mtk/k3-tool/lmx.build /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; packages_apply $A/rows
$T/usr/bin/tcc -g -B$TL $CFLAGS -o $M/lmx $M/lmx.c $A/objects/*.o $LIBS >$M/cc 2>&1 || { head -5 $M/cc; exit 1; }
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"probe","version":"1"}}}' > $M/in
export LMX_MCP_ROOT=$S/tree; wc -c $M/lmx.lmx
for i in 1 2 3; do /usr/bin/time -f "user %U sys %S elapsed %e maxKiB %M" $M/lmx <$M/in >$M/out 2>$M/err; echo "exit $?"; tail -1 $M/err; done; head -c 200 $M/out; echo
python3 -I $I/astra.py 30 $M/lmx <$M/in
rm -rf "${M:?}"; uptime
