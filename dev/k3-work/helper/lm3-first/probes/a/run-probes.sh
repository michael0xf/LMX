#!/bin/sh
# run-probes.sh (helper, 25 December 2026): the eight probes of the existing LM3 runner (kernel 217, commit 9685b27632), no rebuild.
# Each text of probes/a/ is given to the runner by its path on standard input (echo PATH | product). The stdout, stderr and exit code
# of each run go beside the text (NAME.out, NAME.err, NAME.code); the log is probes/a/run.log. Runs one after another, 120 s each.
PRODUCT=/tmp/k3-helper-lm3-217-20261225-190030/case-lm3/product/lmx
A=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first/probes/a
LOG="$A/run.log"
: > "$LOG"
echo "tool COMMIT: $(cat /home/mtk/k3-tool/COMMIT 2>/dev/null)" >> "$LOG"
ls -l "$PRODUCT" >> "$LOG" 2>&1 || { echo "no runner: $PRODUCT" >> "$LOG"; exit 2; }
cd /tmp/k3-helper-lm3-217-20261225-190030/case-lm3 || exit 2
ulimit -v $((1212 * 1024))
run_one() {
    # $1 = the name of the probe (its files beside the text); $2 = the path given on standard input
    echo "$2" | timeout 120 "$PRODUCT" > "$A/$1.out" 2> "$A/$1.err"
    rc=$?
    echo "$rc" > "$A/$1.code"
    echo "$1 exit $rc" >> "$LOG"
}
for n in N1.lm3 N3.lm3 P1.lm3 P2.lm3 P3.lm3 P4.lm3 P5.lm3; do
    run_one "$n" "$A/$n"
done
run_one N2 "/nonexistent/none.lm3"
echo "done" >> "$LOG"
