I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-start; ulimit -s 524288; C=/tmp/k3-speed-others/static_rules/s
echo "== the tool's start"; python3 -I $I/lib.py 30 1 $M/b/lmx $C/recipe.lm2 $C $C/program.lm2 $M/o
for c in book_e120 book_e121; do echo "== $c"; (cd /tmp/k3-speed-others/tree && LMX_KERNEL_TEST_ROOT=$PWD LMX_KERNEL_TEST_MODULES=$PWD/lmx-dev/kernel-3 python3 -I $I/lib.py 30 0 /tmp/k3-speed-others/$c/o/lmx); done
