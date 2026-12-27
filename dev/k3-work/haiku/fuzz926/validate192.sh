#!/bin/sh
# validate192.sh (haiku, 27 December 2026): the generator checks again, with FUZZ_AVOID=192. Opus's saved program 926 (run-2-900-30) is the
# program of avoid 192 (found by a search of the avoid field 0..1023: 192 reproduces p.lm2, p.unit and p.expect byte for byte). The rule off is
# avoid 192 + 2048 (the bit that one.sh adds with FUZZ_ORDER=1). Run once, in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
# (a) the rule off (avoid 2240): program 926 reproduces the saved one byte for byte;
# (b) the rule on (avoid 192): 926 by one.sh on every road (c i gc gi j), its program differs from the saved one;
# (c) twenty programs 930..949, the rule on, avoid 192, every road (run.sh);
# (d) the control: FUZZ_FAULT=n for n = 1..6 on seeds 930..932; the fault must show as DIFF for some n;
# (e) the rule's effect on seeds 930..949 with avoid 192 (generator only, with and without the rule).
set -u
FZ=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/cloud-fable-1/fuzz
B=/tmp/k3-haiku-fuzz/build/fuzz
TOOL=/tmp/k3-opus-t225d/lmx
SAVED=/tmp/k3-opus-fuzz225d/build/cloud-fable-1/run-2-900-30/926
V=/tmp/k3-haiku-fuzz/validate192
export TOOL FUZZ_BUILD=$B FUZZ_REPO=/mnt/c/Nyasha_Planet/LMX
rm -rf "$V"; mkdir -p "$V" || exit 2
echo "validate192 start $(date '+%H:%M:%S')"

# the writing of a seed: one.sh takes it from the seed modulo 216
writing() { s=$(( $1 % 216 )); echo $(( s % 36 + 36 * (s / 72) )); }

# (a) the rule off with avoid 192 + 2048
mkdir -p "$V/a" || exit 2
echo "926 2 30 2 $(writing 926) 0 2240 $V/a/p" | "$B/gen/lmx" > "$V/a/gen.out" 2>&1; echo "a gen exit $?"
for f in p.lm2 p.unit p.expect; do
    if cmp -s "$SAVED/$f" "$V/a/$f"; then echo "a $f IDENTICAL to the saved program"; else echo "a $f DIFFERS from the saved program"; fi
done

# (b) the rule on, every road, the folder kept
mkdir -p "$V/b" || exit 2
FUZZ_AVOID=192 FUZZ_KEEP=1 sh "$FZ/one.sh" 926 2 "$V/b" > "$V/b/one.log" 2>&1; echo "b one.sh exit $?"
echo "b verdict: $(cat "$V/b/926/verdict" 2>/dev/null)"
echo "b shape: $(cat "$V/b/926/shape" 2>/dev/null)"
if cmp -s "$SAVED/p.lm2" "$V/b/926/p.lm2"; then echo "b program 926 SAME as saved (the rule is not visible)"; else echo "b program 926 differs from saved (the rule changes it)"; fi

# (c) twenty programs with the rule on, avoid 192
mkdir -p "$V/c" || exit 2
FUZZ_AVOID=192 JOBS=2 sh "$FZ/run.sh" 20 930 2 "$V/c/run" > "$V/c.log" 2>&1; echo "c run.sh exit $? (0 = none differs)"
tail -n 12 "$V/c.log" | cut -c1-240

# (d) the control: a planted fault on seeds 930..932, for n = 1..6; the C road must show it for some n
mkdir -p "$V/d" || exit 2
for n in 1 2 3 4 5 6; do
    FUZZ_AVOID=192 FUZZ_FAULT=$n JOBS=2 sh "$FZ/run.sh" 3 930 2 "$V/d/n$n" > "$V/d/n$n.log" 2>&1; rc=$?
    echo "d n=$n: exit $rc; DIFF $(grep -l ' DIFF ' "$V/d/n$n"/*/verdict 2>/dev/null | wc -l) of 3; SAME $(grep -l ' SAME ' "$V/d/n$n"/*/verdict 2>/dev/null | wc -l) of 3"
done

# (e) the rule's effect with avoid 192 (generator only)
mkdir -p "$V/e/on" "$V/e/off" || exit 2
differ=0; total=0; k=930
while [ "$k" -le 949 ]; do
    w=$(writing "$k")
    echo "$k 2 30 2 $w 0 192 $V/e/on/$k" | "$B/gen/lmx" > /dev/null 2>&1
    echo "$k 2 30 2 $w 0 2240 $V/e/off/$k" | "$B/gen/lmx" > /dev/null 2>&1
    total=$((total + 1))
    cmp -s "$V/e/on/$k.lm2" "$V/e/off/$k.lm2" || differ=$((differ + 1))
    k=$((k + 1))
done
echo "e the rule changes $differ of $total programs (seeds 930..949, avoid 192)"
echo "validate192 done $(date '+%H:%M:%S')"
