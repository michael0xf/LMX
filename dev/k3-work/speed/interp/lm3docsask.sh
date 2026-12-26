# the same input, the runner built again with Names arena_slot lookup counted by caller
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed/interp; M=/tmp/k3-speed-docs; ulimit -s 524288
sed "s#^.*\"\$TCC\" -g -B.*\$#cp \"\$T/case/product/lmx.c\" $M/b/asked.c; python3 -I $I/../activity/intern.py $M/b/asked.c $M/b/counted.c Names_arena_slot_lookup 2>/dev/null; cp $M/b/counted.c \"\$T/case/product/lmx.c\"\n&#" $M/b/build.sh > $M/b/build2.sh
sh $M/b/build2.sh /home/mtk/k3-tool/lmx $M/b/ak >$M/b/log2 2>&1 || { tail -5 $M/b/log2; exit 1; }
cp $M/b/asked.c $M/b/lmx.c
cd $M/tree || exit 1; $M/b/ak < $M/keep/in >/dev/null 2>$M/akerr; echo "exit $?"; grep ^intern $M/akerr | awk '{s[$3]+=$2} END {for (k in s) print s[k], k}' | sort -rn | head -10
