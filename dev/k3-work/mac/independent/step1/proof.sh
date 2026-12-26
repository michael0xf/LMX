# step 1 of `independent`: the generations with the helper, then the whole table by the tool of main on main's sources and by the new tool on ITS sources (each
# tool takes the C of its own kernel; a kernel that is not its own it walks, which is another road). The kernel is inside every C, so the C of a case is
# compared by the lines by which it differs from the C of ONE reference case of the same tool (mac_acceptance.sh, LMX_C_REF): the program's own part.
# sh proof.sh WORK (a folder of the scratch, not there yet)
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
W=${1:?sh proof.sh WORK}
mkdir "$W" || exit 2
W=$(cd "$W" && pwd)
mkdir -p "$W/mine" && cp -R lmx-dev/kernel-3 "$W/mine/kernel-3" && python3 -I dev/k3-work/mac/independent/step1/apply.py "$W/mine/kernel-3/kernel" || exit 1
MINE=$W/mine sh dev/k3-work/mac/mac_generations.sh "$W/gn" > "$W/gn.log" 2>&1
grep -q '=== GENERATIONS EQUAL' "$W/gn.log" || { grep -E 'exit [1-9]|not |^in ' "$W/gn.log" | head -8 | cut -c1-200; exit 1; }
MINE=build/mac/none sh dev/k3-work/mac/mac_generations.sh "$W/go" > "$W/go.log" 2>&1
grep -q '=== GENERATIONS EQUAL' "$W/go.log" || { tail -5 "$W/go.log"; exit 1; }
echo "=== both generations equal"
# the reference case: one small program, its C kept because the row expects what it does not give
awk -F'\t' 'BEGIN{OFS="\t"} $1=="c_call_atomic_load_4"{$4=99; print}' tools/lmx_dev/acceptance_cases.tsv > "$W/ref.tsv"
for s in o n; do
    sh dev/k3-work/mac/mac_acceptance.sh "$W/g$s" "$W/ref.$s" --table "$W/ref.tsv" > "$W/ref.$s.log" 2>&1
    sh "$W/ref.$s.work/bin/mac_c_lines" "$W/ref.$s/c_call_atomic_load_4/product/lmx.c" > "$W/ref.$s.lines" || exit 1
done
echo "the two reference Cs differ by $(diff "$W/ref.o.lines" "$W/ref.n.lines" | grep -c '^[<>]') lines"
for s in o n; do
    LMX_C_REF=$W/ref.$s.lines sh dev/k3-work/mac/mac_acceptance.sh "$W/g$s" "$W/a$s" --jobs 4 > "$W/a$s.log" 2>&1
    echo "$s: $(grep -E '=== [0-9]' "$W/a$s.log" | tail -1 | cut -c1-200)"
    grep -E 'FAIL|REFUSED|TCC' "$W/a$s.log" | head -5 | cut -c1-200
done
same=0; diff_=0; : > "$W/c.differ"
for f in "$W"/ao/*/c.own; do
    c=${f%/c.own}; c=${c##*/}
    if cmp -s "$f" "$W/an/$c/c.own"; then same=$((same+1)); else diff_=$((diff_+1)); echo "$c" >> "$W/c.differ"; fi
done
echo "the program's own part of the C: $same the same, $diff_ differ (of $(ls "$W"/an/*/c.own | wc -l | tr -d ' ') in the new)"
head -5 "$W/c.differ"
# the side `o` is the whole table of the published kernel on macOS: own_judge of it
sh tools/lmx_dev/own_judge.sh "$W/ao" tools/lmx_dev/acceptance_cases.tsv > "$W/jo.log" 2>&1
echo "own_judge of o: exit $?"
tail -4 "$W/jo.log" | cut -c1-250
