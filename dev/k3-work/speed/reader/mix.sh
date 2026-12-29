# the Mix program of check_forms.sh translated by one tool: mix.sh TOOL [names…] ; prints exit, the words and the bad thunk TYPEs. The work folder stays in /tmp.
M=/tmp/k3-opus-m8k/docs/com.mtk.map; W=$(mktemp -d /tmp/k3-speed-mixq.XXXX); ulimit -s 524288
tool=$1; shift; [ $# -gt 0 ] || set -- contracts collections bytes placement storage cursor values dictionary tags scope anchors persistence_marks api io factory bunch_metadata concurrency transfer
mkdir -p $W/src/examples $W/out; for n in "$@"; do cat $M/src/$n.lmx; printf '\n'; done > $W/src/examples/mix.lm2; cat $M/validation/native/storage_forms.lm2 $M/validation/native/tag_forms.lm2 $M/validation/native/mix_forms.lm2 >> $W/src/examples/mix.lm2
printf '%s\n' 'MixForms\check()' > $W/program.lm2; printf '%s\n' 'recipe:' '    program: examples' '    product: "lmx.c"' '    checks:' > $W/recipe.lm2
cd /tmp/k3-opus-m8k && "$tool" $W/recipe.lm2 $W/src $W/program.lm2 $W/out > $W/o 2>&1; echo "exit $?"; grep -A14 "BAD TYPE" $W/o | head -40 | cut -c1-200; grep -v "part of a graph" $W/o | tail -5 | cut -c1-200
