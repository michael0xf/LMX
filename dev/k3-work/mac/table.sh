# the whole acceptance table on macOS by the tool of generations made before: table.sh <generations folder> <out, not there yet>; then own_judge
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
g=$1; out=$2
sh dev/k3-work/mac/mac_acceptance.sh "$g" "$out" --jobs 4 > "$out.log" 2>&1
grep -E '=== [0-9]' "$out.log" | tail -1 | cut -c1-200
grep -E 'FAIL|REFUSED|TCC' "$out.log" | head -12 | cut -c1-250
sh tools/lmx_dev/own_judge.sh "$out" tools/lmx_dev/acceptance_cases.tsv > "$out.judge" 2>&1
echo "own_judge exit $?"
tail -6 "$out.judge" | cut -c1-250
