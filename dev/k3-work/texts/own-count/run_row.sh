# run208.sh C TOOL SOURCES CASE OwnCase: a wrapped case with the packages its row names, the short way, compiled and run by the interpreter; one line
C=$1; T=$2; K=$3; c=$4; G=$5; R=/Users/mtk0xf/nyahska_planet/git/LMX; P=$R/build/texts/mc/ptools; D=$C/on/$c; mkdir -p $D/o
export LMX_LIBRARIES=/Users/mtk0xf/nyahska_planet/git/LMX/third_party/lmx_c99_compact/vendor; LMX_CASE_PACKAGES=$(grep "^$c	" $R/tools/lmx_dev/acceptance_cases.tsv | cut -f5 | sed -n 's/^packages: *\([^;]*\);.*/\1/p'); export LMX_CASE_PACKAGES LMX_PACKAGES=$R/lmx-dev/libraries LMX_CASE_WAY=short LMX_KERNEL_TEST_ROOT=$R
LMX_DEV_TOOLS=$P sh $P/prepare_case.sh $K $D/s $K/tests/own_$c.lm2 "$G\\run" > $D/p 2>&1 || { echo "$c not prepared: $(tail -1 $D/p | cut -c1-160)"; exit; }
cd $D/o; perl -e 'alarm shift; exec @ARGV' 60 $T ../s/recipe.lm2 ../s ../s/program.lm2 . > ../t 2>&1 || { echo "$c not translated: $(grep -v 'bytes taken\|every\|C beside' ../t | head -1 | cut -c1-200)"; exit; }
CFLAGS=; [ -d $LMX_LIBRARIES/decnumber ] && CFLAGS="-I$LMX_LIBRARIES/decnumber"; LIBS=; LMX_CSOURCES=; . $P/packages.sh; packages_apply $D/s.packages
[ -f $K/tests/own_$c.sources ] && for f in $(grep -v '^#' $K/tests/own_$c.sources); do case $f in /*) LMX_CSOURCES="$LMX_CSOURCES $f";; *) for b in $R $R/lmx-dev/kernel-3/tests $R/lmx-dev/kernel-3; do [ -f $b/$f ] && { LMX_CSOURCES="$LMX_CSOURCES $b/$f"; break; }; done;; esac; done
clang -std=gnu99 -O0 -w $CFLAGS -o lmx lmx.c $LMX_CSOURCES $LIBS -lpthread -lm > ../cc 2>&1 || { echo "$c not compiled: $(grep 'error\|ndefined' ../cc | head -1 | cut -c1-200)"; exit; }
perl -e 'alarm shift; exec @ARGV' 60 ./lmx > ../r 2>&1; e=$?; w=$(grep -a 'RESULT\|NOT-RUN' ../r | head -1 | cut -c1-240); echo "$c exit $e: ${w:-$(tail -1 ../r | tr -d '\000' | cut -c1-160)}"
