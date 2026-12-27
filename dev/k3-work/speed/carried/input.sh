# the input of one translation of Mix's forms as docs/com.mtk.map/validation/native/check_forms.sh builds it, from origin/main; into /tmp/k3-speed-mix
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-mix; rm -rf "${M:?}"; mkdir -p $M/repo $M/src/examples
(cd $R && git archive origin/main docs/com.mtk.map -o $M/repo/x.tar) && tar -x -C $M/repo -f $M/repo/x.tar || exit 1
here=$M/repo/docs/com.mtk.map/validation/native
for name in contracts collections bytes placement storage cursor values dictionary tags scope anchors persistence_marks api io factory bunch_metadata concurrency transfer; do cat "$here/../../src/$name.lmx"; printf '\n'; done > $M/src/examples/mix.lm2
cat "$here/storage_forms.lm2" "$here/tag_forms.lm2" "$here/mix_forms.lm2" >> $M/src/examples/mix.lm2
printf '%s\n' 'MixForms\check()' > $M/program.lm2; printf '%s\n' 'recipe:' '    program: examples' '    product: "lmx.c"' '    checks:' > $M/recipe.lm2
echo "mix.lm2 $(stat -c %s $M/src/examples/mix.lm2) $(sha256sum $M/src/examples/mix.lm2 | cut -c1-16)"; rm -rf $M/repo
