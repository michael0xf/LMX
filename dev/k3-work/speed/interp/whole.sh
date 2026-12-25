# the whole run of one row by the interpreter: $1 = profile | memory, $2 = case
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-interp; c=$2; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
export LMX_KERNEL_TEST_ROOT=$D/tree LMX_KERNEL_TEST_MODULES=$D/tree/lmx-dev/kernel-3
cd $D/tree
if [ $1 = profile ]; then python3 -I $R/dev/k3-work/speed/interp/first.py 2400 $D/$c/o/lmx > $D/$c/profile.txt 2>&1
else cp $D/$c/o/lmx.lmx $D/$c/m.lmx; python3 -I $R/dev/k3-work/speed/memory/who.py $D/$c/o/lmx.c $D/$c/m.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/$c/m $D/$c/m.c $A -lm || exit 1
  /usr/bin/time -f "user %U elapsed %e maxKiB %M" timeout 2400 $D/$c/m > $D/$c/mout 2>$D/$c/merr; echo "exit $?"; fi
