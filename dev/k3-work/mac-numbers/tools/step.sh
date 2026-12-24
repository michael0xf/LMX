# one step of the operation question: step.sh <name> <cases …>: a fresh base of main alone, my folder over it, the C on main's sources byte for byte, the calls before and after, the cases
R=$(pwd)/build/mac-numbers
H=dev/k3-work/mac-numbers/tools
W="python3 -B dev/k3-work/texts/window/window.py run"
S=$1; shift
rm -rf $R/$S $R/$S-base $R/$S-count $R/$S-basecount $R/$S-acc $R/$S-acc.work
$W --jobs 1 --minutes 7 --mib 700 "mac-numbers: $S, generations of main alone" -- sh $H/gen-main.sh $R/$S-base > $R/gen-$S-base.log 2>&1 || { tail -15 $R/gen-$S-base.log; exit 2; }
$W --jobs 1 --minutes 7 --mib 700 "mac-numbers: $S, generations with the step" -- sh dev/k3-work/mac-numbers/gen.sh $R/$S > $R/gen-$S.log 2>&1 || { tail -15 $R/gen-$S.log; exit 2; }
grep "GENERATIONS\|^4: C" $R/gen-$S.log
$W --jobs 1 --minutes 4 --mib 700 "mac-numbers: $S, calls before" -- sh $H/count1.sh $R/$S-base $R/$S-basecount 2>&1 | grep -v "^window:\|warning"
$W --jobs 1 --minutes 4 --mib 700 "mac-numbers: $S, calls after on main's sources" -- sh $H/count1.sh $R/$S $R/$S-count $R/$S-base/sources 2>&1 | grep -v "^window:\|warning"
sed 2d $R/$S-count/out/lmx.c > $R/$S-count/nostamp.c; sed 2d $R/$S-base/4/lmx.c | cmp -s - $R/$S-count/nostamp.c && echo "main's sources: C byte for byte" || echo "main's sources: C DIFFERS"
$W --jobs 4 --minutes 9 "mac-numbers: $S, its cases" -- sh dev/k3-work/mac/mac_acceptance.sh $R/$S $R/$S-acc --jobs 4 "$@" > $R/$S-acc.log 2>&1
grep "^=== [0-9]" $R/$S-acc.log; grep -v "| PASS" $R/$S-acc.log | grep " | " | cut -c1-200
