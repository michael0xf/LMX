#!/bin/sh
# validate_order.sh (haiku, 27 December 2026): the checks of the generator with the order rule, as Opus listed them. Run once, in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
# (a) FUZZ_ORDER=1 (the rule off) regenerates the saved program 926 of Opus's run byte for byte (p.lm2, p.unit, p.expect);
# (b) the rule on: 926 by one.sh on all roads (c i gc gi j); its program must differ from the saved one;
# (c) twenty programs, seeds 930..949, the rule on, every road (run.sh);
# (d) the control: FUZZ_FAULT=1 on seeds 930..934 must be found as DIFF (run.sh exits 1);
# (e) how many of seeds 930..949 the rule changes: the same seed with and without FUZZ_ORDER (generator only).
# The tool is Opus's 225 tool, the same one as his runs. Everything is written to /tmp/k3-haiku-fuzz/validate in WSL.
set -u
FZ=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/cloud-fable-1/fuzz
B=/tmp/k3-haiku-fuzz/build/fuzz
TOOL=/tmp/k3-opus-t225d/lmx
SAVED=/tmp/k3-opus-fuzz225d/build/cloud-fable-1/run-2-900-30/926
V=/tmp/k3-haiku-fuzz/validate
export TOOL FUZZ_BUILD=$B FUZZ_REPO=/mnt/c/Nyasha_Planet/LMX
rm -rf "$V"; mkdir -p "$V" || exit 2
echo "validate start $(date '+%H:%M:%S')"

# the writing of a seed: one.sh takes it from the seed modulo 216 (STYLE), the generator's line is: seed step methods calls writing fault avoid prefix
writing() { s=$(( $1 % 216 )); echo $(( s % 36 + 36 * (s / 72) )); }

echo "saved 926: $(wc -l < "$SAVED/p.lm2") lines; paths inside p.lm2: $(grep -c '/tmp/' "$SAVED/p.lm2")"

# (a) the rule off, the generator line of one.sh for seed 926 (step 2, writing 26, fault 0, avoid 2048 = the rule off)
mkdir -p "$V/a" || exit 2
echo "926 2 30 2 $(writing 926) 0 2048 $V/a/p" | "$B/gen/lmx" > "$V/a/gen.out" 2>&1; echo "a gen exit $?"
for f in p.lm2 p.unit p.expect; do
    if cmp -s "$SAVED/$f" "$V/a/$f"; then echo "a $f IDENTICAL"; else echo "a $f DIFFERS"; fi
done

# (b) the rule on, all roads, the folder kept (FUZZ_KEEP=1) so that the program can be compared
mkdir -p "$V/b" || exit 2
FUZZ_KEEP=1 sh "$FZ/one.sh" 926 2 "$V/b" > "$V/b/one.log" 2>&1; echo "b one.sh exit $?"
echo "b verdict: $(cat "$V/b/926/verdict" 2>/dev/null)"
echo "b shape: $(cat "$V/b/926/shape" 2>/dev/null)"
if cmp -s "$SAVED/p.lm2" "$V/b/926/p.lm2"; then echo "b program 926 SAME as the saved one (the rule is NOT visible: check)"; else echo "b program 926 differs from the saved one (the rule changes it)"; fi

# (c) twenty programs with the rule on, every road
mkdir -p "$V/c" || exit 2
JOBS=2 sh "$FZ/run.sh" 20 930 2 "$V/c/run" > "$V/c.log" 2>&1; echo "c run.sh exit $? (0 = none differs)"
tail -n 12 "$V/c.log" | cut -c1-240

# (d) the control: the planted fault must be found on all five programs
mkdir -p "$V/d" || exit 2
FUZZ_FAULT=1 JOBS=2 sh "$FZ/run.sh" 5 930 2 "$V/d/run" > "$V/d.log" 2>&1; echo "d run.sh exit $? (1 = some differ: the control works)"
echo "d verdicts: $(cat "$V/d/run"/*/verdict 2>/dev/null | cut -c1-60 | tr '\n' '|')"
echo "d DIFF count: $(grep -l ' DIFF ' "$V/d/run"/*/verdict 2>/dev/null | wc -l) of 5"

# (e) the rule's effect on seeds 930..949 (generator only): the same seed with the rule on and off
mkdir -p "$V/e/on" "$V/e/off" || exit 2
differ=0; total=0; k=930
while [ "$k" -le 949 ]; do
    w=$(writing "$k")
    echo "$k 2 30 2 $w 0 0 $V/e/on/$k" | "$B/gen/lmx" > /dev/null 2>&1
    echo "$k 2 30 2 $w 0 2048 $V/e/off/$k" | "$B/gen/lmx" > /dev/null 2>&1
    total=$((total + 1))
    cmp -s "$V/e/on/$k.lm2" "$V/e/off/$k.lm2" || differ=$((differ + 1))
    k=$((k + 1))
done
echo "e the rule changes $differ of $total programs (seeds 930..949)"
echo "validate done $(date '+%H:%M:%S')"
