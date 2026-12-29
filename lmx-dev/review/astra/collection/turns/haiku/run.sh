#!/usr/bin/env bash
# From the root of LMX on Linux. Pass a Tool and a new scratch directory.
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "Usage: CC=tcc bash $0 TOOL NEW_DIRECTORY" >&2
    exit 2
fi
CC=${CC:-gcc}
repo=$PWD
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
out=$(realpath -m "$2")
mkdir "$out"
unset LD_PRELOAD LMX_GUARD
ulimit -s 65536
ulimit -c 0
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" "$(gcc -print-file-name=libatomic.so)"
git archive d8b0b85ceb5346435021a9bab218c8162e5bb80e dev/k3-work/haiku/collect-every-turn/programs-4 | tar -C "$out" --strip-components=4 -xf -
cd "$out"
for limit in 100 1000 10000 20000; do
    for lane in i c; do
        for mode in merge control; do
            case_name=collect_${lane}_${mode}_${limit}
            input=(programs-4/"$case_name"_*.lm2)
            [[ ${#input[@]} = 1 && -s $input ]]
            dest=$out/$case_name
            mkdir -p "$dest/src/test" "$dest/out"
            if [[ $lane = i ]]; then
                awk '/^BookDriver:/ {exit} {print}' "$input"
                sed "s/LIMIT/$limit/g" "$here/mail.lm2.in"
            else
                awk '/^        if: BookDriver\\turns </ {getline; next} {print}' "$input"
                sed "s/LIMIT/$limit/g" "$here/native.lm2.in"
            fi > "$dest/src/test/probe.lm2"
            printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$dest/src/recipe.lm2"
            printf '%s\n' 'TestTurnCost.run()' > "$dest/src/program.lm2"
            printf '%s\t%s\t%s\t%s\t%s\n' "$case_name" "$dest/src/recipe.lm2" "$dest/src" "$dest/src/program.lm2" "$dest/out" >> cases.list
        done
    done
done
"$tool" "$out/cases.list" 900 2 > translated 2>&1
observe() (
    name=$1
    cd "$out/$name/out"
    grep -q "^case $name exit 0 " "$out/translated" || { cat ../*.words; exit 1; }
    awk '
    BEGIN {print "static unsigned long long ticks, asks, merges, runs, answers, peak, last;"}
    /^static int l_Interpreter_arena_group_method_arguments_.*\)$/ { record="runs" }
    /^static KernelLmx \* l_GraphTransfer_from_list_merged_.*\)$/ { record="merges" }
    /^static int l_Exchange_call_run_.*\)$/ { record="asks" }
    /^static int l_Exchange_reply_run_.*\)$/ { record="answers" }
    /^static int l_Turn_item_now_body_status_finish_.*\)$/ { record="ticks" }
    record && /^{$/ { print;print "    ++"record";";record="";next }
    /^    return l_Collection_arena_thread_collect_.*\(arena, item\);$/ {
       sub(/^    return /,"    int collected_now = ");print
       print "    last = 0; for (KernelChunk *p=arena->first; p; p=p->next) last += p->capacity;"
       print "    if (last>peak) peak=last; return collected_now;"
       next
    }
    /^    l_Door_arena_to_size_t_ended_.*\(arena\);$/ {
       print "    printf(\"ticks %llu asks %llu answers %llu run %llu merge %llu gc %zu peak %llu last %llu\\n\",ticks,asks,answers,runs,merges,arena->collections,peak,last);"
    }
    {print}
    ' lmx.c > observe.c
    "$CC" -I"$repo/third_party/sljit/sljit_src" $CFLAGS -o lmx observe.c $LIBS || exit 1
    python3 "$here/rss.py" "$name" > counts || { cat counts; exit 1; }
    printf '%s ' "$name"
    paste -sd ' ' counts
)
# A failed cut in a process substitution otherwise looks like an empty success.
cut -f1 cases.list > names
rc=0
runs=0
while read -r x; do
    read -r y || { echo "Unpaired case: $x" >&2; exit 2; }
    observe "$x" > "$x/report" 2>&1 &
    p=$!
    observe "$y" > "$y/report" 2>&1 || rc=1
    wait "$p" || rc=1
    cat "$x/report" "$y/report"
    runs=$((runs + 2))
done < names
[[ $runs = 16 ]] || { echo "Expected 16 checks, got $runs" >&2; exit 2; }
exit "$rc"
