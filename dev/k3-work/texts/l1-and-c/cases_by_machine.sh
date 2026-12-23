#!/bin/sh
# cases_by_machine.sh PART PARTS: every case of the acceptance translated by two tools, the machine's own and one whose long has 4 bytes, by the short way (the tool's own kernel);
# one line for each case whose exit, message or C differs. The tools: build/texts/pm/ts and tl. Nothing is compiled or run
cd "$(git rev-parse --show-toplevel)" || exit 2; R=$PWD; X=$R/build/texts/pm; i=$1; n=$2; : > "$X/part$i.tsv"
export LMX_DEV_TOOLS="$R/tools/lmx_dev"
grep -v '^#' tools/lmx_dev/acceptance_cases.tsv | awk -F'\t' -v i="$i" -v n="$n" 'NF>=3 && NR % n == i {print $1"\t"$2"\t"$3"\t"$4}' | while IFS="$(printf '\t')" read -r name file entry expected; do
    W="$X/w$i"; rm -rf "${X:?}/w${i:?}"; mkdir -p "$W/s" "$W/l"
    [ -f "lmx-dev/kernel-3/tests/$file" ] || { printf '%s\tNO FILE\n' "$name" >> "$X/part$i.tsv"; continue; }
    sh tools/lmx_dev/prepare_case.sh "$R/lmx-dev/kernel-3" "$W/src" "lmx-dev/kernel-3/tests/$file" "$entry" > "$W/prep.out" 2>&1 || { printf '%s\tNOT PREPARED\n' "$name" >> "$X/part$i.tsv"; continue; }
    sed -i '' '/^    components:/d' "$W/src/recipe.lm2"
    for t in s l; do ( cd "$W/$t" && "$X/t$t/lmx" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" . > run.out 2> run.err; echo $? > code ); done
    a=$(cat "$W/s/code"); b=$(cat "$W/l/code"); d=0; [ -f "$W/s/lmx.c" ] && [ -f "$W/l/lmx.c" ] && d=$(diff "$W/s/lmx.c" "$W/l/lmx.c" | grep -c '^<')
    # a suffix alone is no difference: the constants are compared without it
    if [ "$d" != 0 ]; then d=$(sed 's/\([0-9]\)[UL]*L\([^0-9A-Za-z]\)/\1\2/g' "$W/s/lmx.c" > "$W/s.n"; sed 's/\([0-9]\)[UL]*L\([^0-9A-Za-z]\)/\1\2/g' "$W/l/lmx.c" > "$W/l.n"; diff "$W/s.n" "$W/l.n" | grep -c '^<'); [ "$d" = 0 ] && k=suffix || k=text; else k=same; fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$expected" "$a" "$b" "$k" "$d" "$( [ "$a" = "$b" ] || grep -v 'bytes taken' "$W/l/run.out" "$W/l/run.err" -h | head -1 | cut -c1-150)" >> "$X/part$i.tsv"
done
