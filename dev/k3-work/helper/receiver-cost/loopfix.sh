#!/bin/sh
# loopfix.sh (helper, 2 January 2027; coder's request): the translator's words on the loop program. The tool is the generation folder of the rebuilt 234 tree
# as it stands (lmx and lmx.lmx copied together, so that the start finds its text beside it). Output: the last lines of the translator's run, for the fix of the
# program text. Scratch only in /tmp/k3-helper-loopfix. Done line: == loopfix done.
set -u
T=/tmp/k3-helper-loopfix
SRC0=/tmp/k3-coder-fast-gn234/generations/b/3
rm -rf "$T"; mkdir -p "$T/src" "$T/out" || exit 2
cp "$SRC0/lmx" "$T/lmx" && cp "$SRC0/lmx.lmx" "$T/lmx.lmx" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/receiver-cost/loop/program.lm2 "$T/src/program.lm2" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$T/src/recipe.lm2"
cd "$T/out" && ulimit -s 524288 && ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . > run.txt 2>&1
echo "translation exit $?"
tail -n 12 run.txt | cut -c1-240
echo "== loopfix done"
