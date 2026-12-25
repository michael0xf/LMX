# the three products of family_types in turn, under one load: main's tool 217, my base build, the mend
M=/tmp/k3-speed-istp; ulimit -s 524288
ls -l $M/t217/o/lmx $M/base/o/lmx $M/tree/o/lmx | awk '{print $5, $9}'
for i in 1 2 3; do for t in t217 base tree; do (cd $M/tree/tree && LMX_KERNEL_TEST_ROOT=$PWD LMX_KERNEL_TEST_MODULES=$PWD/lmx-dev/kernel-3 /usr/bin/time -f "$t user %U maxKiB %M" $M/$t/o/lmx >/dev/null); done; done 2>&1
cmp $M/t217/o/lmx.lmx $M/base/o/lmx.lmx >/dev/null && echo "lmx.lmx t217=base" || echo "lmx.lmx differ t217 base"; cmp $M/t217/o/lmx.c $M/base/o/lmx.c >/dev/null && echo "C t217=base" || echo "C differ t217 base"
uptime
