S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/855982031723/scratchpad/step1
cd /mnt/c/Nyasha_Planet/LMX
for v in before after; do
    B=/tmp/k3-fifth-mem-$v; rm -rf $B /tmp/k3-coder-fifth-mem-$v; mkdir -p $B
    git -C /mnt/c/Nyasha_Planet/LMX archive 06613c4ca lmx-dev tests html docs tools | tar -x -C $B
    [ $v = after ] && sh $S/overlay.sh $B
    echo "=== $v: $(git -C /mnt/c/Nyasha_Planet/LMX log -1 --format=%h 06613c4ca), tool of $(cat /home/mtk/k3-tool/COMMIT)"
    ( cd $B && timeout 400 bash tools/lmx_dev/acceptance_by_tool_wsl.sh $B /home/mtk/k3-tool/lmx /tmp/k3-coder-fifth-mem-$v --jobs 1 pair printer parser_set 2>&1 | grep -E "\| " | cut -c1-200 )
    for c in pair printer parser_set; do
        ( cd $B && LMX_KERNEL_TEST_ROOT=$B /usr/bin/time -f "$v $c: exit %x, %M KiB, %e s wall, %U s user" timeout 200 /tmp/k3-coder-fifth-mem-$v/$c/product/lmx >/dev/null 2>/tmp/k3-fifth-mem-$v/$c.time )
        grep "^$v" /tmp/k3-fifth-mem-$v/$c.time
    done
done
uptime
