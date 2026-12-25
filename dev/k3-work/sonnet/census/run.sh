# census over the current main (sonnet, 25 December): tree, build, names, run, tables
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/census
C=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-sonnet-census-tree
rm -rf $T /tmp/k3-haiku-census-sonnet1 /tmp/k3-sonnet-census-corpus; mkdir -p $T
git -C $C -c core.autocrlf=false archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor third_party/sljit | tar -x -C $T || exit 2
find $T -type f \( -name "*.lm2" -o -name "*.sh" -o -name "*.tsv" -o -name "*.py" \) -exec sed -i 's/\r$//' {} +
EMIT=$S/sljit_emit.lm2 bash $C/dev/k3-work/haiku/sljit-census/census_build.sh sonnet1 $T || exit 3
git -C $C -c core.autocrlf=false archive HEAD lmx-dev/kernel-3/tests | tar -x -C $T
find $T/lmx-dev/kernel-3/tests -type f -name "*.lm2" -exec sed -i 's/\r$//' {} +
CENSUS_WORKERS=2 python3 $S/census_corpus.py run > /tmp/k3-sonnet-census-run.log 2>&1
echo "run exit $?"; tail -5 /tmp/k3-sonnet-census-run.log
python3 $S/census_tables.py /tmp/k3-sonnet-census-corpus/corpus.json $S/census && ls $S
