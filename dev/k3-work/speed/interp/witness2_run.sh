# the trial witness over interpreted runs: tool and tree of ONE build. Cases wrapped by the second count's wrapper, and the rows that interpret by themselves
W=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad/wit2/tree; D=/tmp/k3-speed-wit2; G=/tmp/k3-coder-fast-speed-wit2/generations/b/3; R=/mnt/c/Nyasha_Planet/LMX
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
rm -rf "${D:?}"; mkdir -p $D/tree $D/w; cp -r $W/. $D/tree/; (cd $R && git show origin/main:dev/k3-work/texts/own-count/own_count.py) > $D/own_count.py; mkdir -p $D/tree/dev/k3-work/texts/own-count; cp $D/own_count.py $D/tree/dev/k3-work/texts/own-count/
K=$D/tree/lmx-dev/kernel-3
# the rows that interpret by themselves
rows=$(grep -v '^#' $D/tree/tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -i interpret)
bash $D/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh $D/tree $G/lmx /tmp/k3-coder-wit2-acc $rows 2>&1 | grep "^=== [0-9]"
echo "native-interpreter rows: asks $(cat /tmp/k3-coder-wit2-acc/*/run.err 2>/dev/null | grep -c '^WITNESS-ASK') witnesses $(cat /tmp/k3-coder-wit2-acc/*/run.err 2>/dev/null | grep '^WITNESS ' | sort | uniq -c | tr '\n' ' ')"
# wrapped rows: every eighth plain row, and the slow parser rows
rows=$( { grep -v '^#' $D/tree/tools/lmx_dev/acceptance_cases.tsv | awk -F'\t' '$3!="-" && $4=="0" && $5!~/^packages:/ && $2!~/\// {print $1}' | awk 'NR%8==0'; echo parser_random; echo parser_set; echo reader_check; } )
run_one() { c=$1; S=$D/w/$c; mkdir -p $S/o
  made=$(python3 -I $D/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//'); [ -n "$E" ] || { echo "$c not made"; return; }
  LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $S/s $K/tests/own_$c.lm2 "$E\\run" >$S/p 2>&1 && cd $S/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 || { echo "$c not built"; return; }
  ( cd $D/tree && LMX_KERNEL_TEST_ROOT=$D/tree LMX_KERNEL_TEST_MODULES=$K timeout ${2:-60} $S/o/lmx > $S/out 2>$S/err ); x=$?
  echo "$c exit $x asks $(grep -c '^WITNESS-ASK' $S/err) witnesses $(grep -c '^WITNESS ' $S/err)"; grep '^WITNESS ' $S/err | sort | uniq -c | head -3; : > $S/err; }
for c in $rows walk_check float_printer fold_random_gen; do case $c in parser_random) run_one $c 3000;; walk_check|float_printer|fold_random_gen) run_one $c 1800;; parser_set|reader_check) run_one $c 300;; *) run_one $c 60;; esac; done
uptime
