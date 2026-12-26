# the same runner, with name asks counted by caller; and how many bytes the manifest names
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed/interp; M=/tmp/k3-speed-lm3; ulimit -s 524288; TEXT=$R/tools/lm3/docs_spec_manifest.lm3
sed -i "s|^.*\"\$TCC\" -g -B.*$|cp \"\$T/case/product/lmx.c\" $M/b/asked.c; python3 -I $I/../activity/intern.py $M/b/asked.c $M/b/counted.c ${WHAT:-Names_arena_slot_lookup} 2>/dev/null; cp $M/b/counted.c \"\$T/case/product/lmx.c\"\n&|" $M/b/build.sh
sh $M/b/build.sh /home/mtk/k3-tool/lmx $M/b/ak >$M/b/log2 2>&1 || { tail -5 $M/b/log2; exit 1; }
cp $M/b/asked.c $M/b/lmx.c 2>/dev/null
printf '%s\n%s\ncheck\n' $TEXT $M/clean | $M/b/ak >/dev/null 2>$M/akerr; echo "exit $?"; grep ^intern $M/akerr | awk '{s[$3]+=$2} END {for (k in s) print s[k], k}' | sort -rn | head -9

