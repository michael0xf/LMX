# the new cases and the neighbours by g2 (216 + repeated, self-built), the short way; "name<TAB>file<TAB>entry<TAB>expected" rows
cd /Users/mtk0xf/nyahska_planet/git/LMX; R=$PWD; S=/private/tmp/claude-501/s/301900303157/scratchpad; TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
T=${T:-$R/build/examples/g2/lmx}; K=${K:-$R/build/examples/p/1/sources}; MODS=$(ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
cp dev/k3-work/examples/repeated/lmx-dev/kernel-3/tests/*.lm2 $K/tests/
pass=0; fail=0
while IFS="	" read -r n f e want note; do
    [ -n "$n" ] || continue
    W=${WDIR:-$R/build/examples/w}/$n; rm -rf $W; mkdir -p $W/product $W/out
    got=""
    unset LMX_CASE_PACKAGES LMX_PACKAGES LMX_LIBRARIES
    case "$note" in "packages: "*) export LMX_LIBRARIES=$R/third_party/lmx_c99_compact/vendor LMX_PACKAGES=$R/lmx-dev/libraries LMX_CASE_PACKAGES=$(printf '%s' "$note" | sed 's/^packages: \([^;]*\);.*/\1/');; esac
    if ! LMX_CASE_WAY=short sh tools/lmx_dev/prepare_case.sh $K $W/sources $K/tests/$f "$e" > $W/prep 2>&1; then got="PREP $(tail -1 $W/prep)"
    elif ! ( cd $W && $T $W/sources/recipe.lm2 $W/sources $W/sources/program.lm2 $W/product > tool.out 2> tool.err ); then
        ( cd $W && $T $W/sources/recipe.lm2 $W/sources $W/sources/program.lm2 $W/product >/dev/null 2>&1 ); got="refused:$? $(grep -v 'bytes taken\|every\|kernel of\|C beside\|L1Unit\|^ *$' $W/tool.out | head -1)"
    elif ! ( TAB="	"; . tools/lmx_dev/packages.sh; CFLAGS=; LIBS=; LMX_CSOURCES=; packages_apply "$W/sources.packages"; $TCC -pthread -D_GNU_SOURCE -DMAC_OS_X_VERSION_MIN_REQUIRED=110000 $CFLAGS -include $R/dev/k3-work/mac/mac_shim.h -o $W/product/lmx $W/product/lmx.c $LMX_CSOURCES $LIBS ) > $W/cc 2>&1; then got="CC $(head -1 $W/cc | cut -c1-160)"
    else ( cd $W && LMX_KERNEL_TEST_ROOT=$R LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell LMX_KERNEL_TEST_OUT=$W/out perl -e 'alarm 300; exec @ARGV' ./product/lmx > run.out 2> run.err ); got=$?; fi
    # `abort` of the table is the exit of SIGABRT here
    [ "$want" = abort ] && [ "$got" = 134 ] && got=abort
    case "$want" in refused:*\ *)
        rest=${want#refused:}; num=${rest%% *}; named=${rest#* }; words=$named; where=""
        case "$named" in *" in "*) words=${named% in *}; where=" in ${named##* in }";; esac
        said=$(tr '\n' ' ' < $W/tool.out 2>/dev/null)
        case "$got" in "refused:$num "*) ok=1;; *) ok=0;; esac
        case "$said" in *"$words"*) ;; *) ok=0;; esac
        if [ -n "$where" ]; then case "$said" in *"$where"*) ;; *) ok=0;; esac; fi
        [ $ok = 1 ] && got=$want;;
    esac
    case "$want" in "$got") pass=$((pass+1));; *) fail=$((fail+1)); echo "FAIL $n: want [$want] got [$got] $([ -f $W/run.out ] && grep -a -v "^ *$" $W/run.out | head -4 | cut -c1-200)";; esac
    cp $W/run.err /private/tmp/claude-501/s/301900303157/scratchpad/bd.err 2>/dev/null; rm -rf $W
done < ${ROWS}
echo "PASS $pass FAIL $fail"
