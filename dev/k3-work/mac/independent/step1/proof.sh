# step 1 of `independent`: the generations with the helper, then the whole table by the tool of main and by the new tool on THE SAME sources (main's), and the
# C of every case compared byte for byte (c.sha of mac_acceptance.sh). Run from anywhere; build/mac/s1/kernel-3 holds the files of apply.py over main
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
rm -rf build/mac/gn build/mac/go build/mac/an build/mac/an.work build/mac/ao build/mac/ao.work
MINE=build/mac/s1 sh dev/k3-work/mac/mac_generations.sh build/mac/gn > build/mac/gn.log 2>&1
grep -E '=== GEN|declared more|not written|exit [1-9]|not built|^in |form is not' build/mac/gn.log | head -4 | cut -c1-200
grep -q '=== GENERATIONS EQUAL' build/mac/gn.log || exit 1
MINE=build/mac/none sh dev/k3-work/mac/mac_generations.sh build/mac/go > build/mac/go.log 2>&1
grep -E '=== GEN' build/mac/go.log
# the new tool over main's sources: the programs and the kernel they are built with are the same, only the translator differs
rm -rf build/mac/gn/sources && cp -R build/mac/go/sources build/mac/gn/sources
for s in o n; do
    sh dev/k3-work/mac/mac_acceptance.sh build/mac/g$s build/mac/a$s --jobs 4 > build/mac/a$s.log 2>&1
    echo "$s: $(grep -E '=== [0-9]' build/mac/a$s.log | tail -1 | cut -c1-200)"
    grep -E 'FAIL|REFUSED|TCC' build/mac/a$s.log | head -5 | cut -c1-200
done
for s in o n; do ( cd build/mac/a$s && ls */c.sha | while read -r f; do printf '%s %s\n' "${f%/c.sha}" "$(cat "$f")"; done ) > build/mac/$s.sha; wc -l < build/mac/$s.sha; done
cmp -s build/mac/o.sha build/mac/n.sha && echo "THE SAME C of every case" || { echo "C differs:"; diff build/mac/o.sha build/mac/n.sha | head -8; }
