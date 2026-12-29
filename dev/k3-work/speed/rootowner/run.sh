# why root_owner_write translates for minutes: prepare the row by the acceptance, then the tool (gcc -O1 -g) under callgrind on its sources
R=/mnt/c/Nyasha_Planet/LMX; W=/tmp/k3-speed-ro-$$; OUT=/tmp/k3-coder-speed-ro-$$; rm -rf "${W:?}" "${OUT:?}"; mkdir -p $W/tree $W/tool; ulimit -s 524288
(cd $R && git -c safe.directory='*' archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $W/tree
LMX_KEEP=1 timeout 1200 bash $W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh $W/tree /home/mtk/k3-tool/lmx $OUT --jobs 1 ${1:-root_owner_write} > $W/acc.log 2>&1
tail -4 $W/acc.log | cut -c1-200; S=$(dirname "$(find $OUT -path '*sources/recipe.lm2' | head -1)"); echo "sources $S"; [ -f $S/recipe.lm2 ] || exit 1; ls $S | head
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
mkdir $W/out; cd $W/out; /usr/bin/time -f "native %es %Us %MKiB" timeout 900 $W/tool/lmx $S/recipe.lm2 $S $S/program.lm2 . > run.out 2>t; grep native t; grep -v "part of a graph" run.out | tail -4 | cut -c1-150
P=/usr/lib/linux-tools/5.15.0-217-generic/perf; cd $W/out; $P record -q -e instructions:u -c 20000003 --user-callchains -g -o $W/p $W/tool/lmx $S/recipe.lm2 $S $S/program.lm2 . > run2.out 2>&1
short() { sed -E 's/_[0-9a-f]{16}//'; }
echo "-- self (G)"; $P report -i $W/p --no-children -g none -F period,sym 2>/dev/null | grep -v '^#' | awk 'NF>=3{s=$NF; v[s]+=$1} END{for(s in v) print v[s]/1e9, s}' | sort -rn | head -12 | short
echo "-- with callees"; $P report -i $W/p --children -g none -F overhead_children,sym 2>/dev/null | grep -v '^#' | awk 'NF>=2{print $1, $NF}' | grep " l_" | head -30 | short
cp $W/p /tmp/k3-speed-ro.perf
; rm -rf $W $OUT; uptime
