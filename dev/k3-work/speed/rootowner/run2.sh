# why root_owner_write translates for minutes: prepare the row by the acceptance, then the tool (gcc -O1 -g) under callgrind on its sources
R=/mnt/c/Nyasha_Planet/LMX; W=/tmp/k3-speed-ro-$$; OUT=/tmp/k3-coder-speed-ro-$$; rm -rf "${W:?}" "${OUT:?}"; mkdir -p $W/tree $W/tool; ulimit -s 524288
(cd $R && git -c safe.directory='*' archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $W/tree
LMX_KEEP=1 timeout 1200 bash $W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh $W/tree /home/mtk/k3-tool/lmx $OUT --jobs 1 ${1:-root_owner_write} > $W/acc.log 2>&1
tail -4 $W/acc.log | cut -c1-200; S=$(dirname "$(find $OUT -path '*sources/recipe.lm2' | head -1)"); echo "sources $S"; [ -f $S/recipe.lm2 ] || exit 1; ls $S | head
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/; rm -rf /tmp/k3-speed-ro-src; cp -r $S /tmp/k3-speed-ro-src; python3 -I $R/dev/k3-work/speed/rootowner/count.py $W/tool/lmx.c
/usr/bin/gcc -no-pie -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
mkdir $W/out; cd $W/out; /usr/bin/time -f "native %es %Us %MKiB" timeout 900 $W/tool/lmx $S/recipe.lm2 $S $S/program.lm2 . > run.out 2>t; grep -E "native" t; grep "^calls " t | sort -k2 -rn | head -6; grep "^calls-top" t | while read a n b addr; do echo "top $n $(addr2line -f -e $W/tool/lmx $addr | head -1)"; done
rm -rf $W $OUT; uptime
