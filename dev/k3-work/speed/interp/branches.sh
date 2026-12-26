# after docsprof.sh: the library functions with their callers, then the same input by a runner that counts the name asks by caller
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed/interp; M=/tmp/k3-speed-docsprof; W=/opt/apps/LMX; ulimit -s 524288; export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0='*'
cd $W || exit 1
[ -s $M/keep/in ] || { echo "no kept input"; exit 1; }
sed "s#^.*\"\$TCC\" -B.*\$#cp \"\$T/case/product/lmx.c\" $M/asked.c; python3 -I $I/branches.py $M/asked.c $M/counted.c; cp $M/counted.c \"\$T/case/product/lmx.c\"\n&#" $M/build.sh > $M/build2.sh
TCC=$M/cc sh $M/build2.sh /home/mtk/k3-tool/lmx $M/ak >$M/log2 2>&1 || { tail -5 $M/log2; exit 1; }
cp $M/asked.c $M/lmx.c; $M/ak < $M/keep/in >/dev/null 2>$M/akerr; echo "exit $?"; grep ^heads $M/akerr
grep ^heads $M/akerr; grep "^runs " $M/akerr; grep ^runfrom $M/akerr | sort -k3 -rn | head -5 | while read x a n; do nm -n $M/ak | awk -v a=$a "BEGIN{v=strtonum(a)} \$2 ~ /[tT]/ { if (strtonum(\"0x\" \$1) <= v) f=\$3; else exit } END {print n, f}" n=$n; done; uptime
